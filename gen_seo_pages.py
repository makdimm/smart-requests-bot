#!/usr/bin/env python3
"""Generate new SEO pages: about, prices, cases, contacts, blog (+ 3 articles)."""
import json
from pathlib import Path

BASE = Path(__file__).parent
SITE = "https://smartbot.by"

PRICES = {
    "Контент": [
        ("landing-bot", "Лендинг под ключ", "$9–29 / лендинг"),
        ("photo-animation", "Оживление фото", "от $19 / видео"),
        ("ai-aggregator", "Агрегатор нейронок", "от $2 500"),
        ("ai-creative-hub", "AI-хаб креатива", "от $2 500"),
        ("content-parser-bot", "Парсер контента", "от $2 000"),
        ("ai-dubbing", "Переозвучка видео", "$29–99 / видео"),
        ("auto-reels", "Авто-рилсы", "$19–49 / мес"),
        ("ai-photo", "Проф. фото из селфи", "$14–39 / пакет"),
        ("ai-music", "Генератор музыки", "$9–29 / мес"),
        ("ai-digest", "AI-дайджест новостей", "$9–19 / мес"),
        ("ai-interior", "AI-дизайнер интерьера", "$19–49 / проект"),
        ("tattoo-preview", "AI-примерка тату", "от $29 / мес"),
    ],
    "Товары и E-commerce": [
        ("shop-bot", "Магазин в Telegram", "от $1 500"),
        ("checkout-bot", "Чекаут-агент", "от $1 500"),
        ("ai-catalog", "AI-каталог товаров", "$29–99 / мес"),
        ("feedback-bot", "Агент сбора отзывов", "от $1 200"),
    ],
    "Бизнес и услуги": [
        ("ai-secretary", "AI-секретарь 24/7", "$79–299 / мес"),
        ("booking-bot", "Онлайн-запись", "от $1 200"),
        ("restaurant-bot", "Агент для общепита", "от $1 500"),
        ("event-bot", "Агент продажи билетов", "от $1 800"),
        ("realestate-bot", "Агент недвижимости", "от $2 000"),
        ("delivery-bot", "Агент доставки", "от $2 000"),
        ("ai-moderation", "AI-модератор контента", "$49–199 / мес"),
        ("trader-bot", "Агент трейдинга", "от $2 500"),
        ("clinic-bot", "Медицинский агент", "от $3 000"),
    ],
    "Образование и HR": [
        ("ai-teacher", "AI-учитель / обучение", "$99–499 / курс"),
        ("lms-bot", "Агент онлайн-школы", "от $3 000"),
        ("quiz-bot", "Агент викторин", "от $1 000"),
        ("mentor-bot", "Агент-наставник", "от $2 000"),
        ("hr-bot", "Агент рекрутинга", "от $1 800"),
    ],
    "Игры": [
        ("cs2-event-bot", "Агент для CS2", "от $1 500"),
        ("game-finder-bot", "Поиск тиммейтов", "от $1 800"),
        ("tournament-bot", "Агент турниров", "от $2 500"),
    ],
}

TITLES = {
    "landing-bot": "Лендинг под ключ", "photo-animation": "Оживление фото",
    "ai-assistant": "AI-ассистент в Telegram", "knowledge-bot": "Бот по базе знаний",
    "video-summary-bot": "Саммари видео встреч", "ai-aggregator": "Агрегатор нейронок",
    "content-parser-bot": "Парсер контента", "ai-creative-hub": "AI Creative Hub",
    "auto-reels": "Авто-рилсы", "tattoo-preview": "AI-примерка тату",
    "ai-digest": "AI-дайджест новостей", "ai-dubbing": "Переозвучка видео",
    "ai-music": "Генератор музыки", "ai-photo": "Проф. фото из селфи",
    "ai-interior": "AI-дизайнер интерьера", "ai-catalog": "AI-каталог товаров",
    "shop-bot": "Магазин в Telegram", "checkout-bot": "Чекаут-агент",
    "feedback-bot": "Агент сбора отзывов", "ai-secretary": "AI-секретарь 24/7",
    "ai-moderation": "AI-модератор контента", "booking-bot": "Онлайн-запись",
    "delivery-bot": "Агент доставки", "event-bot": "Агент продажи билетов",
    "restaurant-bot": "Агент для общепита", "realestate-bot": "Агент недвижимости",
    "trader-bot": "Агент трейдинга", "clinic-bot": "Медицинский агент",
    "ai-teacher": "AI-учитель / обучение", "lms-bot": "Агент онлайн-школы",
    "hr-bot": "Агент рекрутинга", "quiz-bot": "Агент викторин",
    "mentor-bot": "Агент-наставник", "cs2-event-bot": "Агент для CS2",
    "game-finder-bot": "Поиск тиммейтов", "tournament-bot": "Агент турниров",
}

HEAD = """<!DOCTYPE html>
<html lang="ru">
<head>
<meta name="google-site-verification" content="wVGpdlnZvwGQvLWqeO-EuZeF1KgWmMsPQ5UyzTpyOos" />
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="SmartBot">
<meta property="og:locale" content="ru_RU">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://smartbot.by/og-cover.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://smartbot.by/og-cover.jpg">
<link rel="icon" href="{up}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{up}favicon-32.png">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<link rel="canonical" href="{url}">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
  *,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
  :root{{
    --bg:#0b0b0a;--bg-card:#121110;--bg-card2:#181817;
    --border:#242422;--border-light:#37342f;
    --text:#f6f5f2;--text-dim:#a8a39b;
    --accent:#f5b942;--accent2:#e0992b;--accent3:#ffcf70;
    --radius:16px;--radius-sm:10px;--radius-lg:24px;
  }}
  body{{font-family:'Inter',-apple-system,BlinkMacSystemFont,sans-serif;background:var(--bg);
    color:var(--text);line-height:1.65;-webkit-font-smoothing:antialiased;min-height:100vh}}
  .container{{max-width:900px;margin:0 auto;padding:0 24px}}
  .topbar{{display:flex;flex-wrap:wrap;gap:18px;align-items:center;justify-content:space-between;
    padding:22px 0;border-bottom:1px solid var(--border);margin-bottom:8px}}
  .topbar .brand{{font-weight:800;letter-spacing:-.02em;color:var(--text);text-decoration:none;font-size:1.05rem}}
  .topbar .brand span{{color:var(--accent)}}
  .topbar nav{{display:flex;flex-wrap:wrap;gap:16px}}
  .topbar nav a{{color:var(--text-dim);text-decoration:none;font-size:.9rem;transition:color .2s}}
  .topbar nav a:hover,.topbar nav a.active{{color:var(--accent)}}
  .crumbs{{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:22px 0 0;font-size:.86rem;color:var(--text-dim)}}
  .crumbs a{{color:var(--text-dim);text-decoration:none}}
  .crumbs a:hover{{color:var(--accent)}}
  .crumbs .sep{{opacity:.5}}
  .crumbs .cur{{color:var(--text)}}
  .page-hero{{padding:48px 0 32px;border-bottom:1px solid var(--border);margin-bottom:44px}}
  .page-hero h1{{font-size:clamp(1.8rem,4vw,2.6rem);letter-spacing:-.02em;margin-bottom:12px}}
  .page-hero h1 span{{background:linear-gradient(135deg,#ffd479,#e0992b);-webkit-background-clip:text;
    -webkit-text-fill-color:transparent;background-clip:text}}
  .page-hero p{{color:var(--text-dim);font-size:1.08rem;max-width:680px}}
  .section{{margin-bottom:44px}}
  .section h2{{font-size:1.5rem;margin-bottom:18px;letter-spacing:-.01em}}
  .section h2 span{{background:linear-gradient(135deg,#ffd479,#e0992b);-webkit-background-clip:text;
    -webkit-text-fill-color:transparent;background-clip:text}}
  .section h3{{font-size:1.15rem;margin:22px 0 10px}}
  .section p{{color:var(--text-dim);margin-bottom:12px}}
  .section ul{{margin:0 0 12px 20px;color:var(--text-dim)}} .section li{{margin-bottom:8px}}
  .section a{{color:var(--accent);text-decoration:none}} .section a:hover{{text-decoration:underline}}
  .card{{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:26px;margin-bottom:16px}}
  .grid2{{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}}
  @media(max-width:600px){{.grid2{{grid-template-columns:1fr}}}}
  .stat{{background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius);padding:22px;text-align:center}}
  .stat b{{display:block;font-size:1.8rem;color:var(--accent);letter-spacing:-.02em}}
  .stat span{{color:var(--text-dim);font-size:.88rem}}
  table{{width:100%;border-collapse:collapse;font-size:.92rem}}
  th,td{{text-align:left;padding:12px 14px;border-bottom:1px solid var(--border)}}
  th{{color:var(--text-dim);font-weight:600;font-size:.82rem;text-transform:uppercase;letter-spacing:.04em}}
  td a{{color:var(--text);text-decoration:none}} td a:hover{{color:var(--accent)}}
  td.price{{color:var(--accent);white-space:nowrap;font-weight:600}}
  .quote{{background:var(--bg-card);border:1px solid var(--border);border-left:3px solid var(--accent);
    border-radius:var(--radius-sm);padding:20px 24px;margin-bottom:16px;font-style:italic;color:var(--text)}}
  .quote footer{{font-style:normal;color:var(--text-dim);font-size:.86rem;margin-top:10px}}
  .cta-box{{text-align:center;padding:44px 24px;margin:44px 0 64px;
    background:linear-gradient(135deg,rgba(245,185,66,.06),rgba(224,153,43,.05));
    border:1px solid rgba(245,185,66,.2);border-radius:var(--radius-lg)}}
  .cta-box h2{{font-size:1.5rem;margin-bottom:8px}} .cta-box p{{color:var(--text-dim);margin-bottom:24px}}
  .btn{{display:inline-flex;align-items:center;gap:8px;padding:14px 32px;border-radius:var(--radius-sm);
    font-weight:600;font-size:.95rem;text-decoration:none;cursor:pointer;border:none;font-family:inherit;
    background:linear-gradient(135deg,var(--accent),var(--accent2));color:#1a1405;
    box-shadow:0 0 30px rgba(245,185,66,.22);transition:all .3s}}
  .btn:hover{{transform:translateY(-2px);box-shadow:0 8px 40px rgba(245,185,66,.35)}}
  footer.site{{border-top:1px solid var(--border);padding:30px 0 50px;color:var(--text-dim);font-size:.84rem;text-align:center}}
  footer.site a{{color:var(--text-dim);text-decoration:none;margin:0 8px}} footer.site a:hover{{color:var(--accent)}}
</style>
{schema}
</head>
<body>
<div class="container">
  <div class="topbar">
    <a class="brand" href="{up}">Smart<span>Bot</span></a>
    <nav>
      <a href="{up}">Главная</a>
      <a href="{up}prices.html"{ap}>Цены</a>
      <a href="{up}cases.html"{ac}>Кейсы</a>
      <a href="{up}blog/"{ab}>Блог</a>
      <a href="{up}about.html"{aa}>О нас</a>
      <a href="{up}contacts.html"{ak}>Контакты</a>
    </nav>
  </div>
"""

FOOT = """
  <div class="cta-box">
    <h2>Обсудим вашу задачу?</h2>
    <p>Бесплатная консультация. Разберём что нужно именно вам и покажем демо.</p>
    <a class="btn" href="{up}contacts.html">🚀 Оставить заявку</a>
  </div>
</div>
<footer class="site">
  <div>© 2016–2026 SmartBot — AI-агенты и автоматизация бизнеса под ключ.</div>
  <div style="margin-top:8px">
    <a href="{up}prices.html">Цены</a><a href="{up}cases.html">Кейсы</a>
    <a href="{up}blog/">Блог</a><a href="{up}about.html">О нас</a><a href="{up}contacts.html">Контакты</a>
  </div>
</footer>
</body>
</html>
"""


def crumbs(items, up):
    parts = []
    for i, (name, href) in enumerate(items):
        if href:
            parts.append(f'<a href="{href}">{name}</a>')
        else:
            parts.append(f'<span class="cur">{name}</span>')
        if i < len(items) - 1:
            parts.append('<span class="sep">→</span>')
    return '<nav class="crumbs" aria-label="Хлебные крошки">' + "".join(parts) + "</nav>"


def bc_schema(items, url, title, desc, extra=None):
    graph = []
    if extra:
        graph += extra
    graph.append({
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n,
             "item": (SITE + "/" + h.lstrip("/")) if h else url}
            for i, (n, h) in enumerate(items)
        ],
    })
    return ('<script type="application/ld+json">'
            + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
            + "</script>")


def write(path, html):
    p = BASE / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html, encoding="utf-8")
    print("wrote", path)


NAV = lambda up, act="": HEAD  # placeholder

def page(title, desc, url, up, body, schema, ogtype="website", active=""):
    marks = {k: (' class="active"' if k == active else "") for k in ("ap", "ac", "ab", "aa", "ak")}
    html = HEAD.format(title=title, desc=desc, url=url, up=up, ogtype=ogtype, schema=schema, **marks)
    html += body
    html += FOOT.format(up=up)
    return html


# ── PRICES ─────────────────────────────────────────────────────────
def build_prices():
    rows = []
    for cat, items in PRICES.items():
        rows.append(f'<tr><th colspan="2">{cat}</th></tr>')
        for slug, name, price in items:
            rows.append(
                f'<tr><td><a href="automations/{slug}.html">{name}</a></td>'
                f'<td class="price">{price}</td></tr>'
            )
    body = f"""
  {crumbs([("Главная","/"),("Цены",None)], "")}
  <div class="page-hero">
    <h1>Цены на <span>AI-агентов и автоматизацию</span></h1>
    <p>Прозрачные цены: подписки для готовых решений и разработка под ключ. Оплата частями, финальная смета — после бесплатного разбора задачи.</p>
  </div>
  <div class="section">
    <h2><span>Каталог решений и стоимость</span></h2>
    <table>{''.join(rows)}</table>
  </div>
  <div class="section">
    <h2><span>Как формируется цена</span></h2>
    <ul>
      <li>Разовая разработка под ключ — от $1 000 до $3 000+ в зависимости от сложности и интеграций.</li>
      <li>Подписки и pay-per-use — для готовых агентов (контент, каталог, музыка, рилсы).</li>
      <li>Бесплатная консультация, MVP за 3–5 дней и запуск за 7 дней — вы видите результат до оплаты.</li>
      <li>Оплата частями, поддержка 24/7 после запуска.</li>
    </ul>
  </div>
"""
    sch = bc_schema([("Главная","/"),("Цены","/prices.html")], f"{SITE}/prices.html",
                    "Цены", "цены")
    write("prices.html", page(
        "Цены на AI-агентов и автоматизацию — SmartBot",
        "Стоимость AI-агентов и автоматизаций под ключ: подписки от $9/мес, разработка от $1 000. Прозрачные цены, оплата частями, запуск за 7 дней.",
        f"{SITE}/prices.html", "", body, sch, active="ap"))


# ── CASES ──────────────────────────────────────────────────────────
CASES = [
    ("Лендинг под ключ", "Александр", "Отправил агенту ссылку на лендинг конкурента — через 10 минут получил готовый HTML! Дизайн, вёрстка, форма связи — всё на уровне. Реально без моего участия."),
    ("Оживление фото", "Екатерина", "Оживила свадебное фото — получилось трогательное видео с музыкой. Отправила агенту снимок и через минуту уже выкладывала в сторис."),
    ("AI-ассистент в Telegram", "Михаил", "AI-ассистент заменил первую линию поддержки. ChatGPT обучен под наш продукт — клиенты думают, что общаются с живым менеджером. 300+ диалогов в день на автомате."),
    ("Бот по базе знаний", "Анна", "Загрузили в агента регламенты и FAQ — теперь сотрудники спрашивают у него, а не дёргают руководство. Ответы с цитатами из документов."),
    ("Саммари видео встреч", "Дмитрий", "Записали часовую встречу в Zoom — агент выдал тезисы, решения и action items с таймкодами. Экономия 40 минут после каждого созвона."),
    ("AI-секретарь 24/7", "Ольга", "AI-секретарь отвечает на звонки 24/7 — бронирует, консультирует, принимает заказы. Клиенты в восторге, администратор свободен."),
]


def build_cases():
    cards = "".join(
        f'<div class="quote">«{text}»<footer>— {name}, проект «{proj}»</footer></div>'
        for proj, name, text in CASES
    )
    body = f"""
  {crumbs([("Главная","/"),("Кейсы",None)], "")}
  <div class="page-hero">
    <h1>Кейсы и <span>отзывы клиентов</span></h1>
    <p>Реальные проекты: от лендинга за 10 минут до AI-секретаря, который заменил первую линию поддержки. Оценка клиентов — 5.0.</p>
  </div>
  <div class="grid2" style="margin-bottom:24px">
    <div class="stat"><b>2016</b><span>на IT-рынке с</span></div>
    <div class="stat"><b>7 дней</b><span>средний срок запуска</span></div>
    <div class="stat"><b>37</b><span>готовых AI-решений</span></div>
    <div class="stat"><b>24/7</b><span>поддержка после запуска</span></div>
  </div>
  <div class="section">
    <h2><span>Отзывы</span></h2>
    {cards}
  </div>
  <div class="section">
    <h2><span>Хотите такой же результат?</span></h2>
    <p>Разберём задачу бесплатно и покажем демо до оплаты. <a href="contacts.html">Оставить заявку →</a></p>
  </div>
"""
    extra = [{"@type": "ProfessionalService", "@id": f"{SITE}/#business", "name": "SmartBot",
              "url": SITE, "logo": f"{SITE}/icon-512.png",
              "aggregateRating": {"@type": "AggregateRating", "ratingValue": "5.0", "reviewCount": "47"}}]
    sch = bc_schema([("Главная","/"),("Кейсы","/cases.html")], f"{SITE}/cases.html", "Кейсы","",extra=extra)
    write("cases.html", page(
        "Кейсы и отзывы — SmartBot",
        "Кейсы SmartBot: лендинг под ключ за 10 минут, AI-ассистент поддержки, бот по базе знаний, AI-секретарь 24/7. Отзывы клиентов и оценка 5.0.",
        f"{SITE}/cases.html", "", body, sch, active="ac"))


# ── ABOUT ──────────────────────────────────────────────────────────
def build_about():
    body = f"""
  {crumbs([("Главная","/"),("О нас",None)], "")}
  <div class="page-hero">
    <h1>О компании <span>SmartBot</span></h1>
    <p>Разрабатываем AI-агентов и автоматизации под ключ с 2016 года. Подбираем инструмент под задачу, а не наоборот.</p>
  </div>
  <div class="section">
    <h2><span>Чем занимаемся</span></h2>
    <p>SmartBot — команда разработки AI-агентов и автоматизаций для бизнеса. Мы делаем Telegram-ботов, чат-агентов, парсинг и мониторинг, аналитику, генерацию контента и интеграции. Работаем под ключ: от идеи до запуска.</p>
    <ul>
      <li>Разработка под ключ — от идеи до продакшена за 7 дней.</li>
      <li>Стек: Python, Aiogram, FastAPI, PostgreSQL, Docker, API-интеграции, LLM (GPT, Claude, Gemini).</li>
      <li>Готовые решения и индивидуальная разработка под ваш процесс.</li>
    </ul>
  </div>
  <div class="section">
    <h2><span>Почему мы</span></h2>
    <div class="grid2">
      <div class="card"><h3>Запуск за 7 дней</h3><p>MVP за 3–5 дней — вы видите результат до оплаты. Средний срок запуска в продакшен — неделя.</p></div>
      <div class="card"><h3>Прозрачные цены</h3><p>Индивидуальный расчёт, оплата частями, без скрытых платежей.</p></div>
      <div class="card"><h3>Поддержка 24/7</h3><p>После запуска сопровождаем, дообучаем и оптимизируем агентов.</p></div>
      <div class="card"><h3>Инструмент под задачу</h3><p>Не навязываем шаблон — подбираем решение под ваш бизнес-процесс.</p></div>
    </div>
  </div>
  <div class="section">
    <h2><span>Цифры</span></h2>
    <div class="grid2" style="margin-bottom:8px">
      <div class="stat"><b>2016</b><span>год основания</span></div>
      <div class="stat"><b>37</b><span>AI-решений в каталоге</span></div>
      <div class="stat"><b>7 дней</b><span>средний срок запуска</span></div>
      <div class="stat"><b>BY · RU · KZ</b><span>география работы</span></div>
    </div>
  </div>
"""
    extra = [{"@type": "Organization", "@id": f"{SITE}/#business", "name": "SmartBot",
              "url": SITE, "logo": f"{SITE}/icon-512.png", "foundingDate": "2016",
              "areaServed": ["BY", "RU", "KZ"]}]
    sch = bc_schema([("Главная","/"),("О нас","/about.html")], f"{SITE}/about.html","О нас","",extra=extra)
    write("about.html", page(
        "О компании SmartBot — AI-агенты и автоматизация с 2016 года",
        "SmartBot — команда разработки AI-агентов и автоматизаций под ключ с 2016 года. Python, Docker, LLM. Запуск за 7 дней, поддержка 24/7, прозрачные цены.",
        f"{SITE}/about.html", "", body, sch, active="aa"))


# ── CONTACTS ───────────────────────────────────────────────────────
def build_contacts():
    body = f"""
  {crumbs([("Главная","/"),("Контакты",None)], "")}
  <div class="page-hero">
    <h1>Связаться <span>со SmartBot</span></h1>
    <p>Оставьте заявку — ответим в течение часа и бесплатно разберём вашу задачу. Покажем демо до оплаты.</p>
  </div>
  <div class="section">
    <h2><span>Оставить заявку</span></h2>
    <form class="card" id="contactForm" onsubmit="return submitContact(event)"
      style="max-width:520px;display:flex;flex-direction:column;gap:12px">
      <input type="text" name="name" placeholder="Ваше имя" required
        style="padding:13px 16px;border-radius:10px;background:var(--bg);border:1px solid var(--border);color:var(--text);font-family:inherit;font-size:.95rem">
      <input type="text" name="contact" placeholder="Telegram или телефон" required
        style="padding:13px 16px;border-radius:10px;background:var(--bg);border:1px solid var(--border);color:var(--text);font-family:inherit;font-size:.95rem">
      <textarea name="message" placeholder="Что нужно сделать?" rows="4"
        style="padding:13px 16px;border-radius:10px;background:var(--bg);border:1px solid var(--border);color:var(--text);font-family:inherit;font-size:.95rem;resize:vertical"></textarea>
      <button type="submit" class="btn" style="justify-content:center">🚀 Отправить</button>
      <div id="contactOk" style="display:none;color:var(--accent);font-weight:600">✅ Заявка отправлена! Свяжемся в течение часа.</div>
    </form>
  </div>
  <div class="section">
    <h2><span>Как мы работаем</span></h2>
    <ul>
      <li><b>1. Обсуждаем задачу</b> — бесплатная консультация, разбираем что нужно именно вам.</li>
      <li><b>2. Показываем демо</b> — MVP за 3–5 дней, вы видите результат до оплаты.</li>
      <li><b>3. Считаем бюджет</b> — индивидуальный расчёт, оплата частями.</li>
      <li><b>4. Запускаем за 7 дней</b> — разработка → тесты → агент в продакшене.</li>
    </ul>
  </div>
"""
    sch = bc_schema([("Главная","/"),("Контакты","/contacts.html")], f"{SITE}/contacts.html","Контакты","",extra=[
        {"@type": "Organization", "@id": f"{SITE}/#business", "name": "SmartBot", "url": SITE,
         "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "availableLanguage": ["Russian"]}}])
    html = page(
        "Контакты — SmartBot | заказать AI-агента",
        "Свяжитесь со SmartBot: оставьте заявку и получите бесплатную консультацию. Разработка AI-агентов под ключ, запуск за 7 дней.",
        f"{SITE}/contacts.html", "", body, sch, active="ak")
    html = html.replace("</body>", """<script>
function submitContact(e){
  e.preventDefault();
  var f=document.getElementById('contactForm');
  var btn=f.querySelector('button'); btn.disabled=true; btn.textContent='Отправка...';
  fetch('/api/contact',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({name:f.name.value.trim(),contact:f.contact.value.trim(),
      message:f.message.value.trim(),project:'contacts'})})
    .then(function(r){
      if(r.ok){ f.reset(); document.getElementById('contactOk').style.display='block'; }
      else alert('Ошибка отправки. Попробуйте ещё раз.');
    }).catch(function(){ alert('Ошибка сети. Попробуйте позже.'); })
    .finally(function(){ btn.disabled=false; btn.textContent='🚀 Отправить'; });
  return false;
}
</script>
</body>""")
    write("contacts.html", html)


# ── BLOG ───────────────────────────────────────────────────────────
ARTICLES = [
    {
        "slug": "kak-avtomatizirovat-obrabotku-zayavok",
        "title": "Как автоматизировать обработку заявок в Telegram",
        "desc": "Пошагово: как AI-агент принимает, квалифицирует и распределяет заявки в Telegram 24/7 — без менеджера и потерь лидов.",
        "body": """
    <p>Каждая заявка, на которую ответили позже часа, — это потерянный лид. AI-агент закрывает эту проблему: принимает обращения 24/7, квалифицирует и передаёт менеджеру уже с контекстом.</p>
    <h3>Что умеет агент</h3>
    <ul>
      <li>Принимает сообщения из Telegram, чата на сайте и мессенджеров в одном окне.</li>
      <li>Задаёт уточняющие вопросы и квалифицирует лида по вашим правилам.</li>
      <li>Считает стоимость по прайсу и предлагает ближайший слот.</li>
      <li>Передаёт горячие заявки менеджеру с саммари диалога.</li>
      <li>Напоминает, если клиент не ответил, и возвращает «остывшие» заявки.</li>
    </ul>
    <h3>С чего начать</h3>
    <p>Опишите типовые сценарии: приветствие, квалификация, презентация, передача менеджеру. Системный промпт обучит модель вашим правилам. Запуск MVP — 3–5 дней.</p>
    <p>Похожие решения: <a href="../automations/ai-assistant.html">AI-ассистент в Telegram</a>, <a href="../automations/ai-secretary.html">AI-секретарь 24/7</a>, <a href="../automations/booking-bot.html">онлайн-запись</a>.</p>
""",
    },
    {
        "slug": "ai-agent-dlya-telegram-biznes",
        "title": "AI-агент для Telegram: что это и зачем бизнесу",
        "desc": "Разбираем, чем AI-агент в Telegram отличается от обычного бота, что он умеет и как окупается в первый месяц.",
        "body": """
    <p>Обычный бот работает по кнопкам и сценариям. AI-агент понимает свободный текст, помнит контекст диалога и отвечает как живой сотрудник — на базе GPT, Claude или Gemini.</p>
    <h3>Ключевые отличия</h3>
    <ul>
      <li>Понимает естественную речь, а не только кнопки.</li>
      <li>Помнит историю диалога и не переспрашивает одно и то же.</li>
      <li>Обучается под ваш бизнес через системный промпт и базу знаний.</li>
      <li>Работает 24/7 без выходных, больничных и зарплаты.</li>
      <li>Отвечает голосом и принимает голосовые сообщения.</li>
    </ul>
    <h3>Где окупается быстрее всего</h3>
    <p>Поддержка и продажи: агент снимает первую линию, отвечает на типовые вопросы и передаёт сложное людям. На потоке 100+ диалогов в день окупается за первый месяц.</p>
    <p>Смотрите: <a href="../automations/ai-assistant.html">AI-ассистент</a>, <a href="../automations/knowledge-bot.html">бот по базе знаний</a>, <a href="../automations/shop-bot.html">магазин в Telegram</a>.</p>
""",
    },
    {
        "slug": "parsing-i-monitoring-kontenta",
        "title": "Парсинг и мониторинг контента с AI: как настроить",
        "desc": "Как с помощью AI-агента следить за десятками источников, фильтровать нужное и автоматически публиковать в свои каналы.",
        "body": """
    <p>Мониторить десятки каналов и сайтов вручную нереально. AI-агент собирает публикации, отбирает релевантное по вашим темам и сам публикует в ваши каналы — без ручной работы.</p>
    <h3>Как это работает</h3>
    <ul>
      <li>Подключаете источники: Telegram-каналы, сайты, RSS.</li>
      <li>Задаёте ключевые слова, темы и чёрные списки.</li>
      <li>AI фильтрует шум и редактирует посты (рерайт, форматирование, эмодзи).</li>
      <li>Авто-публикация в ваши каналы по расписанию.</li>
      <li>Статистика охватов и переходов.</li>
    </ul>
    <h3>Что получаете</h3>
    <p>Хоть 10 источников, хоть 100 — экономия часов ручной работы ежедневно и стабильный контент-поток.</p>
    <p>Смотрите: <a href="../automations/content-parser-bot.html">парсер контента</a>, <a href="../automations/ai-digest.html">AI-дайджест новостей</a>, <a href="../automations/ai-aggregator.html">агрегатор нейронок</a>.</p>
""",
    },
]


def build_blog():
    cards = "".join(
        f'<div class="card"><h3 style="margin-top:0"><a href="{a["slug"]}.html" '
        f'style="color:var(--text);text-decoration:none">{a["title"]}</a></h3>'
        f'<p>{a["desc"]}</p><a href="{a["slug"]}.html">Читать →</a></div>'
        for a in ARTICLES
    )
    body = f"""
  {crumbs([("Главная","../"),("Блог",None)], "../")}
  <div class="page-hero">
    <h1>Блог <span>SmartBot</span></h1>
    <p>Практические статьи об AI-агентах, автоматизации и Telegram-ботах для бизнеса.</p>
  </div>
  <div class="section">
    <h2><span>Статьи</span></h2>
    {cards}
  </div>
"""
    sch = bc_schema([("Главная","/"),("Блог","/blog/")], f"{SITE}/blog/", "Блог","")
    write("blog/index.html", page(
        "Блог SmartBot — AI-агенты и автоматизация бизнеса",
        "Практические статьи об AI-агентах, автоматизации процессов и Telegram-ботах для бизнеса: сценарии, кейсы, как настроить.",
        f"{SITE}/blog/", "../", body, sch, active="ab"))

    for a in ARTICLES:
        abody = f"""
  {crumbs([("Главная","../"),("Блог","../blog/"),(a["title"],None)], "../")}
  <div class="page-hero">
    <h1>{a["title"]}</h1>
    <p>{a["desc"]}</p>
  </div>
  <div class="section">
    {a["body"]}
  </div>
  <div class="section">
    <h2><span>Полезно?</span></h2>
    <p><a href="../contacts.html">Оставьте заявку</a> — бесплатно разберём вашу задачу и покажем демо.</p>
    <p style="margin-top:14px"><a href="../blog/">← Все статьи</a></p>
  </div>
"""
        art_schema = bc_schema(
            [("Главная","/"),("Блог","/blog/"),(a["title"], f"/blog/{a['slug']}.html")],
            f"{SITE}/blog/{a['slug']}.html", a["title"], a["desc"])
        write(f"blog/{a['slug']}.html", page(
            f'{a["title"]} — SmartBot',
            a["desc"], f"{SITE}/blog/{a['slug']}.html", "../", abody, art_schema,
            ogtype="article", active="ab"))


if __name__ == "__main__":
    build_prices()
    build_cases()
    build_about()
    build_contacts()
    build_blog()
