#!/usr/bin/env python3
"""SEO round 2: breadcrumbs + BreadcrumbList, related-services block, schema enrichment.
Idempotent-ish: skips files already patched (marker 'crumbs')."""
import json
import re
from pathlib import Path

BASE = Path(__file__).parent
AUTO = BASE / "automations"

CATS = {
    "landing-bot": "Контент", "photo-animation": "Контент", "ai-assistant": "Контент",
    "knowledge-bot": "Контент", "video-summary-bot": "Контент", "ai-aggregator": "Контент",
    "content-parser-bot": "Контент", "auto-reels": "Контент", "tattoo-preview": "Контент",
    "ai-digest": "Контент", "ai-dubbing": "Контент", "ai-music": "Контент",
    "ai-creative-hub": "Контент", "ai-photo": "Контент", "ai-interior": "Контент",
    "ai-catalog": "Товары", "shop-bot": "Товары", "checkout-bot": "Товары", "feedback-bot": "Товары",
    "ai-secretary": "Бизнес", "ai-moderation": "Безопасность", "booking-bot": "Услуги",
    "delivery-bot": "Логистика", "event-bot": "События", "restaurant-bot": "Общепит",
    "realestate-bot": "Недвижимость", "trader-bot": "Финтех", "clinic-bot": "Медицина",
    "ai-teacher": "Образование", "lms-bot": "Образование", "hr-bot": "Кадры",
    "quiz-bot": "Образование", "mentor-bot": "Кадры", "cs2-event-bot": "Игры",
    "game-finder-bot": "Игры", "tournament-bot": "Игры",
}

CRUMB_CSS = """
  /* --- SEO: breadcrumbs + related --- */
  .crumbs{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:32px 0 0;font-size:.86rem;color:var(--text-dim)}
  .crumbs a{color:var(--text-dim);text-decoration:none;transition:color .2s}
  .crumbs a:hover{color:var(--accent)}
  .crumbs .sep{opacity:.5}
  .crumbs .cur{color:var(--text)}
  .related{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}
  @media(max-width:600px){.related{grid-template-columns:1fr}}
  .related a{padding:12px 16px;background:var(--bg-card);border:1px solid var(--border);
    border-radius:10px;color:var(--text);text-decoration:none;font-size:.9rem;display:flex;
    justify-content:space-between;gap:8px;transition:border-color .2s,color .2s}
  .related a:hover{border-color:var(--accent);color:var(--accent)}
"""


def load_pages():
    pages = {}
    for p in sorted(AUTO.glob("*.html")):
        h = p.read_text(encoding="utf-8")
        m = re.search(r"<h1>(.*?)</h1>", h, re.S)
        title = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else p.stem
        d = re.search(r'<meta name="description" content="(.*?)"', h)
        pages[p.stem] = {"file": p, "title": title, "desc": d.group(1) if d else ""}
    return pages


def related_for(slug, pages):
    cat = CATS.get(slug)
    same = [s for s in pages if s != slug and CATS.get(s) == cat]
    other = [s for s in pages if s != slug and CATS.get(s) != cat]
    pick = same[:5]
    if len(pick) < 4:
        pick += other[: 4 - len(pick)]
    return pick[:5]


def breadcrumb_jsonld(title, slug):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://smartbot.by/"},
            {"@type": "ListItem", "position": 2, "name": title,
             "item": f"https://smartbot.by/automations/{slug}.html"},
        ],
    }


def enrich_graph(graph, title, slug):
    # add BreadcrumbList if absent
    if not any(n.get("@type") == "BreadcrumbList" for n in graph):
        graph.append(breadcrumb_jsonld(title, slug))
    # enrich Organization provider
    for node in graph:
        if node.get("@type") == "Service" and isinstance(node.get("provider"), dict):
            prov = node["provider"]
            prov.setdefault("@id", "https://smartbot.by/#business")
            prov["@type"] = "Organization"
            prov["logo"] = "https://smartbot.by/icon-512.png"
            prov["areaServed"] = ["BY", "RU", "KZ"]
    return graph


def patch(slug, info, pages):
    f = info["file"]
    h = f.read_text(encoding="utf-8")
    if "class=\"crumbs\"" in h:
        return False  # already done
    title = info["title"]

    # 1) CSS
    h = h.replace("</style>", CRUMB_CSS + "</style>", 1)

    # 2) visual breadcrumbs: replace the .back link
    back = re.search(r'<a href="/" class="back">.*?</a>', h, re.S)
    crumb = (
        '<nav class="crumbs" aria-label="Хлебные крошки">'
        '<a href="/">Главная</a><span class="sep">→</span>'
        '<a href="/#cases">AI-решения</a><span class="sep">→</span>'
        f'<span class="cur">{title}</span></nav>'
    )
    if back:
        h = h[: back.start()] + crumb + h[back.end():]

    # 3) related services before cta-box
    rel = related_for(slug, pages)
    if rel and '<div class="cta-box">' in h:
        links = "\n".join(
            f'      <a href="{s}.html"><span>{pages[s]["title"]}</span><span>→</span></a>' for s in rel
        )
        block = (
            '  <div class="section">\n'
            '    <h2><span>Похожие услуги</span></h2>\n'
            f'    <div class="related">\n{links}\n    </div>\n'
            '  </div>\n\n'
        )
        h = h.replace('  <div class="cta-box">', block + '  <div class="cta-box">', 1)

    # 4) JSON-LD enrichment
    def fix_ld(m):
        try:
            data = json.loads(m.group(1))
        except json.JSONDecodeError:
            return m.group(0)
        graph = data.get("@graph")
        if isinstance(graph, list):
            data["@graph"] = enrich_graph(graph, title, slug)
        return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"

    h = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix_ld, h, count=1, flags=re.S)

    f.write_text(h, encoding="utf-8")
    return True


def main():
    pages = load_pages()
    n = 0
    for slug, info in pages.items():
        if patch(slug, info, pages):
            n += 1
    print(f"patched {n}/{len(pages)} automation pages")


if __name__ == "__main__":
    main()
