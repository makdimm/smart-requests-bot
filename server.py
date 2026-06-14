import http.server
import json
import os
import asyncio
from datetime import datetime

# Docker-совместимый путь
ROOT = os.path.dirname(os.path.abspath(__file__))
SUBMISSIONS_FILE = os.path.join(ROOT, "submissions.json")

# Telegram bot config
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_ADMIN_ID = os.getenv("TELEGRAM_ADMIN_ID", "7653823001")


def send_telegram_notification(entry: dict):
    """Отправка уведомления о заявке в Telegram (асинхронно)"""
    if not TELEGRAM_BOT_TOKEN:
        return

    text = (
        f"📩 <b>Новая заявка с сайта!</b>\n\n"
        f"👤 <b>Имя:</b> {entry['name']}\n"
        f"📞 <b>Контакты:</b> {entry['contact']}\n"
        f"💬 <b>Сообщение:</b> {entry['message']}\n"
        f"📁 <b>Проект:</b> {entry.get('project', '—')}\n"
        f"🕐 <b>Время:</b> {entry['timestamp']}"
    )
    
    try:
        import urllib.request
        payload = json.dumps({
            "chat_id": TELEGRAM_ADMIN_ID,
            "text": text,
            "parse_mode": "HTML"
        }).encode()
        req = urllib.request.Request(
            f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage",
            data=payload,
            headers={"Content-Type": "application/json"}
        )
        urllib.request.urlopen(req, timeout=10)
    except Exception as e:
        print(f"Telegram notify error: {e}")


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_POST(self):
        if self.path != '/api/contact':
            self.send_response(404)
            self.end_headers()
            return

        try:
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)
            data = json.loads(body)
        except:
            self.send_response(400)
            self.end_headers()
            return

        entry = {
            "name": data.get('name', '—'),
            "contact": data.get('contact', '—'),
            "message": data.get('message', '—'),
            "project": data.get('project', ''),
            "timestamp": datetime.now().isoformat()
        }

        # Save submissions
        submissions = []
        if os.path.exists(SUBMISSIONS_FILE):
            with open(SUBMISSIONS_FILE, encoding='utf-8') as f:
                submissions = json.load(f)
        submissions.append(entry)
        with open(SUBMISSIONS_FILE, 'w', encoding='utf-8') as f:
            json.dump(submissions, f, ensure_ascii=False, indent=2)

        # Send Telegram notification
        send_telegram_notification(entry)

        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps({"status": "ok"}).encode())

    def log_message(self, format, *args):
        pass  # Suppress logs


if __name__ == '__main__':
    port = int(os.getenv("PORT", "8080"))
    srv = http.server.HTTPServer(('0.0.0.0', port), Handler)
    print(f'SmartBot server on :{port} (static + API)')
    print(f'Telegram notifications: {"ON" if TELEGRAM_BOT_TOKEN else "OFF"}')
    srv.serve_forever()
