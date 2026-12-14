# -*- coding: utf-8 -*-
"""Phase 5 of the 2026-12 rebuild: the other page templates move onto the shared sections.

These pages are hand-edited HTML, so each change is an idempotent transform applied by ia_migrate.py
(transform() and refresh_chrome()). Existing copy is carried over; blocks that are generated from data
sit between HTML comment markers and are re-rendered on every run.
"""
import html as H
import re

import ia
import chrome
import photos as PH
from ia import FLEET, FLEET_BY_OLD, PAGES, TEL
from chrome import T, esc, lurl, money, rate, inclusion, ICON_CHEV_R, ICON_CHECK, ICON_WA, ICON_FB, ICON_MAIL, ICON_LINK, ICON_SHARE

BY_URL = {p["url"]: k for k, p in PAGES.items()}
LANDING_SECTIONS = ("experiences", "destinations", "events")
HUBS = ("services", "destinations", "events", "guides")


def marked(name, block):
    return f"<!-- myc-{name} START -->\n{block}\n<!-- myc-{name} END -->"


def put(s, name, block, anchor_re=None, before=True):
    """Re-render a marked block, or insert it at the first match of anchor_re (before or after it)."""
    pat = re.compile(rf"<!-- myc-{name} START -->.*?<!-- myc-{name} END -->", re.S)
    if pat.search(s):
        return pat.sub(lambda m: marked(name, block), s, count=1)
    if not anchor_re:
        return s
    m = re.search(anchor_re, s, re.S)
    if not m:
        return s
    i = m.start() if before else m.end()
    return s[:i] + marked(name, block) + "\n" + s[i:]


AFTER_HERO = r'<section class="myc-ph .*?</section>'


# ------------------------------------------------------------------ steps (experience, destination, event pages)
STEPS = {
    "en": ("How booking works", [
        ("Tell us the date", "Tell us your date, group size and the occasion. We answer 24/7 and check live availability while you&rsquo;re on the line."),
        ("We match the yacht", "We recommend the right boat from our 9-vessel fleet for your group and budget: no platforms, no broker markup."),
        ("Step aboard", "Meet us at our Miami River dock, about 10 minutes from Brickell and 15 from Miami Beach, and your captain takes it from there.")]),
    "es": ("Cómo funciona la reserva", [
        ("Díganos la fecha", "Díganos su fecha, el tamaño del grupo y la ocasión. Respondemos 24/7 y revisamos la disponibilidad al momento."),
        ("Elegimos el yate", "Le recomendamos el barco adecuado de nuestra flota de 9 embarcaciones para su grupo y presupuesto: sin plataformas ni comisión de intermediarios."),
        ("Suba a bordo", "Nos vemos en nuestro muelle del río Miami, a unos 10 minutos de Brickell y 15 de Miami Beach, y su capitán se encarga del resto.")]),
    "pt-BR": ("Como funciona a reserva", [
        ("Diga a data", "Diga a data, o tamanho do grupo e a ocasião. Respondemos 24/7 e verificamos a disponibilidade na hora."),
        ("Indicamos o iate", "Recomendamos o barco certo da nossa frota de 9 embarcações para o seu grupo e orçamento: sem plataformas nem comissão de intermediários."),
        ("Suba a bordo", "Encontre a gente no nosso píer no Miami River, a cerca de 10 minutos de Brickell e 15 de Miami Beach, e o capitão cuida do resto.")]),
}


def steps_block(old, lang):
    h, items = STEPS[lang]
    cells = "".join(f'<li><span class="myc-st-n">{i + 1}</span><h3 class="myc-h3">{t}</h3><p>{p}</p></li>' for i, (t, p) in enumerate(items))
    return (f'<div class="myc-steps3"><h2>{h}</h2><ol data-stagger>{cells}</ol>'
            f'<p class="myc-steps3-cta">{chrome.lead_button(old, lang, cls="myc-b myc-b-line", name="steps_" + old)}</p></div>')


# ------------------------------------------------------------------ prices: nine rows + what the price includes
def rates_block(lang="en"):
    t = T[lang]
    ask = t["ask_us"]
    rows = []
    for b in sorted(FLEET, key=lambda b: (-b["length"], -b["price"])):
        old = b["old"]
        _, card, _ = chrome.yacht_photos(old)
        cell = lambda h: money(rate(old, h)) if rate(old, h) else f'<span class="ask">{ask}</span>'
        rows.append(f"""<li class="myc-rr">
  <a class="myc-rr-photo" href="{lurl(old, lang)}" tabindex="-1" aria-hidden="true">{PH.picture(card["src"], "card", "", sizes="160px", widths=(480,), img_attrs=' role="presentation"')}</a>
  <p class="myc-rr-name"><a href="{lurl(old, lang)}">{esc(b["name"])}</a><span>{chrome.type_label(b, lang)}, {t["ft"].format(n=b["length"])}</span></p>
  <dl class="myc-rr-rates"><div><dt>{t["th_4h"]}</dt><dd>{cell(4)}</dd></div><div><dt>{t["th_6h"]}</dt><dd>{cell(6)}</dd></div><div><dt>{t["th_8h"]}</dt><dd>{cell(8)}</dd></div></dl>
  <p class="myc-rr-inc">{inclusion(old, lang)}</p>
  <a class="myc-tlink" href="{lurl(old, lang)}">{t["view_yacht"]}{ICON_CHEV_R}</a>
</li>""")
    inc = "".join(f"<li>{ICON_CHECK}<span>{esc(x)}</span></li>" for x in chrome.TRUST[lang])
    head = {"en": ("Rates", "Every yacht, <em>4, 6 and 8 hours</em>", "What the price <em>includes</em>"),
            "es": ("Tarifas", "Cada yate, <em>4, 6 y 8 horas</em>", "Qué <em>incluye</em> el precio"),
            "pt-BR": ("Tarifas", "Cada iate, <em>4, 6 e 8 horas</em>", "O que o preço <em>inclui</em>")}[lang]
    return f"""<section class="myc-sec myc-light myc-ratecard" aria-labelledby="ratecard-h">
        <div class="myc-wrap">
          <div data-reveal><p class="myc-eyebrow">{head[0]}</p><h2 class="myc-h2" id="ratecard-h">{head[1]}</h2></div>
          <ul class="myc-rr-list">
{chr(10).join(rows)}
          </ul>
          <p class="myc-glance-note">{t["card_fee"]}</p>
          <h3 class="myc-h3 myc-ratecard-sub">{head[2]}</h3>
          <ul class="myc-trust">{inc}</ul>
        </div>
      </section>"""


# ------------------------------------------------------------------ experiences hub: alternating photo / text rows
EXP_CARD_RE = re.compile(r'<a href="([^"]+)" class="myc-exp-card">\s*<img[^>]*src="([^"]+)"[^>]*alt="([^"]*)"[^>]*>\s*<div class="myc-exp-body"><h3>(.*?)</h3><p>(.*?)</p><span class="myc-exp-link">.*?</span></div>\s*</a>', re.S)
EXP_GRID_RE = re.compile(r'<div class="myc-exp-grid">(.*?)</div>\s*(?=<h2|<p|<div class="myc-cards|<!--)', re.S)


def exp_rows(s, lang="en"):
    m = EXP_GRID_RE.search(s)
    if not m:
        return s
    cards = EXP_CARD_RE.findall(m.group(1))
    if not cards:
        return s
    t = T[lang]
    low = min(b["price"] for b in FLEET)
    rows = []
    for href, src, alt, title, text in cards:
        old = BY_URL.get(href)
        pic = PH.picture(src.lstrip("/"), "gallery", H.unescape(alt), sizes="(max-width: 991px) 100vw, 700px")
        price = "" if old == "new-years-eve-yacht-miami" else f'<p class="myc-xr-price">{t["from_cap"]} {money(low)} {t["per4_short"]}</p>'
        btn = chrome.lead_button(old, lang, cls="myc-b myc-b-line", name="exp_row_" + (old or "x")) if old else ""
        rows.append(f"""<article class="myc-xr">
  <a class="myc-xr-photo" href="{href}" tabindex="-1" aria-hidden="true">{pic}</a>
  <div class="myc-xr-txt" data-reveal>
    <h3 class="myc-h2">{title}</h3>
    <p>{text}</p>
    {price}
    <div class="myc-xr-actions">{btn}<a class="myc-tlink" href="{href}">{"Read more" if lang == "en" else {"es": "Leer más", "pt-BR": "Leia mais"}[lang]}{ICON_CHEV_R}</a></div>
  </div>
</article>""")
    return s[:m.start()] + '<div class="myc-xrows">\n' + "\n".join(rows) + "\n</div>\n" + s[m.end():]


# ------------------------------------------------------------------ hubs: 4:5 photo cards instead of tiles
TILE_RE = re.compile(r'<a class="myc-tile" href="([^"]+)">\s*<img[^>]*src="([^"]+)"[^>]*alt="([^"]*)"[^>]*>\s*<div class="myc-tile-body"><p class="myc-tile-kicker">(.*?)</p><h3>(.*?)</h3><p>(.*?)</p><span class="myc-more">.*?</span></div>\s*</a>', re.S)


def tiles_to_cards(s):
    def one(m):
        href, src, alt, kicker, title, text = m.groups()
        pic = PH.picture(src.lstrip("/"), "portrait", H.unescape(alt), sizes="(max-width: 640px) 100vw, (max-width: 1119px) 50vw, 420px")
        return (f'<div class="myc-pcw"><a class="myc-pc" href="{href}">{pic}<span class="myc-pc-txt"><span class="myc-pc-l">{kicker}</span>'
                f'<h3 class="myc-pc-n">{title}</h3></span></a><p>{text}</p></div>')
    return TILE_RE.sub(one, s)


# ------------------------------------------------------------------ journal hub + articles
GUIDE_ITEM_RE = re.compile(r'<h2 class="myc-guide-list"><a href="([^"]+)">(.*?)</a></h2>\s*<p>(.*?)</p>', re.S)


def journal_hub(s, lang="en"):
    items = GUIDE_ITEM_RE.findall(s)
    if not items:
        return s
    t = T[lang]
    cards = []
    for href, title, text in items:
        old = BY_URL.get(href)
        src, focus = chrome.page_photo(old)
        cards.append(f'<article class="myc-jc"><a class="myc-jc-media" href="{href}" tabindex="-1" aria-hidden="true">{PH.picture(src, "card", chrome.photo_alt(src), sizes="(max-width: 640px) 100vw, 420px", focus=focus)}</a>'
                     f'<span class="myc-jc-cat">{t["nav_journal"]}</span><h2 class="myc-jc-title"><a href="{href}">{title}</a></h2><p>{text}</p></article>')
    first = GUIDE_ITEM_RE.search(s)
    last = list(GUIDE_ITEM_RE.finditer(s))[-1]
    return s[:first.start()] + '<div class="myc-jgrid">\n' + "\n".join(cards) + "\n</div>" + s[last.end():]


def share_row(old, lang="en"):
    t = T[lang]
    from urllib.parse import quote
    url = ia.lang_abs(old, lang)
    title = PAGES[old]["label"]
    return f"""<div class="myc-share myc-share-row" data-share data-url="{url}" data-title="{esc(title)}" data-copied="{esc(t["link_copied"])}">
  <p class="myc-share-l">{t["share"]}</p>
  <a class="myc-share-b" href="https://wa.me/?text={quote(title + " " + url, safe="")}" target="_blank" rel="noopener" aria-label="{t["share_wa"]}" data-track-name="share_whatsapp" data-track-location="share">{ICON_WA}</a>
  <a class="myc-share-b" href="https://www.facebook.com/sharer/sharer.php?u={quote(url, safe="")}" target="_blank" rel="noopener" aria-label="{t["share_fb"]}" data-track-name="share_facebook">{ICON_FB}</a>
  <a class="myc-share-b" href="mailto:?subject={quote(title, safe="")}&amp;body={quote(url, safe="")}" aria-label="{t["share_mail"]}" data-track-name="share_email" data-track-location="share">{ICON_MAIL}</a>
  <button type="button" class="myc-share-b" data-share-copy aria-label="{t["share_copy"]}" data-track-name="share_copy">{ICON_LINK}</button>
  <span class="myc-share-msg" role="status" aria-live="polite"></span>
  <button type="button" class="myc-b myc-b-line myc-share-native" data-share-native data-track-name="share_native">{ICON_SHARE}{t["share"]}</button>
</div>"""


# ------------------------------------------------------------------ FAQ: numbered topic cards with counts
def faq_topics(s):
    groups = re.findall(r'<section class="myc-faq-group" id="([^"]+)">\s*<h2>(.*?)</h2>(.*?)</section>', s, re.S)
    if not groups:
        return s
    cards = "".join(f'<li><a class="myc-topic" href="#{gid}"><span class="myc-topic-n">{i + 1:02d}</span><span class="myc-topic-t">{title}</span>'
                    f'<span class="myc-topic-c">{body.count("myc-faq-item")} questions</span></a></li>' for i, (gid, title, body) in enumerate(groups))
    block = f'<ul class="myc-topics">{cards}</ul>'
    if "<!-- myc-topics START -->" in s:
        return put(s, "topics", block)
    return re.sub(r'<ul class="myc-toc myc-chips">.*?</ul>', lambda m: marked("topics", block), s, count=1, flags=re.S)


# ------------------------------------------------------------------ add-ons: photo cards with a price or "On request"
def addons_block(lang="en"):
    t = T[lang]
    jet = chrome.RATES["jet_ski_usd"]
    items = [
        ("isabella", "Jet ski", f"{money(jet)} extra", "Jet skis are $%d extra. Ask for one when you book." % jet, "Jet ski"),
        ("empire", "Jacuzzi on board", "Included on the 85' Empire II", "The 85' Empire II with Jacuzzi is the only yacht in the fleet with a jacuzzi on board.", "Jacuzzi on the 85' Empire II"),
        ("azimut-lchaim", "Inflatable slide and water toys", "On request", "On the 65' Azimut L'chaim an inflatable slide and water toys are available at an additional cost.", "Slide and water toys on the 65' Azimut L'chaim"),
    ]
    cards = []
    for old, name, price, text, ctx in items:
        hero, _, focus = chrome.yacht_photos(old)
        pic = PH.picture(hero["src"], "card", chrome.alt_for(hero, lang), sizes="(max-width: 640px) 100vw, 420px", focus=focus)
        btn = chrome.lead_button("add-ons", lang, cls="myc-b myc-b-line", name="addon_" + old, label="Ask about this add-on",
                                 heading="Ask about an <em>add-on</em>", context="Add-on: " + ctx)
        cards.append(f'<article class="myc-ao"><div class="myc-ao-media">{pic}</div><h2 class="myc-h3">{esc(name)}</h2>'
                     f'<p class="myc-ao-price">{esc(price)}</p><p>{esc(text)}</p>{btn}</article>')
    return f"""<section class="myc-sec myc-light myc-addons" aria-label="Add-ons">
        <div class="myc-wrap"><div class="myc-ao-grid" data-stagger>
{chr(10).join(cards)}
        </div></div>
      </section>"""


# ------------------------------------------------------------------ about: principles accordion (+ team and reviews when data exists)
def about_block(lang="en"):
    import yacht_tpl, home_tpl
    h = home_tpl.HOME_I18N.get(lang, home_tpl.HOME)
    items = [(f"pr{i + 1}", q, f"<p>{a}</p>", i == 0) for i, (q, a) in enumerate(h["why"])]
    team = chrome.team_section(lang) if hasattr(chrome, "team_section") else ""
    reviews = chrome.reviews_section(lang) if hasattr(chrome, "reviews_section") else ""
    return f"""<section class="myc-sec myc-light myc-principles" aria-labelledby="principles-h">
        <div class="myc-wrap myc-col-wide">
          <p class="myc-eyebrow">{h["why_eyebrow"]}</p>
          <h2 class="myc-h2" id="principles-h">{h["principles_h"]}</h2>
          {yacht_tpl.acc(items, cls="myc-acc-q", level="h3")}
        </div>
      </section>
      {team}
      {reviews}"""


HIDDEN_OPEN_RE = re.compile(r'\s*<section[^>]*hidden aria-hidden="true" style="display:none;">')


def drop_hidden_sections(s):
    """Remove template sections that were only hidden with display:none (balanced, so nested sections go too)."""
    while True:
        m = HIDDEN_OPEN_RE.search(s)
        if not m:
            return s
        depth, i = 1, m.end()
        for t in re.finditer(r"<section\b|</section>", s[m.end():]):
            depth += 1 if t.group(0) != "</section>" else -1
            if depth == 0:
                i = m.end() + t.end()
                break
        else:
            return s
        s = s[:m.start()] + s[i:]


# ------------------------------------------------------------------ phase 7: older gallery images onto the photo pipeline
GALLERY_RE = re.compile(r'(<div class="myc-gallery[^"]*">)(.*?)(</div>)', re.S)
IMG_RE = re.compile(r'<img\b[^>]*\bsrc="/(photos/(?!d/)[^"]+)"[^>]*>')


def _original(src):
    """The full-size original next to an -800.webp copy, when it is still on disk."""
    if src.endswith("-800.webp"):
        stem = src[:-len("-800.webp")]
        for ext in (".jpg", ".jpeg", ".png", ".webp", ".avif"):
            if (ia.REPO / (stem + ext)).exists():
                return stem + ext
    return src


def pipeline_galleries(s):
    """<img> in the landing-page galleries -> <picture> (AVIF + WebP + JPEG, srcset, sizes, width/height, 4:3)."""
    def block(m):
        if "<picture" in m.group(2):
            return m.group(0)
        def img(i):
            tag = i.group(0)
            alt = re.search(r'\balt="([^"]*)"', tag)
            if not alt or not (ia.REPO / i.group(1)).exists():
                return tag
            return PH.picture(_original(i.group(1)), "gallery", H.unescape(alt.group(1)), sizes="(max-width: 767px) 100vw, 640px")
        return m.group(1) + IMG_RE.sub(img, m.group(2)) + m.group(3)
    return GALLERY_RE.sub(block, s)


# ------------------------------------------------------------------ entry point
def apply(old, s, lang):
    if old in chrome.SAME_AS_SKIP or lang != "en":
        return s
    p = PAGES[old]
    s = pipeline_galleries(s)
    if old == "miami-yacht-rental-prices":
        s = put(s, "rates", rates_block(lang), AFTER_HERO, before=False)
    if old == "services":
        s = exp_rows(s, lang)
    if old in ("destinations", "events"):
        s = tiles_to_cards(s)
    if (p["section"] in LANDING_SECTIONS and old not in HUBS) or old == "boat-rental-miami":
        s = put(s, "steps", steps_block(old, lang), r'<h2 id="faq">')
    if old == "guides":
        s = journal_hub(s, lang)
    if p["section"] == "guides" and old != "guides":
        s = s.replace('<main id="main" class="main-wrapper">', '<main id="main" class="main-wrapper myc-article">', 1)
        s = put(s, "share", share_row(old, lang), r'<div class="myc-content">', before=False)
    if old == "faq":
        s = faq_topics(s)
    if old == "add-ons":
        s = put(s, "addons", addons_block(lang), AFTER_HERO, before=False)
    if old == "about":
        s = drop_hidden_sections(s)
        s = put(s, "principles", about_block(lang), r'<section[^>]*class="about-private-section"')
    return s
