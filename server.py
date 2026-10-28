"""
SmartBot landing — FastAPI + uvicorn.
Статика, API заявок, Telegram-уведомления.
Работает 24/7 без падений.
"""
import json
import os
import re
from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, RedirectResponse
from pydantic import BaseModel

app = FastAPI(title="SmartBot Landing", docs_url=None, redoc_url=None)

ROOT = Path(__file__).parent
SUBMISSIONS_FILE = ROOT / "submissions.json"

# Telegram config
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_ADMIN_ID = os.getenv("TELEGRAM_ADMIN_ID", "7653823001")

# CORS — открыто для формы с любого домена
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Разрешённые расширения для статики
SAFE_EXTENSIONS = {
    ".html", ".css", ".js", ".json", ".xml",
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".ico",
    ".woff", ".woff2", ".ttf", ".otf",
    ".txt", ".csv", ".pdf", ".webmanifest",
    ".mp4", ".webm",
}

# Cache-Control по типу файла (SEO/perf): ассеты — долго, HTML/XML/TXT — коротко
IMMUTABLE_EXT = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".ico",
    ".woff", ".woff2", ".ttf", ".otf", ".mp4", ".webm",
}


def cache_headers(path: str) -> dict:
    if Path(path).suffix.lower() in IMMUTABLE_EXT:
        return {"Cache-Control": "public, max-age=2592000, stale-while-revalidate=86400"}
    return {"Cache-Control": "public, max-age=3600, stale-while-revalidate=600"}

# Файлы и папки, которые НЕ отдаём
BLOCKED_PREFIXES = {
    "server.py", "contact_api.py", "generate_pages.py", "Dockerfile",
    "docker-compose.yml", ".env", ".gitignore", "README.md",
    ".git", "__pycache__",
}


def _is_safe_path(path: str) -> bool:
    """Проверка, что файл можно отдать клиенту."""
    # Не отдаём служебные файлы
    if any(path.startswith(p) or path == p for p in BLOCKED_PREFIXES):
        return False
    # Только безопасные расширения
    ext = Path(path).suffix.lower()
    return ext in SAFE_EXTENSIONS


# ─── Pydantic модели ───────────────────────────────────────────────
class ContactForm(BaseModel):
    name: str = "—"
    contact: str = "—"
    message: str = "—"
    project: str = ""


# ─── API ────────────────────────────────────────────────────────────
@app.post("/api/contact")
async def handle_contact(form: ContactForm):
    entry = {
        "name": form.name,
        "contact": form.contact,
        "message": form.message,
        "project": form.project or "",
        "timestamp": datetime.now().isoformat(),
    }

    # Save to submissions.json
    submissions = []
    if SUBMISSIONS_FILE.exists():
        try:
            with open(SUBMISSIONS_FILE, encoding="utf-8") as f:
                submissions = json.load(f)
        except (json.JSONDecodeError, OSError):
            submissions = []
    submissions.append(entry)
    with open(SUBMISSIONS_FILE, "w", encoding="utf-8") as f:
        json.dump(submissions, f, ensure_ascii=False, indent=2)

    # Telegram notification (fire-and-forget)
    if TELEGRAM_BOT_TOKEN:
        import httpx

        text = (
            f"📩 <b>Новая заявка с сайта!</b>\n\n"
            f"👤 <b>Имя:</b> {entry['name']}\n"
            f"📞 <b>Контакты:</b> {entry['contact']}\n"
            f"💬 <b>Сообщение:</b> {entry['message']}\n"
            f"📁 <b>Проект:</b> {entry.get('project', '—')}\n"
            f"🕐 <b>Время:</b> {entry['timestamp']}"
        )
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                await client.post(
                    f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage",
                    json={
                        "chat_id": TELEGRAM_ADMIN_ID,
                        "text": text,
                        "parse_mode": "HTML",
                    },
                )
        except Exception as e:
            print(f"Telegram notify error: {e}")

    return {"status": "ok"}


# ─── Healthcheck ────────────────────────────────────────────────────
@app.get("/health")
async def health():
    return {"status": "ok", "time": datetime.now().isoformat()}


# ─── Статика ────────────────────────────────────────────────────────
# Корректные MIME-типы (alpine python не всегда знает webp/woff2/avif)
import mimetypes as _mimetypes
for _ext, _mt in {
    ".webp": "image/webp", ".avif": "image/avif", ".svg": "image/svg+xml",
    ".woff2": "font/woff2", ".woff": "font/woff", ".webmanifest": "application/manifest+json",
    ".mp4": "video/mp4", ".webm": "video/webm",
}.items():
    _mimetypes.add_type(_mt, _ext)


def _resolve_static(path: str) -> Path:
    # Пустой путь → index.html
    if not path or path == "/":
        path = "index.html"

    # Безопасность: никаких восхождений в родительские директории
    if ".." in path or path.startswith("/"):
        raise HTTPException(status_code=404, detail="Not found")

    full_path = (ROOT / path).resolve()
    # Убеждаемся, что файл внутри ROOT
    if not str(full_path).startswith(str(ROOT)):
        raise HTTPException(status_code=404, detail="Not found")

    if not full_path.exists() or not full_path.is_file():
        raise HTTPException(status_code=404, detail="Not found")

    if not _is_safe_path(path):
        raise HTTPException(status_code=404, detail="Not found")

    return full_path


def _serve(path: str):
    """Единая логика статики: index-папки + 301 на канонический URL."""
    if ".." in path:
        raise HTTPException(status_code=404, detail="Not found")
    # Папка с index.html: /blog/ отдаётся, /blog → 301 на /blog/
    if path and path.endswith("/"):
        if (ROOT / path / "index.html").is_file():
            fp = (ROOT / path / "index.html").resolve()
            return FileResponse(fp, headers=cache_headers(str(fp)))
        return RedirectResponse(url="/" + path.rstrip("/"), status_code=301)

    # Слэш в конце у файла (/x.html/) → 301 без слэша
    if path and path.endswith(".html/"):
        return RedirectResponse(url="/" + path.rstrip("/"), status_code=301)

    # Путь без слэша, но это папка с index.html → 301 на вариант со слэшем
    if path and (ROOT / path).is_dir() and (ROOT / path / "index.html").is_file():
        return RedirectResponse(url="/" + path + "/", status_code=301)

    full_path = _resolve_static(path)
    return FileResponse(full_path, headers=cache_headers(str(full_path)))


@app.get("/{path:path}")
async def serve_static(path: str):
    return _serve(path)


# HEAD для краулеров (Яндекс/Google проверяют свежесть страницы HEAD-запросом)
@app.head("/{path:path}")
async def serve_static_head(path: str):
    return _serve(path)


# ─── Запуск ─────────────────────────────────────────────────────────
if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", "8080"))
    workers = int(os.getenv("WORKERS", "4"))
    print(f"SmartBot FastAPI on :{port} ({workers} workers)")
    print(f"Static root: {ROOT}")
    uvicorn.run(
        "server:app",
        host="0.0.0.0",
        port=port,
        workers=workers,
        log_level="info",
        access_log=False,
    )
