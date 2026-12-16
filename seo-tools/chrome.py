# -*- coding: utf-8 -*-
"""Shared page chrome: skip link, header (dropdowns + mobile menu), footer, sticky bar,
booking modal, fleet cards and the document shell used by generated pages.

Every function returns an HTML string with final (clean) URLs and root-absolute assets.
"""
import html as H
import json
from pathlib import Path
import ia
import photos as PH
from ia import (FLEET, PAGES, EXPERIENCES, DESTINATIONS, EVENTS, GUIDES, SITE, TEL, PHONE_DISPLAY, PHONE_SCHEMA, EMAIL,
                ADDRESS_LINE, ADDRESS_CITY, MAPS_URL, MAPS_CID, INSTAGRAM, LOGO, YEAR, wa_for, wa_url, url_of, lang_target,
                price_str, section_crumb)

# ---------------------------------------------------------------- labels per language
T = {
    "en": dict(boats="Boat rentals", skip="Skip to content", home="Home", yachts="Yachts", experiences="Experiences", destinations="Destinations",
               prices="Prices", guides="Guides", about="About", contact="Contact", book="Book a Yacht", call="Call",
               call_full=f"Call {PHONE_DISPLAY}", whatsapp="WhatsApp", menu_open="Open menu", menu_close="Close menu",
               all_fleet="View the full fleet", all_exp="All experiences", all_dest="All destinations", from_="from",
               per="/ 4 hours", hours4="4 hours", main_nav="Main", lang_nav="Language", mobile_nav="Mobile",
               footer_h="Let’s plan your private voyage now",
               footer_p="Call or WhatsApp with your date and group size. Captain and crew included, from $1,000 on the <a href=\"/yachts/50-flybridge\">50' Flybridge</a> for 4 hours.",
               tagline="Private yacht charters in Miami with captain and crew included. One dock on the Miami River, nine yachts from 25 to 85 feet, booked direct.",
               fleet="Fleet", exp_dest="Experiences &amp; Destinations", company="Company", all_yachts="All yachts &amp; prices",
               events="Miami events", gallery="Gallery", faq="FAQ", addons="Add-ons", book_short="Book a yacht",
               book_now="Check availability", view="View yacht", reviews="Read our Google reviews",
               breadcrumb="Breadcrumb", dock="Departs 668 NW N River Dr, Miami River"),
    "es": dict(boats="Alquiler de lanchas", skip="Saltar al contenido", home="Inicio", yachts="Yates", experiences="Experiencias", destinations="Destinos",
               prices="Precios", guides="Guías", about="Nosotros", contact="Contacto", book="Reservar un yate", call="Llamar",
               call_full=f"Llamar al {PHONE_DISPLAY}", whatsapp="WhatsApp", menu_open="Abrir menú", menu_close="Cerrar menú",
               all_fleet="Ver toda la flota", all_exp="Todas las experiencias", all_dest="Todos los destinos", from_="desde",
               per="/ 4 horas", hours4="4 horas", main_nav="Principal", lang_nav="Idioma", mobile_nav="Menú",
               footer_h="Planifiquemos su paseo privado",
               footer_p="Llame o escriba por WhatsApp con su fecha y cuántos son. Capitán y tripulación incluidos, desde $1,000 por 4 horas.",
               tagline="Alquiler de yates privados en Miami con capitán y tripulación incluidos. Un muelle en el río Miami, nueve yates de 25 a 85 pies, reserva directa.",
               fleet="Flota", exp_dest="Experiencias y destinos", company="Empresa", all_yachts="Todos los yates y precios",
               events="Eventos en Miami", gallery="Galería", faq="Preguntas frecuentes", addons="Extras", book_short="Reservar",
               book_now="Ver disponibilidad", view="Ver yate", reviews="Lee nuestras reseñas en Google",
               breadcrumb="Ruta de navegación", dock="Sale de 668 NW N River Dr, río Miami"),
    "pt-BR": dict(boats="Aluguel de lanchas", skip="Pular para o conteúdo", home="Início", yachts="Iates", experiences="Experiências", destinations="Destinos",
               prices="Preços", guides="Guias", about="Sobre", contact="Contato", book="Reservar um iate", call="Ligar",
               call_full=f"Ligar para {PHONE_DISPLAY}", whatsapp="WhatsApp", menu_open="Abrir menu", menu_close="Fechar menu",
               all_fleet="Ver toda a frota", all_exp="Todas as experiências", all_dest="Todos os destinos", from_="a partir de",
               per="/ 4 horas", hours4="4 horas", main_nav="Principal", lang_nav="Idioma", mobile_nav="Menu",
               footer_h="Vamos planejar o seu passeio privativo",
               footer_p="Ligue ou mande WhatsApp com a data e o número de pessoas. Capitão e tripulação inclusos, a partir de $1,000 por 4 horas.",
               tagline="Aluguel de iates privativos em Miami com capitão e tripulação inclusos. Um píer no Miami River, nove iates de 25 a 85 pés, reserva direta.",
               fleet="Frota", exp_dest="Experiências e destinos", company="Empresa", all_yachts="Todos os iates e preços",
               events="Eventos em Miami", gallery="Galeria", faq="Perguntas frequentes", addons="Extras", book_short="Reservar",
               book_now="Ver disponibilidade", view="Ver iate", reviews="Leia nossas avaliações no Google",
               breadcrumb="Navegação", dock="Sai de 668 NW N River Dr, Miami River"),
}

# Header, homepage hero and trust strip labels (redesign 2026-12-14).
# nav_fleet / nav_journal are the main-nav labels for /yachts and /guides (the URLs are unchanged).
# hero_eyebrow and hero_sub are (text, optional middle, end): the middle part is hidden on phones.
T["en"].update(nav_fleet="Fleet", nav_journal="Journal", book="Book a yacht",
               hero_eyebrow=("Private", " yacht", " charters · Miami"),
               hero_l1="Miami nights", hero_l2="start on a yacht",
               hero_sub=("Private day, sunset and evening charters across Biscayne Bay", ", planned around your guests and your night", "."),
               hero_fleet="Browse the fleet", price_v="From {price}", price_l="4 hour charter", price_m="From {price} / 4 hrs",
               contact_call="Call", contact_or="or", contact_wa="WhatsApp")
T["es"].update(nav_fleet="Flota", nav_journal="Revista",
               hero_eyebrow=("Charters privados", " en yate", " · Miami"),
               hero_l1="Las noches de Miami", hero_l2="empiezan en un yate",
               hero_sub=("Charters privados de día, al atardecer y de noche por la bahía de Biscayne", ", pensados para sus invitados y su noche", "."),
               hero_fleet="Ver la flota", price_v="Desde {price}", price_l="Charter de 4 horas", price_m="Desde {price} / 4 h",
               contact_call="Llame", contact_or="o escriba por", contact_wa="WhatsApp")
T["pt-BR"].update(nav_fleet="Frota", nav_journal="Revista",
               hero_eyebrow=("Charters privados", " de iate", " · Miami"),
               hero_l1="As noites de Miami", hero_l2="começam em um iate",
               hero_sub=("Charters privados de dia, ao pôr do sol e à noite pela Baía de Biscayne", ", planejados para os seus convidados e a sua noite", "."),
               hero_fleet="Ver a frota", price_v="A partir de {price}", price_l="Charter de 4 horas", price_m="A partir de {price} / 4 h",
               contact_call="Ligue", contact_or="ou chame no", contact_wa="WhatsApp")

# Interface text added in the 2026-12 rebuild lives in seo-tools/i18n/<lang>.json (one file per language).
for _code in ("en", "es", "pt-BR"):
    T[_code].update(json.loads((Path(__file__).parent / "i18n" / f"{_code}.json").read_text(encoding="utf-8")))
DATA = Path(__file__).parent / "data"
RATES = json.loads((DATA / "rates.json").read_text(encoding="utf-8"))
REVIEWS_DATA = json.loads((DATA / "reviews.json").read_text(encoding="utf-8"))
TEAM = json.loads((DATA / "team.json").read_text(encoding="utf-8"))


def reviews_live():
    """True only when the owner has marked the reviews file verified. Until then no review or rating is rendered."""
    return bool(REVIEWS_DATA.get("verified")) and bool(REVIEWS_DATA.get("reviews"))


PHOTO_ALT = {
    "videos/Yacht-poster-00001.jpg": "Flybridge yacht under way on open water, seen from ahead",
    "photos/anvera-62/anveras-1.jpg": "62-foot Anvera under way on the bay with the Miami shoreline on the horizon",
    "photos/yamaha-255xd-25/easyfowey-13.jpg": "A couple sitting on the stern of the Yamaha 255XD over turquoise water",
    "photos/yamaha-255xd-25/easyfowey-3.jpg": "Bow seating of the Yamaha 255XD with an offshore lighthouse on the horizon",
    "photos/legacy/azimut.avif": "55-foot Azimut yacht on the water in Miami",
}
_GALLERY_ALT = None


def photo_alt(src):
    """Existing alt text for a photo (from the yacht galleries), so heroes never invent a description."""
    global _GALLERY_ALT
    if _GALLERY_ALT is None:
        d = json.loads((Path(__file__).parent / "fleet_content.json").read_text(encoding="utf-8"))
        _GALLERY_ALT = {g["src"]: g["alt"] for v in d.values() for g in v["gallery"]}
    return PHOTO_ALT.get(src) or _GALLERY_ALT.get(src, "")


def page_photo(old):
    """Best existing photo for a page: the one its share card already uses. Returns (src, (focus_x, focus_y))."""
    import make_og
    key = ia.OG_RENAMES.get(old, old)
    name = make_og.PAGES.get(key, make_og.PAGES["index"])[0]
    src, fx = make_og.PHOTOS[name]
    return src, (fx, 0.5)


# dropdown / footer labels for the occasion and destination pages
EXP_LABELS = {
    "en": {"birthday-yacht-party-miami": "Birthday", "bachelorette-yacht-party-miami": "Bachelorette", "bachelor-party-yacht-miami": "Bachelor",
           "proposal-yacht-charter-miami": "Proposal", "corporate-yacht-charter-miami": "Corporate", "wedding-yacht-charter-miami": "Wedding",
           "wedding-reception-yacht-miami": "Reception",
           "private-sunset-cruise-miami": "Sunset Cruise", "yacht-party-miami": "Yacht Party", "party-boat-rental-miami": "Party Boat"},
    "es": {"birthday-yacht-party-miami": "Cumpleaños", "bachelorette-yacht-party-miami": "Despedida de soltera", "bachelor-party-yacht-miami": "Despedida de soltero",
           "proposal-yacht-charter-miami": "Pedida de mano", "corporate-yacht-charter-miami": "Empresas", "wedding-yacht-charter-miami": "Bodas",
           "wedding-reception-yacht-miami": "Recepción",
           "private-sunset-cruise-miami": "Paseo al atardecer", "yacht-party-miami": "Fiesta en yate", "party-boat-rental-miami": "Barco de fiesta"},
    "pt-BR": {"birthday-yacht-party-miami": "Aniversário", "bachelorette-yacht-party-miami": "Despedida de solteira", "bachelor-party-yacht-miami": "Despedida de solteiro",
           "proposal-yacht-charter-miami": "Pedido de casamento", "corporate-yacht-charter-miami": "Corporativo", "wedding-yacht-charter-miami": "Casamento",
           "wedding-reception-yacht-miami": "Recepção",
           "private-sunset-cruise-miami": "Pôr do sol", "yacht-party-miami": "Festa em iate", "party-boat-rental-miami": "Barco de festa"},
}
DEST_LABELS = {
    "en": {"sandbar-yacht-charter-miami": "Sandbar", "haulover-sandbar-boat-party-miami": "Haulover", "star-island-boat-tour-miami": "Star Island", "yacht-rental-miami-beach": "Miami Beach",
           "south-beach-yacht-rental": "South Beach", "yacht-rental-brickell": "Brickell"},
    "es": {"sandbar-yacht-charter-miami": "Sandbar", "haulover-sandbar-boat-party-miami": "Haulover", "star-island-boat-tour-miami": "Star Island", "yacht-rental-miami-beach": "Miami Beach",
           "south-beach-yacht-rental": "South Beach", "yacht-rental-brickell": "Brickell"},
    "pt-BR": {"sandbar-yacht-charter-miami": "Sandbar", "haulover-sandbar-boat-party-miami": "Haulover", "star-island-boat-tour-miami": "Star Island", "yacht-rental-miami-beach": "Miami Beach",
           "south-beach-yacht-rental": "South Beach", "yacht-rental-brickell": "Brickell"},
}
# the Spanish page yacht-party-miami has a true translation; everything else in ES/PT menus links to the English page
EXP_TARGET = {"es": {"yacht-party-miami": "fiesta-en-yate-miami"}}
# yacht names in the ES / PT menus
NAMES = {
    "es": {"flybridge": "Flybridge de 50'", "empire": "Empire II de 85' con jacuzzi", "aicon": "Aicon de 75'", "azimut-lchaim": "Azimut L'chaim de 65'", "anvera": "Anvera de 62'",
           "azimut": "Azimut de 55'", "isabella": "Isabella de 50'", "axopar-brabus": "Axopar Brabus de 28'", "yamaha-255xd": "Yamaha 255XD de 25'"},
    "pt-BR": {"flybridge": "Flybridge de 50 pés", "empire": "Empire II de 85 pés com jacuzzi", "aicon": "Aicon de 75 pés", "azimut-lchaim": "Azimut L'chaim de 65 pés", "anvera": "Anvera de 62 pés",
           "azimut": "Azimut de 55 pés", "isabella": "Isabella de 50 pés", "axopar-brabus": "Axopar Brabus de 28 pés", "yamaha-255xd": "Yamaha 255XD de 25 pés"},
}

ICON_CHEVRON = '<svg class="myc-chev" width="12" height="12" viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_PHONE = '<svg width="18" height="18" viewBox="0 0 18 18" fill="currentColor" aria-hidden="true" focusable="false"><path d="M17.51 13.21l-2.51-2.51c-.9-.9-2.42-.54-2.78.63-.27.8-1.17 1.25-1.97 1.07-1.8-.45-4.22-2.78-4.66-4.66-.27-.81.27-1.7 1.07-1.97 1.17-.36 1.53-1.88.63-2.78l-2.51-2.51c-.72-.63-1.8-.63-2.42 0L.81 2.18c-1.7 1.79.18 6.55 4.4 10.76 4.21 4.21 8.97 6.19 10.76 4.4l1.7-1.7c.63-.72.63-1.79 0-2.42z"/></svg>'
ICON_WA = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6.1-.1.3-.4.5-.5.1-.2.2-.3.3-.5.1-.2 0-.4-.1-.6-.1-.2-.7-1.7-1-2.3-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4s-1.1 1-1.1 2.5 1.1 2.9 1.3 3.1c.2.2 2.2 3.3 5.3 4.6 2.5 1 3 .8 3.6.8.6 0 1.8-.7 2-1.5.3-.7.3-1.4.2-1.5-.1-.1-.3-.2-.6-.3zM12 2C6.5 2 2 6.5 2 12c0 1.7.4 3.4 1.3 4.9L2 22l5.3-1.4c1.4.8 3.1 1.2 4.7 1.2 5.5 0 10-4.5 10-10S17.5 2 12 2z"/></svg>'
ICON_IG = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true" focusable="false"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>'
ICON_CHEV_R = '<svg class="myc-b-chev" width="14" height="14" viewBox="0 0 14 14" aria-hidden="true" focusable="false"><path d="M5 2.5l4.5 4.5L5 11.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_HOME = '<svg width="14" height="14" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M2 7.5L8 2.5l6 5V14H9.8v-4H6.2v4H2z" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"/></svg>'
ICON_X = '<svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true" focusable="false"><path d="M3 3l12 12M15 3L3 15" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'
ICON_GOOGLE = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M21.6 12.2c0-.7-.1-1.3-.2-1.9H12v3.7h5.4a4.6 4.6 0 0 1-2 3v2.5h3.2c1.9-1.7 3-4.3 3-7.3z"/><path d="M12 22c2.7 0 5-.9 6.6-2.4l-3.2-2.5c-.9.6-2 1-3.4 1-2.6 0-4.800-1.800-5.600-4.100H3.100v2.600A10 10 0 0 0 12 22z"/><path d="M6.400 14a6 6 0 0 1 0-3.900V7.500H3.100a10 10 0 0 0 0 9z"/><path d="M12 5.900c1.500 0 2.800.5 3.800 1.500l2.900-2.900A10 10 0 0 0 3.100 7.500l3.300 2.600C7.200 7.700 9.400 5.900 12 5.900z"/></svg>'
ICON_STAR = '<svg class="myc-star" width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M12 2.5l2.95 6.3 6.85.78-5.07 4.7 1.37 6.77L12 17.6l-6.1 3.45 1.37-6.77L2.2 9.58l6.85-.78z"/></svg>'

# ---------------------------------------------------------------- Google reviews (verbatim, owner-supplied 2026-11-04)
# Attributed only as "Google review" by owner instruction. Never edit the text; never add a review that is not on the profile.
REVIEWS = [
    "Booked this for a day with some friends and it ended up being the highlight of the weekend. The captain was really cool and knew all the good spots around the bay. The boat was clean and had plenty of space. Would 100% do it again.",
    "Super smooth experience from start to finish. Communication was good, the boat showed up right on time, and everything was exactly how it was described. Really fun day out on the water.",
    "we had a great experience with them. The boats were clean and up to date. Great Service too",
    "Jonathan is the best host ever . I had the greatest time super safe and fun !!!",
]
REVIEWS_RATING = "5.0 on Google"


def stars(label="5 out of 5 stars"):
    return f'<span class="myc-stars" role="img" aria-label="{esc(label)}">{ICON_STAR * 5}</span>'


def reviews_block(lang="en"):
    """Compact 'Google reviews' section: rating, link to the profile, the verbatim reviews."""
    if not reviews_live():
        return ""
    t = T[lang]
    items = "\n".join(
        f'      <li class="myc-review">{stars()}<blockquote><p>&ldquo;{esc(r)}&rdquo;</p></blockquote><p class="myc-review-src">Google review</p></li>'
        for r in REVIEWS)
    return f'''<section class="myc-reviews" aria-labelledby="myc-reviews-h">
  <div class="myc-wrap">
    <div class="myc-reviews-head">
      <div>
        <h2 id="myc-reviews-h">Google reviews</h2>
        <p class="myc-reviews-score">{stars("5.0 out of 5 stars")}<strong>{REVIEWS_RATING}</strong></p>
      </div>
      <a class="myc-link" href="{MAPS_URL}" target="_blank" rel="noopener">{t["reviews"]}</a>
    </div>
    <ul class="myc-reviews-list">
{items}
    </ul>
  </div>
</section>'''


# ---------------------------------------------------------------- lead form (/book, /contact)
LEAD_OK = "Got it, we'll reply shortly."


def lead_form(old, *, prefix, page, template, yacht_options=None, button="Send on WhatsApp"):
    """Trimmed booking request form: [yacht] date, guests, name, phone-or-email.

    Submit (js/myc-site.js): POST the fields to formsubmit.co, open WhatsApp with the composed message,
    show LEAD_OK inline. `data-lead` marks the forms that are e-mailed; the yacht-page widgets are not.
    """
    p = prefix
    yacht = ""
    if yacht_options:
        yacht = (f'\n  <label for="{p}-yacht">Yacht</label>\n  <select id="{p}-yacht" name="yacht">\n'
                 f'    <option value="right yacht for my group">Recommend one for my group</option>\n{yacht_options}\n  </select>')
    return f'''<form class="myc-lead-form" data-wa-form data-lead data-page="{esc(page)}" data-ok="{esc(LEAD_OK)}" data-wa-template="{esc(template)}">{yacht}
  <div class="myc-grid2">
    <div><label for="{p}-date">Date</label><input type="date" id="{p}-date" name="date" required data-min-today></div>
  </div>
  <label for="{p}-name">Name</label><input type="text" id="{p}-name" name="name" autocomplete="name" required>
  <label for="{p}-contact">Phone or email</label><input type="text" id="{p}-contact" name="contact" autocomplete="on" placeholder="So we can reply" required>
  <label class="myc-hp" for="{p}-company">Leave this field empty<input type="text" id="{p}-company" name="company" tabindex="-1" autocomplete="off"></label>
  <button type="submit" class="myc-btn myc-btn-wa">{ICON_WA}{button}</button>
  <p class="myc-form-ok" role="status" aria-live="polite"></p>
</form>'''


def esc(s):
    return H.escape(s, quote=True)


def _exp_href(slug, lang):
    if ia.I18N_PUBLISHED:
        return ia.lang_url(slug, lang)
    return url_of(EXP_TARGET.get(lang, {}).get(slug, slug))


def _yacht_items(lang, mobile=False):
    t = T[lang]
    out = []
    for b in FLEET:
        name = NAMES.get(lang, {}).get(b["old"], b["name"])
        out.append(f'<li><a href="{url_of(b["old"])}"><span class="myc-menu-name">{esc(name)}</span>'
                   f'<span class="myc-menu-meta">{t["from_"]} {price_str(b)}</span></a></li>')
    return "\n".join(out)


def _row(href, src, focus, name, meta=""):
    m = f'<span class="myc-menu-meta">{meta}</span>' if meta else ""
    return (f'<li><a class="myc-menu-row" href="{href}"><img class="myc-menu-thumb" src="{PH.thumb(src, focus)}" width="72" height="48" alt="" role="presentation" loading="lazy" decoding="async">'
            f'<span class="myc-menu-txt"><span class="myc-menu-name">{esc(name)}</span>{m}</span></a></li>')


def _yacht_rows(lang):
    t = T[lang]
    return "\n".join(_row(lurl(b["old"], lang), b["card"][0], (0.5, 0.5), NAMES.get(lang, {}).get(b["old"], b["name"]),
                          f'{t["from_cap"]} {price_str(b)} {t["per4_short"]}') for b in FLEET)


def _exp_rows(lang):
    return "\n".join(_row(_exp_href(s, lang), *page_photo(s), l) for s, l in EXP_LABELS[lang].items())


def _dest_rows(lang):
    return "\n".join(_row(lurl(s, lang), *page_photo(s), l) for s, l in DEST_LABELS[lang].items())


def lurl(old, lang="en"):
    """URL of page `old` in language `lang` (English URL until that language is published)."""
    return ia.lang_url(old, lang)


def _exp_items(lang):
    return "\n".join(f'<li><a href="{_exp_href(s, lang)}">{esc(l)}</a></li>' for s, l in EXP_LABELS[lang].items())


def _dest_items(lang):
    return "\n".join(f'<li><a href="{url_of(s)}">{esc(l)}</a></li>' for s, l in DEST_LABELS[lang].items())


def _lang_switch(old, lang, cls="myc-lang"):
    t = T[lang]
    parts = []
    for code, label in (("en", "EN"), ("es", "ES"), ("pt-BR", "PT")):
        cur = ' aria-current="true"' if code == lang else ""
        parts.append(f'<a href="{ia.switch_url(old, code)}" lang="{code}" hreflang="{code}"{cur}>{label}</a>')
    sep = '<span class="myc-lang-sep" aria-hidden="true">·</span>'
    return f'<nav class="{cls}" aria-label="{t["lang_nav"]}">{sep.join(parts)}</nav>'


def header(old, lang="en"):
    """Header (rebuild 2026-12): logo + wordmark | menu | EN ES PT | WhatsApp | specialist button.

    Fleet, Experiences and Destinations are real links; the arrow beside each is its own button
    (aria-expanded) that opens the dropdown. Hover opens it on desktop, Escape closes it.
    """
    t = T[lang]
    wa = wa_for(old)
    cur = lambda key: ' aria-current="page"' if PAGES[old]["section"] == key or old == key else ""
    menus = [
        ("yachts", "yacht", t["nav_fleet"], _yacht_rows(lang), _yacht_items(lang), t["all_fleet"], "myc-menu-yachts"),
        ("experiences", "services", t["experiences"], _exp_rows(lang), _exp_items(lang), t["all_exp"], ""),
        ("destinations", "destinations", t["destinations"], _dest_rows(lang), _dest_items(lang), t["all_dest"], ""),
    ]
    desk = []
    mob = []
    for key, hub_old, label, rows, items, all_label, extra in menus:
        hub = lurl(hub_old, lang)
        aria = esc(t["menu_of"].format(label=label))
        desk.append(f"""<li class="myc-nav-item myc-has-menu">
          <a class="myc-nav-link" href="{hub}"{cur(key)}>{label}</a><button type="button" class="myc-nav-toggle" aria-expanded="false" aria-controls="myc-menu-{key}" aria-label="{aria}">{ICON_CHEVRON}</button>
          <div class="myc-menu {extra}" id="myc-menu-{key}">
            <ul class="myc-menu-list">
{rows}
            </ul>
            <a class="myc-b myc-b-line-dark myc-menu-all" href="{hub}">{all_label}{ICON_CHEV_R}</a>
          </div>
        </li>""")
        mob.append(f"""<li class="myc-m-item myc-m-has-sub">
          <div class="myc-m-row"><a class="myc-m-link" href="{hub}">{label}</a><button type="button" class="myc-m-toggle" aria-expanded="false" aria-controls="myc-m-{key}" aria-label="{aria}">{ICON_CHEVRON}</button></div>
          <ul class="myc-m-sub" id="myc-m-{key}" hidden>
{items}
          </ul>
        </li>""")
    # Desktop nav: five items. About and Contact live in the footer and the mobile menu only.
    plain = [("miami-yacht-rental-prices", t["prices"], True), ("guides", t["nav_journal"], True),
             ("about", t["about"], False), ("contact", t["contact"], False)]
    for slug, label, in_desk in plain:
        if in_desk:
            desk.append(f'<li class="myc-nav-item"><a class="myc-nav-link" href="{lurl(slug, lang)}"{cur(slug)}>{label}</a></li>')
        mob.append(f'<li class="myc-m-item"><a class="myc-m-link" href="{lurl(slug, lang)}">{label}</a></li>')
    desk_html = "\n        ".join(desk)
    mob_html = "\n        ".join(mob)
    home_cur = ' aria-current="page"' if old == "index" else ""
    cta = (f'<a class="myc-cta" href="{lurl("contact", lang)}" data-open-lead data-track-name="specialist_header">'
           f'<span class="myc-cta-full">{t["specialist"]}</span><span class="myc-cta-short">{t["specialist_short"]}</span>{ICON_CHEV_R}</a>')
    return f"""<a class="myc-skip" href="#main">{t["skip"]}</a>
    <header class="myc-header" id="myc-header">
      <div class="myc-header-inner">
        <a class="myc-logo" href="{ia.home_url(old, lang)}"{home_cur} aria-label="Miami Yacht Collective"><img src="{LOGO}" width="420" height="420" alt="" role="presentation" loading="eager" decoding="async"><span class="myc-logo-name">{t["logo_name"]}</span></a>
        <nav class="myc-nav" aria-label="{t["main_nav"]}">
          <ul class="myc-nav-list">
        {desk_html}
          </ul>
        </nav>
        <div class="myc-header-actions">
          {_lang_switch(old, lang)}
          <a class="myc-header-wa" href="{wa}" target="_blank" rel="noopener" aria-label="{t["wa_aria"]}">{ICON_WA}</a>
          {cta}
          <button type="button" class="myc-burger" aria-expanded="false" aria-controls="myc-mobile" aria-label="{t["menu_open"]}" data-label-open="{t["menu_open"]}" data-label-close="{t["menu_close"]}"><span></span><span></span><span></span></button>
        </div>
      </div>
      <div class="myc-mobile" id="myc-mobile" hidden>
        <nav aria-label="{t["mobile_nav"]}">
          <ul class="myc-m-list">
        {mob_html}
          </ul>
        </nav>
        <div class="myc-m-foot">
          <a class="myc-b myc-b-gold" href="{lurl("contact", lang)}" data-open-lead data-track-name="specialist_mobile_menu">{t["specialist"]}{ICON_CHEV_R}</a>
          <a class="myc-btn myc-btn-wa" href="{wa}" target="_blank" rel="noopener">{ICON_WA}{t["whatsapp"]}</a>
          <a class="myc-btn myc-btn-ghost" href="{TEL}">{ICON_PHONE}{t["call_full"]}</a>
          {_lang_switch(old, lang, "myc-lang myc-lang-mobile")}
          <ul class="myc-m-social" aria-label="{t["social"]}">
            <li><a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram">{ICON_IG}</a></li>
            <li><a href="{wa}" target="_blank" rel="noopener" aria-label="WhatsApp">{ICON_WA}</a></li>
          </ul>
        </div>
      </div>
    </header>"""


BRAND_PHOTO = ("photos/azimut-lchaim-65/4.jpg", (0.5, 0.55))
BRAND_LINE = {"en": "Private yacht charters, Miami", "es": "Charters privados en yate, Miami", "pt-BR": "Charters privativos de iate, Miami"}


def brand_band(old, lang="en"):
    """Footer brand band (rebuild phase 8): photo, the name very large at 35% cream, a spaced line, round icon links."""
    t = T[lang]
    src, focus = BRAND_PHOTO
    pic = PH.picture(src, "band", "", sizes="100vw", focus=focus, img_attrs=' role="presentation"')
    return f"""<div class="myc-brand" data-track-location="footer_brand">
        <div class="myc-brand-media" aria-hidden="true">{pic}</div>
        <div class="myc-brand-inner">
          <p class="myc-brand-name" aria-hidden="true">Miami Yacht Collective</p>
          <p class="myc-brand-line">{BRAND_LINE[lang]}</p>
          <ul class="myc-brand-links">
            <li><a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram">{ICON_IG}</a></li>
            <li><a href="{wa_for(old)}" target="_blank" rel="noopener" aria-label="WhatsApp">{ICON_WA}</a></li>
            <li><a href="{MAPS_URL}" target="_blank" rel="noopener" aria-label="{t["reviews"]}">{ICON_GOOGLE}</a></li>
          </ul>
        </div>
      </div>"""


def specialist_band(old, lang="en", h=None, p=None, heading="h2", context=""):
    """Specialist band (rebuild 3.3): ink-deep, centered, one gold button, WhatsApp and Call text links, the 24/7 line."""
    t = T[lang]
    ctx = f' data-lead-context="{esc(context)}"' if context else ""
    return f"""<div class="myc-band" data-track-location="specialist_band">
        <div class="myc-wrap myc-band-inner" data-reveal>
          <{heading} class="myc-h2">{h or t["band_h"]}</{heading}>
          <p class="myc-band-p">{p or t["band_p"]}</p>
          <a class="myc-b myc-b-gold" href="{lurl("contact", lang)}" data-open-lead{ctx} data-track-name="specialist_band">{t["specialist"]}{ICON_CHEV_R}</a>
          <p class="myc-band-links"><a class="myc-tlink" href="{wa_for(old)}" target="_blank" rel="noopener">{t["wa_us"]}</a><a class="myc-tlink" href="{TEL}">{t["call_num"]}</a></p>
          <p class="myc-band-note">{t["line247"]}</p>
        </div>
      </div>"""


def lead_popup(old, lang="en"):
    """Lead pop-up (rebuild 3.2). Opened by any [data-open-lead]; js/myc-site.js sets heading, photo and context.

    The form posts to the site's existing lead handler (formsubmit.co, same inbox as /book and /contact)
    with the existing honeypot, then offers WhatsApp.
    """
    t = T[lang]
    src, focus = page_photo(old if old in ia.FLEET_BY_OLD else "yacht")
    d = PH.derive(src, "portrait", focus)
    photo = d["webp"][-1][0]
    req = f' <span class="myc-req">{t["required"]}</span>'
    return f"""<div class="myc-pop" id="myc-pop" hidden data-lang="{lang}" data-wa-template="{esc(t["lead_wa"])}" data-ok="{esc(t["lead_ok_h"])}"
     data-err-required="{esc(t["err_required"])}" data-err-email="{esc(t["err_email"])}" data-err-phone="{esc(t["err_phone"])}">
  <div class="myc-pop-overlay" data-lead-close></div>
  <div class="myc-pop-panel" role="dialog" aria-modal="true" aria-labelledby="myc-pop-h" tabindex="-1">
    <button type="button" class="myc-pop-x" data-lead-close aria-label="{t["close"]}">{ICON_X}</button>
    <div class="myc-pop-photo"><img src="/{photo}" data-default="/{photo}" width="800" height="1000" alt="" role="presentation" loading="lazy" decoding="async"></div>
    <div class="myc-pop-body">
      <p class="myc-eyebrow">{t["lead_eyebrow"]}</p>
      <h2 class="myc-pop-h" id="myc-pop-h" data-default="{esc(t["lead_h"])}">{t["lead_h"]}</h2>
      <form class="myc-form" data-lead-form novalidate>
        <div class="myc-field"><input type="text" id="ld-name" name="name" autocomplete="name" required><label for="ld-name">{t["f_name"]}{req}</label></div>
        <div class="myc-field"><input type="tel" id="ld-phone" name="phone" autocomplete="tel" inputmode="tel" required><label for="ld-phone">{t["f_phone"]}{req}</label></div>
        <div class="myc-field"><input type="email" id="ld-email" name="email" autocomplete="email" inputmode="email" required><label for="ld-email">{t["f_email"]}{req}</label></div>
        <div class="myc-field"><input type="date" id="ld-date" name="date" data-min-today><label for="ld-date">{t["f_date"]}</label></div>
        <div class="myc-field myc-field-wide"><textarea id="ld-message" name="message" rows="3"></textarea><label for="ld-message">{t["f_message"]}</label></div>
        <input type="hidden" name="context" value="">
        <input type="hidden" name="page_url" value="">
        <input type="hidden" name="language" value="{lang}">
        <label class="myc-hp" for="ld-company">Leave this field empty<input type="text" id="ld-company" name="company" tabindex="-1" autocomplete="off"></label>
        <p class="myc-form-err" role="alert" hidden>{t["err_send"]}</p>
        <div class="myc-pop-submit"><button type="submit" class="myc-b myc-b-gold myc-b-block" data-sending="{esc(t["sending"])}">{t["lead_submit"]}{ICON_CHEV_R}</button></div>
      </form>
      <div class="myc-pop-after">
        <p class="myc-pop-note">{t["line247"]}</p>
        <p class="myc-pop-alt">{t["prefer_chat"]} <a class="myc-tlink" href="{wa_for(old)}" target="_blank" rel="noopener">{t["wa_us"]}</a> <a class="myc-tlink" href="{TEL}">{t["call_num"]}</a></p>
      </div>
      <div class="myc-pop-done" hidden tabindex="-1" role="status">
        <p class="myc-pop-h" data-lead-thanks></p>
        <p>{t["lead_ok_p"]}</p>
        <a class="myc-btn myc-btn-wa" data-lead-wa href="{wa_for(old)}" target="_blank" rel="noopener">{ICON_WA}{t["wa_us"]}</a>
      </div>
    </div>
  </div>
</div>"""


def floating_wa(old, lang="en"):
    """Floating WhatsApp button, 992px and wider only (rebuild 3.4). Phones keep the fixed Call / WhatsApp bar."""
    t = T[lang]
    return f"""<div class="myc-fab-wrap" data-track-location="floating">
  <div class="myc-fab-bubble" hidden><p>{t["fab_bubble"]}</p><button type="button" aria-label="{t["fab_close"]}">{ICON_X}</button></div>
  <a class="myc-fab" href="{wa_for(old)}" target="_blank" rel="noopener" aria-label="{t["fab_aria"]}">{ICON_WA}<span class="myc-fab-dot" aria-hidden="true"></span></a>
</div>"""


EXTRAS_START, EXTRAS_END = "<!-- myc-extras START -->", "<!-- myc-extras END -->"


def extras(old, lang="en"):
    """Shared blocks every page carries after the booking modal: lead pop-up + floating WhatsApp button."""
    return f"{EXTRAS_START}\n{lead_popup(old, lang)}\n{floating_wa(old, lang)}\n{EXTRAS_END}"


def footer(old, lang="en"):
    t = T[lang]
    # New Year's Eve has no published dollar rate. The sitewide line quotes the regular-date rate.
    if old == "new-years-eve-yacht-miami" and lang == "en":
        t = dict(t)
        t["footer_p"] = "Call or WhatsApp with your date and group size. Captain and crew included."
    wa = wa_for(old)
    fleet = "\n".join(f'<li><a href="{lurl(b["old"], lang)}">{esc(NAMES.get(lang, {}).get(b["old"], b["name"]))}</a></li>' for b in FLEET)
    exp = "\n".join(f'<li><a href="{_exp_href(s, lang)}">{esc(l)}</a></li>' for s, l in EXP_LABELS[lang].items())
    dest = "\n".join(f'<li><a href="{lurl(s, lang)}">{esc(l)}</a></li>' for s, l in DEST_LABELS[lang].items())
    langs = []
    for code, label in (("en", "English"), ("es", "Español"), ("pt-BR", "Português")):
        langs.append(f'<li><a href="{ia.switch_url(old, code)}" lang="{code}" hreflang="{code}"{" aria-current=\"true\"" if code == lang else ""}>{label}</a></li>')
    return f'''<footer class="myc-footer" id="myc-footer">
      {specialist_band(old, lang)}
      {brand_band(old, lang)}
      <div class="myc-wrap myc-footer-grid">
        <div class="myc-footer-brand">
          <a href="{ia.home_url(old, lang)}" class="myc-footer-logo" aria-label="Miami Yacht Collective"><img src="{LOGO}" width="420" height="420" alt="Miami Yacht Collective" loading="lazy" decoding="async"></a>
          <p class="myc-footer-tagline">{t["tagline"]}</p>
          <address class="myc-footer-address">
            <span>{ADDRESS_LINE}<br>{ADDRESS_CITY}</span>
            <a href="{TEL}">{PHONE_DISPLAY}</a>
            <a href="{wa}" target="_blank" rel="noopener">WhatsApp</a>
            <a href="mailto:{EMAIL}">{EMAIL}</a>
            <a href="{MAPS_URL}" target="_blank" rel="noopener" class="myc-footer-reviews">{ICON_STAR}{t["reviews"]}</a>
          </address>
        </div>
        <nav class="myc-footer-col" aria-labelledby="myc-f-fleet">
          <h2 id="myc-f-fleet">{t["fleet"]}</h2>
          <ul>
{fleet}
            <li><a href="{lurl("yacht", lang)}" class="myc-footer-more">{t["all_yachts"]}</a></li>
          </ul>
        </nav>
        <nav class="myc-footer-col" aria-labelledby="myc-f-exp">
          <h2 id="myc-f-exp">{t["exp_dest"]}</h2>
          <ul>
{exp}
{dest}
            <li><a href="{lurl("boat-rental-miami", lang)}">{t["boats"]}</a></li>
            <li><a href="{lurl("events", lang)}">{t["events"]}</a></li>
            <li><a href="{lurl("miami-yacht-rental-prices", lang)}">{t["prices"]}</a></li>
            <li><a href="{lurl("guides", lang)}">{t["nav_journal"]}</a></li>
          </ul>
        </nav>
        <nav class="myc-footer-col" aria-labelledby="myc-f-co">
          <h2 id="myc-f-co">{t["company"]}</h2>
          <ul>
            <li><a href="{lurl("about", lang)}">{t["about"]}</a></li>
            <li><a href="{lurl("gallery", lang)}">{t["gallery"]}</a></li>
            <li><a href="{lurl("faq", lang)}">{t["faq"]}</a></li>
            <li><a href="{lurl("add-ons", lang)}">{t["addons"]}</a></li>
            <li><a href="{lurl("contact", lang)}">{t["contact"]}</a></li>
            <li><a href="{lurl("booking", lang)}">{t["book_short"]}</a></li>
          </ul>
        </nav>
      </div>
      <div class="myc-wrap myc-footer-bottom">
        <p class="myc-footer-copy">&copy; {YEAR} Miami Yacht Collective</p>
        <ul class="myc-footer-langs">
{chr(10).join(langs)}
        </ul>
        <ul class="myc-footer-social">
          <li><a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram">{ICON_IG}</a></li>
          <li><a href="{wa}" target="_blank" rel="noopener" aria-label="WhatsApp">{ICON_WA}</a></li>
          <!-- TODO(owner): add Facebook / TikTok / YouTube / Google Business Profile links here once confirmed -->
        </ul>
      </div>
      <p class="myc-footer-watermark" aria-hidden="true">Collective</p>
    </footer>'''


def sticky(old, lang="en", yacht=None):
    t = T[lang]
    wa = wa_for(old)
    if yacht:
        # Yacht pages (2026-12-14): one-line price, muted "4 hours" under it, 50x50 call icon, gold-outlined button.
        return f'''<div class="myc-sticky-cta myc-sticky-yacht" aria-label="{t["book_this"]}">
  <div class="myc-sticky-info"><span class="myc-sticky-price">{t["from_"][:1].upper() + t["from_"][1:]} {price_str(yacht)}</span><span class="myc-sticky-sub">{t["hours4"]}</span></div>
  <a href="{TEL}" class="myc-sticky-call" aria-label="{t["call_full"]}">{ICON_PHONE}</a>
  <a href="#booking" data-book-scroll data-track-name="book_this_yacht_sticky" class="myc-sticky-wa">{t["book_this"]}</a>
</div>'''
    return f'''<div class="myc-sticky-cta" aria-label="{t["call"]} / {t["whatsapp"]}">
  <a href="{TEL}" class="myc-sticky-call">{ICON_PHONE}<span>{t["call"]}</span></a>
  <a href="{wa}" target="_blank" rel="noopener" class="myc-sticky-wa">{ICON_WA}<span>{t["whatsapp"]}</span></a>
</div>'''


ICON_ARROW = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M4 12h16M14 6l6 6-6 6"/></svg>'
HERO_VIDEO_ID = "78602d2a-b0f0-6387-7efe-0c64a5e78ae3-video"
HERO_POSTER = "/videos/Yacht-poster-00001.webp"


def home_hero(old="index", lang="en"):
    """Homepage hero (2026-12-14): video over a navy scrim, eyebrow + headline in the H1, CTAs, trust strip.

    The eyebrow sits inside the H1 so the heading keeps the "yacht charters Miami" wording.
    "Check availability" uses the same WhatsApp link as the header "Book a yacht" button.
    Phones (under 768px) and reduced-motion users get the poster only.
    Re-rendered between the myc-home-hero markers in index.html by ia_migrate.patch_index.
    """
    t = T[lang]
    wa = wa_for(old)
    price = price_str(min(FLEET, key=lambda b: b["price"]))
    e1, e2, e3 = t["hero_eyebrow"]
    s1, s2, s3 = t["hero_sub"]
    js = ("""
            // Phones and reduced-motion users get the poster only; wider screens load the hero video.
            (function () {
              var v = document.getElementById('%s');
              if (!v || !window.matchMedia('(min-width: 768px)').matches) return;
              if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
              if (navigator.connection && navigator.connection.saveData) return;
              ['/videos/Yacht-transcode.mp4', '/videos/Yacht-transcode.webm'].forEach(function (u) {
                var src = document.createElement('source'); src.src = u; v.appendChild(src);
              });
              v.muted = true; v.autoplay = true; v.load();
              var p = v.play(); if (p && p.catch) p.catch(function () {});
            })();
          """ % HERO_VIDEO_ID)
    return f'''<section class="myc-hh" data-track-location="hero">
          <div class="myc-hh-media" aria-hidden="true"><video id="{HERO_VIDEO_ID}" class="myc-hh-video" muted playsinline loop preload="none" poster="{HERO_POSTER}" tabindex="-1"></video></div>
          <script>{js}</script>
          <div class="myc-hh-scrim" aria-hidden="true"></div>
          <div class="myc-hh-inner">
            <div class="myc-hh-content">
              <h1 class="myc-hh-h1"><span class="myc-hh-eyebrow"><span>{e1}<span class="myc-hh-opt">{e2}</span>{e3}</span></span> <span class="myc-hh-title">{t["hero_l1"]} <em>{t["hero_l2"]}</em></span></h1>
              <p class="myc-hh-sub">{s1}<span class="myc-hh-opt">{s2}</span>{s3}</p>
              <div class="myc-hh-actions">
                <a class="myc-hh-btn myc-hh-btn-gold" href="{wa}" target="_blank" rel="noopener">{t["book_now"]}</a>
                <a class="myc-hh-btn myc-hh-btn-line" href="{url_of("yacht")}">{t["hero_fleet"]}{ICON_ARROW}</a>
              </div>
              <p class="myc-hh-trust-m"><span>{t["price_m"].format(price=price)}</span></p>
            </div>
          </div>
          <div class="myc-hh-trust">
            <ul class="myc-hh-stats">
              <li><span class="myc-hh-v">{t["price_v"].format(price=price)}</span><span class="myc-hh-l">{t["price_l"]}</span></li>
            </ul>
            <p class="myc-hh-contact">{ICON_PHONE}<a href="{TEL}">{t["contact_call"]}</a> {t["contact_or"]} <a href="{wa}" target="_blank" rel="noopener">{t["contact_wa"]}</a> <a href="{TEL}" class="myc-hh-num">{PHONE_DISPLAY}</a></p>
          </div>
        </section>'''


MODAL_TEXT = {
    "en": ("How Would You Like to Book?", "We'll confirm your booking right away!", f"Call us at {PHONE_DISPLAY}", "WhatsApp Direct", "Close booking dialog"),
    "es": ("¿Cómo prefiere reservar?", "¡Confirmamos su reserva de inmediato!", f"Llamar al {PHONE_DISPLAY}", "WhatsApp directo", "Cerrar"),
    "pt-BR": ("Como prefere reservar?", "Confirmamos a sua reserva na hora!", f"Ligar para {PHONE_DISPLAY}", "WhatsApp direto", "Fechar"),
}


def modal(old, lang="en"):
    h, sub, call, wa_label, close = MODAL_TEXT[lang]
    return f'''<div class="modal-backdrop" id="modalBackdrop" role="dialog" aria-modal="true" aria-labelledby="modalHeading">
  <div class="modal-booking">
    <button class="modal-close" id="modalClose" aria-label="{close}">&times;</button>
    <div class="modal-heading" id="modalHeading">{h}</div>
    <p class="modal-subtext">{sub}</p>
    <div class="modal-buttons">
      <a href="{TEL}" class="modal-btn modal-btn-call">{call}</a>
      <a href="{wa_for(old)}" target="_blank" rel="noopener" class="modal-btn modal-btn-wa">{wa_label}</a>
    </div>
  </div>
</div>

<script>
(function() {{
  var backdrop = document.getElementById('modalBackdrop');
  var modalClose = document.getElementById('modalClose');
  if (!backdrop || !modalClose) return;
  var lastTrigger = null;

  function openModal(e) {{
    e.preventDefault();
    lastTrigger = e.currentTarget;
    backdrop.classList.add('active');
    document.body.style.overflow = 'hidden';
    if (window.mycLenis) window.mycLenis.stop();
    requestAnimationFrame(function() {{ setTimeout(function() {{ modalClose.focus(); }}, 60); }});
  }}

  function closeModal() {{
    if (!backdrop.classList.contains('active')) return;
    backdrop.classList.remove('active');
    document.body.style.overflow = '';
    if (window.mycLenis) window.mycLenis.start();
    if (lastTrigger && typeof lastTrigger.focus === 'function') lastTrigger.focus();
    lastTrigger = null;
  }}

  document.querySelectorAll('[data-modal]').forEach(function(btn) {{
    btn.addEventListener('click', openModal);
  }});

  modalClose.addEventListener('click', closeModal);

  backdrop.addEventListener('click', function(e) {{
    if (e.target === backdrop) closeModal();
  }});

  document.addEventListener('keydown', function(e) {{
    if (e.key === 'Escape') {{ closeModal(); return; }}
    if (e.key === 'Tab' && backdrop.classList.contains('active')) {{
      var focusables = backdrop.querySelectorAll('a[href], button');
      if (!focusables.length) return;
      var first = focusables[0], last = focusables[focusables.length - 1];
      if (e.shiftKey && document.activeElement === first) {{ e.preventDefault(); last.focus(); }}
      else if (!e.shiftKey && document.activeElement === last) {{ e.preventDefault(); first.focus(); }}
    }}
  }});
}})();
</script>'''


MODAL_CSS = '''<style>
  .modal-backdrop { position: fixed; inset: 0; z-index: 9999; background: rgba(0, 0, 0, 0.6); display: flex; align-items: center; justify-content: center; opacity: 0; visibility: hidden; transition: opacity 0.2s ease, visibility 0.2s ease; }
  .modal-backdrop.active { opacity: 1; visibility: visible; }
  .modal-booking { background: #fff; border-radius: 20px; max-width: 480px; width: 90%; padding: 48px 40px; position: relative; transform: scale(0.95); transition: transform 0.2s ease; }
  .modal-backdrop.active .modal-booking { transform: scale(1); }
  .modal-close { position: absolute; top: 18px; right: 20px; background: none; border: none; font-size: 24px; color: #555; cursor: pointer; line-height: 1; padding: 4px; transition: color 0.2s ease; }
  .modal-close:hover { color: #000; }
  .modal-heading { font-weight: 800; font-size: 30px; color: #111; text-align: center; margin-bottom: 8px; }
  .modal-subtext { font-size: 16px; color: #666; text-align: center; margin-bottom: 36px; }
  .modal-buttons { display: flex; flex-direction: column; gap: 14px; }
  .modal-btn { display: block; width: 100%; padding: 20px; border: none; border-radius: 999px; font-weight: 700; font-size: 16px; letter-spacing: 0.3px; text-align: center; text-decoration: none; cursor: pointer; transition: transform 0.2s ease, box-shadow 0.2s ease; }
  .modal-btn:hover { transform: translateY(-1px); }
  .modal-btn-call { background: #0d1b4b; color: #fff; }
  .modal-btn-wa { background: #25D366; color: #fff; }
</style>'''

# The rebuilt templates (yacht pages, /yachts) use no Webflow class, so they skip the two Webflow stylesheets (170 KB).
WEBFLOW_CSS = '''  <link href="/css/webflow.css" rel="stylesheet" type="text/css">
  <link href="/css/miami-yacht-collective.webflow.css" rel="stylesheet" type="text/css">
'''
FONTS = "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500;1,600&family=Inter:wght@400;500;600&family=Inter+Tight:wght@300;400;500;600;700&display=swap"


def jsonld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, indent=1, ensure_ascii=False) + '\n</script>'


# Film register. Published JSON-LD on this page is left alone, including the Maps short link.
SAME_AS_SKIP = frozenset({"yacht-photoshoot-miami"})


def org_jsonld(include_business=True, website=False, old=None):
    """Site-wide Organization (+ LocalBusiness unless the page already defines it, + WebSite on the home page)."""
    maps = MAPS_URL if old in SAME_AS_SKIP else MAPS_CID
    graph = [
            {"@type": "Organization", "@id": SITE + "/#organization", "name": "Miami Yacht Collective", "url": SITE + "/",
             "logo": SITE + "/images/main-boat-logo-transparent.png", "telephone": PHONE_SCHEMA, "email": EMAIL,
             "sameAs": [INSTAGRAM, maps],
             "contactPoint": {"@type": "ContactPoint", "telephone": PHONE_SCHEMA, "contactType": "reservations",
                              "availableLanguage": ["English", "Spanish"], "areaServed": "US"}},
            {"@type": "LocalBusiness", "@id": SITE + "/#business", "name": "Miami Yacht Collective", "url": SITE + "/",
             "image": SITE + "/images/main-boat-logo-transparent.png", "telephone": PHONE_SCHEMA, "email": EMAIL,
             "priceRange": "$1,000 - $5,000", "parentOrganization": {"@id": SITE + "/#organization"},
             "address": {"@type": "PostalAddress", "streetAddress": ADDRESS_LINE, "addressLocality": "Miami", "addressRegion": "FL",
                         "postalCode": "33136", "addressCountry": "US"},
             "geo": {"@type": "GeoCoordinates", "latitude": 25.7802006, "longitude": -80.2090659},
             "sameAs": [INSTAGRAM, maps],
             "openingHoursSpecification": {"@type": "OpeningHoursSpecification",
                                           "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                                           "opens": "00:00", "closes": "23:59"}},
        ]
    if not include_business:
        graph = graph[:1]
    if website:
        graph.append({"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Miami Yacht Collective",
                      "inLanguage": ["en", "es", "pt-BR"], "publisher": {"@id": SITE + "/#organization"}})
    return jsonld({"@context": "https://schema.org", "@graph": graph})


def breadcrumb_jsonld(trail):
    return jsonld({"@context": "https://schema.org", "@type": "BreadcrumbList",
                   "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": H.unescape(n), "item": SITE + u} for i, (n, u) in enumerate(trail)]})


def breadcrumb_html(trail, lang="en", home_icon=False):
    t = T[lang]
    items = []
    for i, (name, url) in enumerate(trail):
        last = i == len(trail) - 1
        if last:
            items.append(f'<li aria-current="page">{name}</li>')
        elif i == 0 and home_icon:
            items.append(f'<li><a href="{url}" aria-label="{esc(name)}">{ICON_HOME}</a></li>')
        else:
            items.append(f'<li><a href="{url}">{name}</a></li>')
    return f'<nav class="myc-crumbs" aria-label="{t["breadcrumb"]}"><ol>{"".join(items)}</ol></nav>'


CTA = json.loads((DATA / "cta.json").read_text(encoding="utf-8"))


def page_cta(old, lang="en"):
    """(label, pop-up heading, context) for a page's own button. Falls back to the specialist wording."""
    t = T[lang]
    c = CTA["pages"].get(old, {}).get(lang)
    if c:
        return c[0], c[1], PAGES[old]["label"]
    return t["specialist"], t["lead_h"], PAGES[old]["label"] if old in PAGES else ""


def lead_button(old, lang="en", cls="myc-b myc-b-line-dark", name="hero", label=None, heading=None, context=None):
    """A button that opens the lead pop-up with this page's heading and context (href = /contact without JS)."""
    l, h, c = page_cta(old, lang)
    label, heading, context = label or l, heading or h, context if context is not None else c
    return (f'<a class="{cls}" href="{lurl("contact", lang)}" data-open-lead data-lead-heading="{esc(heading)}" '
            f'data-lead-context="{esc(context)}" data-track-name="{esc(name)}">{label}{ICON_CHEV_R}</a>')


def trail_for(old, lang="en"):
    """Breadcrumb trail with the labels and URLs of `lang`."""
    t = T[lang]
    trail = section_crumb(old)
    hub_labels = {"/yachts": t["yachts"], "/experiences": t["experiences"], "/destinations": t["destinations"], "/guides": t["nav_journal"]}
    out = []
    for i, (name, url) in enumerate(trail):
        if i == 0:
            out.append((t["home"], ia.home_url(old, lang) if lang != "en" else "/"))
        elif url in hub_labels and i < len(trail) - 1:
            key = {v["url"]: k for k, v in PAGES.items()}[url]
            out.append((hub_labels[url], lurl(key, lang)))
        else:
            out.append((name, lurl(old, lang) if i == len(trail) - 1 else url))
    return out


def photo_hero(old, lang="en", *, size="page", h1, lede="", eyebrow="", facts=(), actions="", photo=None, alt="", trail=None, extra=""):
    """Photo hero, one component in three sizes (rebuild 1.5): yacht, listing, page.

    Full-width <picture> (cover, eager, fetchpriority high) on an ink-deep fallback, breadcrumb top left,
    title block bottom left. `h1` is inner HTML and is passed through untouched.
    """
    src, focus = photo or page_photo(old)
    pic = PH.picture(src, "hero", alt, sizes="100vw", eager=True, focus=focus)
    trail = trail or trail_for(old, lang)
    f = ""
    if facts:
        f = '<ul class="myc-ph-facts">' + "".join(f'<li><span class="k">{k}</span><span class="v">{v}</span></li>' for k, v in facts) + "</ul>"
    eb = f'<p class="myc-eyebrow">{eyebrow}</p>' if eyebrow else ""
    ld = f'<p class="myc-ph-lede myc-lede">{lede}</p>' if lede else ""
    ac = f'<div class="myc-ph-actions">{actions}</div>' if actions else ""
    return f"""<section class="myc-ph myc-ph-{size}" data-track-location="hero">
        <div class="myc-ph-media">{pic}</div>
        <div class="myc-wrap myc-ph-top">{breadcrumb_html(trail, lang, home_icon=True)}</div>
        <div class="myc-wrap myc-ph-bottom">
          {eb}<h1 class="myc-h1">{h1}</h1>
          {ld}
          {f}
          {ac}{extra}
        </div>
      </section>"""


def card(b, lang="en", heading="h3", show_blurb=True):
    t = T[lang]
    src, w, h = b["card"]
    feature = (b.get("feature") or "").strip()
    meta = f'{b["length"]} ft &middot; {b["type"]}'
    if feature and feature.lower() != (b.get("type") or "").strip().lower():
        meta += f' &middot; {feature}'
    name = NAMES.get(lang, {}).get(b["old"], b["name"])
    blurb = f'<p class="myc-card-blurb">{esc(b["blurb"])}</p>' if show_blurb and lang == "en" else ""
    return f'''<article class="myc-card" data-yacht="{esc(b["name"])}" data-length="{b["length"]}" data-price="{b["price"]}" data-feature="{esc((b.get("feature") or "").lower())}">
  <a class="myc-card-media" href="{url_of(b["old"])}" tabindex="-1" aria-hidden="true"><img src="/{src}" width="{w}" height="{h}" alt="{esc(name)}" loading="lazy" decoding="async"></a>
  <div class="myc-card-body">
    <{heading} class="myc-card-title"><a href="{url_of(b["old"])}">{esc(name)}</a></{heading}>
    <p class="myc-card-meta">{meta}</p>
    <p class="myc-card-price"><span>{t["from_"]}</span> {price_str(b)} <span>{t["per"]}</span></p>
    {blurb}
    <div class="myc-card-actions"><a class="myc-link" href="{url_of(b["old"])}">{t["view"]}</a><a class="myc-btn myc-btn-sm" href="{wa_url("Hi! I'm interested in the " + b["name"] + ". My date:")}" target="_blank" rel="noopener">{t["book_now"]}</a></div>
  </div>
</article>'''


def cards(boat_olds, lang="en", heading="h3", show_blurb=True):
    from ia import FLEET_BY_OLD
    # rebuild 2026-12: every card block on the site is the yachts-page card (no box, no buttons, no guest count)
    return '<div class="myc-cards myc-ygrid">\n' + "\n".join(ycard(FLEET_BY_OLD[o], lang, heading) for o in boat_olds) + "\n</div>"


def cta_band(h, p, old, lang="en", call_label=None, wa_label=None):
    t = T[lang]
    return f'''<div class="myc-cta-band">
  <h2>{h}</h2>
  <p>{p}</p>
  <div class="myc-cta-buttons">
    <a href="{TEL}" class="myc-btn-primary">{call_label or t["call_full"]}</a>
    <a href="{wa_for(old)}" target="_blank" rel="noopener" class="myc-btn-wa">{wa_label or ("WhatsApp Us" if lang == "en" else t["whatsapp"])}</a>
  </div>
</div>'''


def shell(old, *, title, desc, body, lang="en", og_image=None, head_extra="", noindex=False, body_class="", yacht=None,
          hreflang=None, webflow=False, og_alt=None, lean=False):
    """Full document for a generated page. `body` is the content inside <main>."""
    from ia import og_card, abs_url
    url = abs_url(old)
    og = og_image or og_card(old)
    t = T[lang]
    locale = {"en": "en_US", "es": "es_US", "pt-BR": "pt_BR"}[lang]
    robots = '\n  <meta name="robots" content="noindex, follow">' if noindex else ""
    hl = ""
    if hreflang:
        hl = "".join(f'\n  <link rel="alternate" hreflang="{code}" href="{abs_url(slug)}">' for code, slug in hreflang)
    alt = og_alt or f"{H.unescape(title).split('|')[0].strip()} | Miami Yacht Collective"
    body_attrs = f' data-yacht="{esc(yacht["name"])}"' if yacht else ""  # read by js/tracking.js (yacht_name param)
    wf = ""
    if webflow:
        wf = '\n  <script defer src="/js/jquery-3.5.1.min.js" type="text/javascript" integrity="sha256-9/aliU8dGd2tb6OSsuzixeV4y/faTqgFtohetphbbj0=" crossorigin="anonymous"></script>\n  <script defer src="/js/webflow.js" type="text/javascript"></script>'
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-TRVB7SJPJY"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'G-TRVB7SJPJY');
  </script>
  <title>{title}</title>
  <meta name="description" content="{esc(desc)}">{robots}
  <link rel="canonical" href="{url}">{hl}
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{og}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{esc(alt)}">
  <meta name="twitter:image:alt" content="{esc(alt)}">
  <meta property="og:site_name" content="Miami Yacht Collective">
  <meta property="og:locale" content="{locale}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:image" content="{og}">
  <meta content="width=device-width, initial-scale=1" name="viewport">
  <link href="/css/normalize.css" rel="stylesheet" type="text/css">
{"" if lean else WEBFLOW_CSS}  <link href="/css/myc-theme.css" rel="stylesheet" type="text/css">
  <link href="/css/myc-pages.css" rel="stylesheet" type="text/css">
  <link href="https://fonts.googleapis.com" rel="preconnect">
  <link href="https://fonts.gstatic.com" rel="preconnect" crossorigin="anonymous">
  <link rel="preload" as="style" href="{FONTS}" onload="this.onload=null;this.rel='stylesheet'">
  <noscript><link href="{FONTS}" rel="stylesheet"></noscript>
  <script type="text/javascript">!function(o,c){{var n=c.documentElement,t=" w-mod-";n.className+=t+"js",("ontouchstart"in o||o.DocumentTouch&&c instanceof DocumentTouch)&&(n.className+=t+"touch")}}(window,document);</script>
  <link rel="icon" href="/favicon.ico" sizes="48x48">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <meta name="theme-color" content="#081524">

{MODAL_CSS}
  <script defer src="/_vercel/insights/script.js"></script>
  <!-- Vercel Speed Insights (script served automatically when deployed on Vercel) -->
  <script>
    window.si = window.si || function () {{ (window.siq = window.siq || []).push(arguments); }};
  </script>
  <script defer src="/_vercel/speed-insights/script.js"></script>
{head_extra}
</head>
<body class="{body_class}"{body_attrs}>
  <div class="page-wrapper">
    <div class="global-scripts w-embed w-script">
      <style>
  html, body {{
    height: auto !important;
    overflow: visible !important;
  }}
</style>
      <script defer src="/js/lenis.min.js"></script>
      <script>
  document.addEventListener("DOMContentLoaded", function () {{
    if (!window.Lenis) return;
    const lenis = window.mycLenis = new Lenis({{
      duration: 1.2,
      easing: t => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
      smooth: true,
    }});
    function raf(time) {{
      lenis.raf(time);
      requestAnimationFrame(raf);
    }}
    requestAnimationFrame(raf);
  }});
</script>
    </div>
    {header(old, lang)}
    <main id="main" class="main-wrapper">
{body}
    </main>
    {footer(old, lang)}
  </div>{wf}

{sticky(old, lang, yacht)}
{modal(old, lang)}
{extras(old, lang)}
<script src="/js/tracking.js"></script>
<script defer src="/js/myc-site.js"></script>
</body>
</html>
'''


# =============================================================================== rebuild 2026-12: cards, rates, trust, newsletter
ICON_CHECK = '<svg class="myc-ck" width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M3 8.5l3.2 3.2L13 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_ARROW_L = '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M10 3L5 8l5 5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_ARROW_R = '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M6 3l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_FB = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M13.5 21v-7.5H16l.5-3h-3V8.6c0-.9.3-1.6 1.6-1.6H16.600V4.300C16.300 4.200 15.400 4 14.300 4 12 4 10.500 5.400 10.500 8v2.500H8v3h2.500V21z"/></svg>'
ICON_MAIL = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true" focusable="false"><rect x="3" y="5.5" width="18" height="13" rx="1.5"/><path d="M3.500 7l8.500 6.500L20.500 7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_LINK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true" focusable="false"><path d="M10 14a4 4 0 0 0 5.700 0l3-3a4 4 0 0 0-5.700-5.700l-1 1"/><path d="M14 10a4 4 0 0 0-5.700 0l-3 3a4 4 0 0 0 5.700 5.700l1-1"/></svg>'
ICON_SHARE = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 15V4M8 7.500L12 3.500l4 4M5 12v7h14v-7"/></svg>'
ICON_FUNNEL = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M2 3h12l-4.500 5.500V13l-3-1.500V8.500z"/></svg>'
ICON_SEARCH = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true" focusable="false"><circle cx="7" cy="7" r="4.500"/><path d="M10.500 10.500L14 14"/></svg>'
ICON_COMPASS = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="8" cy="8" r="6"/><path d="M10.500 5.500l-1.500 3.500-3.500 1.500 1.500-3.500z"/></svg>'
ICON_PLUS = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" aria-hidden="true" focusable="false"><circle cx="8" cy="8" r="6"/><path d="M8 5.500v5M5.500 8h5"/></svg>'
ICON_HELP = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" aria-hidden="true" focusable="false"><circle cx="8" cy="8" r="6"/><path d="M6.300 6.300a1.800 1.800 0 1 1 2.600 1.600c-.600.300-.900.700-.900 1.300"/><circle cx="8" cy="11.300" r=".500" fill="currentColor"/></svg>'


def money(n):
    return "${:,}".format(n)


def rate(old, hours):
    """Owner-confirmed rate for `hours` (4, 6 or 8) or None."""
    return RATES["yachts"][old].get(str(hours))


def inclusion(old, lang="en"):
    return T[lang]["inc_" + RATES["yachts"][old]["inclusion"]]


def features(b):
    """Filter features that the existing amenity copy supports. Nothing here is a new claim."""
    text = " ".join(b["amenities"]).lower() + " " + (b.get("feature") or "").lower()
    f = []
    if "jacuzzi" in text:
        f.append("jacuzzi")
    if "flybridge" in text:
        f.append("flybridge")
    if b.get("cabins"):
        f.append("cabin")
    if "swim platform" in text:
        f.append("swim-platform")
    return f


FEATURE_LABELS = {
    "en": {"jacuzzi": "Jacuzzi", "flybridge": "Flybridge", "cabin": "Cabin on board", "swim-platform": "Swim platform"},
    "es": {"jacuzzi": "Jacuzzi", "flybridge": "Flybridge", "cabin": "Camarote a bordo", "swim-platform": "Plataforma de baño"},
    "pt-BR": {"jacuzzi": "Jacuzzi", "flybridge": "Flybridge", "cabin": "Cabine a bordo", "swim-platform": "Plataforma de banho"},
}
TYPE_LABELS = {
    "es": {"Flybridge yacht": "Yate flybridge", "Motor yacht": "Yate a motor", "Sport yacht": "Yate deportivo", "Sport boat": "Lancha deportiva", "Jet boat": "Lancha jet"},
    "pt-BR": {"Flybridge yacht": "Iate flybridge", "Motor yacht": "Iate a motor", "Sport yacht": "Iate esportivo", "Sport boat": "Lancha esportiva", "Jet boat": "Lancha a jato"},
}


def type_label(b, lang="en"):
    return TYPE_LABELS.get(lang, {}).get(b["type"], b["type"])


_FC = None


def gallery(old):
    global _FC
    if _FC is None:
        _FC = json.loads((Path(__file__).parent / "fleet_content.json").read_text(encoding="utf-8"))
    return _FC[old]["gallery"]


def yacht_photos(old):
    """(hero photo, card photo, hero focus) for a yacht, from data/rates.json 'photos'."""
    g = gallery(old)
    c = RATES["photos"][old]
    return g[c["hero"]], g[c["card"]], tuple(c.get("hero_focus", (0.5, 0.5)))


def ycard(b, lang="en", heading="h3", eager=False, sizes="(max-width: 640px) 100vw, (max-width: 1119px) 50vw, 420px"):
    """Yacht card (rebuild 2.1): no box, no buttons, the whole card links to the yacht page.

    3:2 photo slider (first photo rendered, the rest loaded on demand), length | make, inclusion line,
    yacht type, price for 4 hours. Never a guest count.
    """
    t = T[lang]
    old = b["old"]
    href = lurl(old, lang)
    _, card_photo, _ = yacht_photos(old)
    g = gallery(old)
    rest = [x for x in g if x["src"] != card_photo["src"]][:5]
    first = PH.picture(card_photo["src"], "card", alt_for(card_photo, lang), sizes=sizes, eager=eager)
    later = []
    for x in rest:
        d = PH.derive(x["src"], "card", widths=(800,), formats=("webp",), fallback=False)
        later.append({"src": "/" + d["webp"][-1][0], "alt": alt_for(x, lang)})
    n = 1 + len(later)
    slider = ""
    if later:
        dots = "".join(f'<span class="myc-yc-dot{" is-on" if i == 0 else ""}"></span>' for i in range(n))
        slider = (f'<button type="button" class="myc-yc-arrow myc-yc-prev" aria-label="{t["prev"]}">{ICON_ARROW_L}</button>'
                  f'<button type="button" class="myc-yc-arrow myc-yc-next" aria-label="{t["next"]}">{ICON_ARROW_R}</button>'
                  f'<div class="myc-yc-dots" aria-hidden="true">{dots}</div>')
    length, make = b["name"].split("' ", 1)
    feats = " ".join(features(b))
    return f"""<article class="myc-yc" data-yacht="{esc(b["name"])}" data-length="{b["length"]}" data-price="{b["price"]}" data-feature="{feats}" data-occasions="{" ".join(b["occasions"])}">
  <div class="myc-yc-media" data-slides="{esc(json.dumps(later, ensure_ascii=False))}">
    <div class="myc-yc-track"><div class="myc-yc-slide">{first}</div></div>
    {slider}
  </div>
  <div class="myc-yc-body">
    <{heading} class="myc-yc-name"><a href="{href}" aria-label="{esc(b["name"])}"><span class="myc-yc-len">{length}'</span><span class="myc-yc-bar" aria-hidden="true"></span><span class="myc-visually-hidden"> </span><span class="myc-yc-make">{esc(make)}</span></a></{heading}>
    <p class="myc-yc-inc">{inclusion(old, lang)}</p>
    <p class="myc-yc-type">{type_label(b, lang)}</p>
    <p class="myc-yc-price"><span class="p">{money(rate(old, 4))}</span> <span class="u">{t["per4"]}</span></p>
  </div>
</article>"""


ALT_I18N = {}
for _code in ("es", "pt-BR"):
    _f = Path(__file__).parent / "i18n" / f"alt.{_code}.json"
    ALT_I18N[_code] = json.loads(_f.read_text(encoding="utf-8")) if _f.exists() else {}


def alt_for(photo, lang="en"):
    """Alt text of a gallery photo in `lang` (i18n/alt.<lang>.json), English until translated."""
    return ALT_I18N.get(lang, {}).get(photo["src"], photo["alt"])


TRUST = {
    "en": ["Licensed USCG captain and crew on every charter", "Booked direct, no broker markup", "Answered 24/7, confirmed in minutes",
           "One price on every regular date", "One private dock on the Miami River", "Service in English and Spanish"],
    "es": ["Capitán con licencia USCG y tripulación en cada charter", "Reserva directa, sin comisión de intermediarios", "Respuesta 24/7, confirmación en minutos",
           "Un solo precio en todas las fechas regulares", "Un muelle privado en el río Miami", "Atención en inglés y español"],
    "pt-BR": ["Capitão licenciado pela USCG e tripulação em todo charter", "Reserva direta, sem comissão de intermediários", "Atendimento 24/7, confirmação em minutos",
              "Um só preço em todas as datas regulares", "Um píer privativo no Miami River", "Atendimento em inglês e espanhol"],
}


def trust_row(lang="en"):
    """The six claims already made on the site, as a row of small check items (rebuild 6.3)."""
    return '<ul class="myc-trust" data-stagger>' + "".join(f"<li>{ICON_CHECK}<span>{esc(x)}</span></li>" for x in TRUST[lang]) + "</ul>"


def newsletter(lang="en"):
    """Newsletter block (rebuild 6.4). Posts the address to the existing lead handler until an email tool is chosen."""
    t = T[lang]
    return f"""<section class="myc-nl myc-light" aria-labelledby="myc-nl-h" data-track-location="newsletter">
        <div class="myc-wrap myc-nl-inner" data-reveal>
          <h2 class="myc-h2" id="myc-nl-h">{t["nl_h"]}</h2>
          <p class="myc-nl-p">{t["nl_p"]}</p>
          <form class="myc-nl-form" data-newsletter novalidate data-err-email="{esc(t["err_email"])}" data-err-send="{esc(t["err_send"])}">
            <label class="myc-visually-hidden" for="nl-email">{t["nl_label"]}</label>
            <input type="email" id="nl-email" name="email" placeholder="{esc(t["nl_ph"])}" autocomplete="email" inputmode="email" required>
            <label class="myc-hp" for="nl-company">Leave this field empty<input type="text" id="nl-company" name="company" tabindex="-1" autocomplete="off"></label>
            <input type="hidden" name="language" value="{lang}">
            <button type="submit" class="myc-tlink myc-nl-btn">{t["nl_btn"]}{ICON_CHEV_R}</button>
            <p class="myc-nl-msg" role="status" aria-live="polite" data-ok="{esc(t["nl_ok"])}"></p>
          </form>
          <p class="myc-nl-consent">{t["nl_consent"]}</p>
        </div>
      </section>"""


# =============================================================================== phase 6: team and reviews (render nothing without data)
def team_section(lang="en"):
    """Team row (rebuild 6.1). Real people only: empty until seo-tools/data/team.json has members."""
    members = TEAM.get("members") or []
    if not members:
        return ""
    t = T[lang]
    head = {"en": ("Meet the <em>team</em>", "The people who answer when you call.", "Meet {n}", "Message {n} on WhatsApp"),
            "es": ("Conozca al <em>equipo</em>", "Las personas que responden cuando usted llama.", "Conozca a {n}", "Escriba a {n} por WhatsApp"),
            "pt-BR": ("Conheça a <em>equipe</em>", "As pessoas que atendem quando você liga.", "Conheça {n}", "Fale com {n} no WhatsApp")}[lang]
    cards = []
    for i, m in enumerate(members):
        first = m.get("first_name") or m["name"].split()[0]
        pic = PH.picture(m["photo"], "portrait", m["name"], sizes="(max-width: 640px) 100vw, 320px") if m.get("photo") else ""
        langs = ", ".join(m.get("languages") or [])
        cards.append(f"""<article class="myc-tm"><div class="myc-tm-photo">{pic}</div><h3 class="myc-tm-name">{esc(m["name"])}</h3><p class="myc-tm-title">{esc(m.get("title", ""))}</p>
  <button type="button" class="myc-b myc-b-line myc-b-block" data-bio="tm-{i}">{head[2].format(n=esc(first))}</button>
  <template id="tm-{i}"><div class="myc-bio"><div class="myc-bio-photo">{pic}</div><div class="myc-bio-txt"><p class="myc-pop-h">{esc(m["name"])}</p><p class="myc-tm-title">{esc(m.get("title", ""))}</p><p>{esc(m.get("bio", ""))}</p><p class="myc-label">{esc(langs)}</p>
  <a class="myc-btn myc-btn-wa" href="{wa_url(m.get("whatsapp_text") or DEFAULT_WA_TEXT)}" target="_blank" rel="noopener">{ICON_WA}{head[3].format(n=esc(first))}</a></div></div></template></article>""")
    return f"""<section class="myc-sec myc-team" aria-labelledby="team-h"><div class="myc-wrap">
          <div data-reveal><h2 class="myc-h2" id="team-h">{head[0]}</h2><p class="myc-team-p">{head[1]}</p></div>
          <div class="myc-team-grid" data-stagger>{"".join(cards)}</div></div></section>"""


DEFAULT_WA_TEXT = "Hi! I'd like to book a private yacht in Miami. My date:"


def reviews_section(lang="en"):
    """Reviews carousel (rebuild 6.2). Renders only when data/reviews.json is marked verified; text is never edited."""
    if not reviews_live():
        return ""
    t = T[lang]
    d = REVIEWS_DATA
    head = {"en": ("From our guests", "on Google", "Posted on Google", "Read all reviews"),
            "es": ("De nuestros clientes", "en Google", "Publicado en Google", "Leer todas las reseñas"),
            "pt-BR": ("Dos nossos clientes", "no Google", "Publicado no Google", "Ler todas as avaliações")}[lang]
    rating = f'<p class="myc-rv-score"><strong>{esc(str(d["rating"]))} {head[1]}</strong>{stars()}</p>' if d.get("rating") else ""
    cards = []
    for r in d["reviews"]:
        name = r.get("name") or ""
        avatar = f'<span class="myc-rv-av" aria-hidden="true">{esc(name[:1].upper())}</span>' if name else ""
        cards.append(f'<div class="myc-car-item"><article class="myc-rv">{avatar}<p class="myc-rv-name">{esc(name)}</p><p class="myc-rv-src">{ICON_GOOGLE}{head[2]}</p>{stars()}'
                     f'<blockquote><p>{esc(r["text"])}</p></blockquote></article></div>')
    return f"""<section class="myc-sec myc-dark myc-reviews2" aria-labelledby="rv-h"><div class="myc-wrap">
          <div class="myc-car-head" data-reveal><div><p class="myc-eyebrow">{head[0]}</p><h2 class="myc-h2" id="rv-h">{head[0]}</h2>{rating}
          <a class="myc-tlink" href="{d["profile_url"]}" target="_blank" rel="noopener">{head[3]}</a></div>
          <div class="myc-car-nav"><button type="button" class="myc-car-arrow" data-car-prev aria-label="{t["prev"]}">{ICON_ARROW_L}</button><button type="button" class="myc-car-arrow" data-car-next aria-label="{t["next"]}">{ICON_ARROW_R}</button></div></div>
          <div class="myc-car myc-car-3" data-carousel><div class="myc-car-track">{"".join(cards)}</div></div></div></section>"""


def booking_review(lang="en"):
    """One short review beside the yacht booking form, only when reviews are verified."""
    if not reviews_live():
        return ""
    r = min(REVIEWS_DATA["reviews"], key=lambda x: len(x["text"]))
    return f'<aside class="myc-bk-review">{stars()}<blockquote><p>{esc(r["text"])}</p></blockquote><p class="myc-rv-src">{ICON_GOOGLE}{esc(r.get("name") or "")}</p></aside>'
