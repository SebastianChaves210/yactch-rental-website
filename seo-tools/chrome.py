# -*- coding: utf-8 -*-
"""Shared page chrome: skip link, header (dropdowns + mobile menu), footer, sticky bar,
booking modal, fleet cards and the document shell used by generated pages.

Every function returns an HTML string with final (clean) URLs and root-absolute assets.
"""
import html as H
import json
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
# rating_l is the one place to add the Google review count later, e.g. "from 24 Google reviews".
# Never write a count that has not been checked on the live Google profile.
T["en"].update(nav_fleet="Fleet", nav_journal="Journal", book="Book a yacht",
               hero_eyebrow=("Private", " yacht", " charters · Miami"),
               hero_l1="Miami nights", hero_l2="start on a yacht",
               hero_sub=("Private day, sunset and evening charters across Biscayne Bay", ", planned around your guests and your night", "."),
               hero_fleet="Browse the fleet", price_v="From {price}", price_l="4 hour charter", price_m="From {price} / 4 hrs",
               rating_v="5.0", rating_sr="out of 5 stars", rating_l="on Google",
               contact_call="Call", contact_or="or", contact_wa="WhatsApp")
T["es"].update(nav_fleet="Flota", nav_journal="Revista",
               hero_eyebrow=("Charters privados", " en yate", " · Miami"),
               hero_l1="Las noches de Miami", hero_l2="empiezan en un yate",
               hero_sub=("Charters privados de día, al atardecer y de noche por la bahía de Biscayne", ", pensados para sus invitados y su noche", "."),
               hero_fleet="Ver la flota", price_v="Desde {price}", price_l="Charter de 4 horas", price_m="Desde {price} / 4 h",
               rating_v="5.0", rating_sr="de 5 estrellas", rating_l="en Google",
               contact_call="Llame", contact_or="o escriba por", contact_wa="WhatsApp")
T["pt-BR"].update(nav_fleet="Frota", nav_journal="Revista",
               hero_eyebrow=("Charters privados", " de iate", " · Miami"),
               hero_l1="As noites de Miami", hero_l2="começam em um iate",
               hero_sub=("Charters privados de dia, ao pôr do sol e à noite pela Baía de Biscayne", ", planejados para os seus convidados e a sua noite", "."),
               hero_fleet="Ver a frota", price_v="A partir de {price}", price_l="Charter de 4 horas", price_m="A partir de {price} / 4 h",
               rating_v="5.0", rating_sr="de 5 estrelas", rating_l="no Google",
               contact_call="Ligue", contact_or="ou chame no", contact_wa="WhatsApp")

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
      <a class="myc-link" href="{MAPS_URL}" target="_blank" rel="noopener">{t["reviews"]} <span aria-hidden="true">&rarr;</span></a>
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
    <div><label for="{p}-guests">Guests</label><input type="number" id="{p}-guests" name="guests" min="1" inputmode="numeric" placeholder="8" required></div>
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
    return url_of(EXP_TARGET.get(lang, {}).get(slug, slug))


def _yacht_items(lang, mobile=False):
    t = T[lang]
    out = []
    for b in FLEET:
        name = NAMES.get(lang, {}).get(b["old"], b["name"])
        out.append(f'<li><a href="{url_of(b["old"])}"><span class="myc-menu-name">{esc(name)}</span>'
                   f'<span class="myc-menu-meta">{t["from_"]} {price_str(b)}</span></a></li>')
    return "\n".join(out)


def _exp_items(lang):
    return "\n".join(f'<li><a href="{_exp_href(s, lang)}">{esc(l)}</a></li>' for s, l in EXP_LABELS[lang].items())


def _dest_items(lang):
    return "\n".join(f'<li><a href="{url_of(s)}">{esc(l)}</a></li>' for s, l in DEST_LABELS[lang].items())


def _lang_switch(old, lang, cls="myc-lang"):
    t = T[lang]
    parts = []
    for code, label in (("en", "EN"), ("es", "ES"), ("pt-BR", "PT")):
        target = lang_target(old, code)
        cur = ' aria-current="true"' if code == lang else ""
        parts.append(f'<a href="{url_of(target)}" lang="{code}" hreflang="{code}"{cur}>{label}</a>')
    sep = '<span class="myc-lang-sep" aria-hidden="true">·</span>'
    return f'<nav class="{cls}" aria-label="{t["lang_nav"]}">{sep.join(parts)}</nav>'


def header(old, lang="en"):
    t = T[lang]
    wa = wa_for(old)
    cur = lambda key: ' aria-current="page"' if PAGES[old]["section"] == key or old == key else ""
    menus = [
        ("yachts", t["nav_fleet"], _yacht_items(lang), url_of("yacht"), t["all_fleet"], "myc-menu-yachts"),
        ("experiences", t["experiences"], _exp_items(lang), url_of("services"), t["all_exp"], ""),
        ("destinations", t["destinations"], _dest_items(lang), url_of("destinations"), t["all_dest"], ""),
    ]
    desk = []
    mob = []
    for key, label, items, hub, all_label, extra in menus:
        desk.append(f'''<li class="myc-nav-item myc-has-menu">
          <button type="button" class="myc-nav-link myc-nav-toggle" aria-expanded="false" aria-controls="myc-menu-{key}">{label}{ICON_CHEVRON}</button>
          <div class="myc-menu {extra}" id="myc-menu-{key}">
            <ul class="myc-menu-list">
{items}
            </ul>
            <a class="myc-menu-all" href="{hub}">{all_label} <span aria-hidden="true">&rarr;</span></a>
          </div>
        </li>''')
        mob.append(f'''<li class="myc-m-item">
          <button type="button" class="myc-m-toggle" aria-expanded="false" aria-controls="myc-m-{key}">{label}{ICON_CHEVRON}</button>
          <ul class="myc-m-sub" id="myc-m-{key}" hidden>
{items}
            <li class="myc-m-all"><a href="{hub}">{all_label} <span aria-hidden="true">&rarr;</span></a></li>
          </ul>
        </li>''')
    # Desktop nav: five items. About and Contact live in the footer and the mobile menu only.
    plain = [("miami-yacht-rental-prices", t["prices"], True), ("guides", t["nav_journal"], True),
             ("about", t["about"], False), ("contact", t["contact"], False)]
    for slug, label, in_desk in plain:
        if in_desk:
            desk.append(f'<li class="myc-nav-item"><a class="myc-nav-link" href="{url_of(slug)}"{cur(slug)}>{label}</a></li>')
        mob.append(f'<li class="myc-m-item"><a class="myc-m-link" href="{url_of(slug)}">{label}</a></li>')
    desk_html = "\n        ".join(desk)
    mob_html = "\n        ".join(mob)
    home_cur = ' aria-current="page"' if old == "index" else ""
    return f'''<a class="myc-skip" href="#main">{t["skip"]}</a>
    <header class="myc-header" id="myc-header">
      <div class="myc-header-inner">
        <a class="myc-logo" href="{url_of(lang_target(old, lang)) if lang != "en" else "/"}"{home_cur} aria-label="Miami Yacht Collective"><img src="{LOGO}" width="420" height="420" alt="Miami Yacht Collective" loading="eager" decoding="async"></a>
        <nav class="myc-nav" aria-label="{t["main_nav"]}">
          <ul class="myc-nav-list">
        {desk_html}
          </ul>
        </nav>
        <div class="myc-header-actions">
          {_lang_switch(old, lang)}
          <a class="myc-cta" href="{wa}" target="_blank" rel="noopener">{t["book"]}</a>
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
          <a class="myc-btn myc-btn-wa" href="{wa}" target="_blank" rel="noopener">{ICON_WA}{t["whatsapp"]}</a>
          <a class="myc-btn myc-btn-ghost" href="{TEL}">{ICON_PHONE}{t["call_full"]}</a>
          {_lang_switch(old, lang, "myc-lang myc-lang-mobile")}
        </div>
      </div>
    </header>'''


def footer(old, lang="en"):
    t = T[lang]
    # New Year's Eve has no published dollar rate. The sitewide line quotes the regular-date rate.
    if old == "new-years-eve-yacht-miami" and lang == "en":
        t = dict(t)
        t["footer_p"] = "Call or WhatsApp with your date and group size. Captain and crew included."
    wa = wa_for(old)
    fleet = "\n".join(f'<li><a href="{url_of(b["old"])}">{esc(NAMES.get(lang, {}).get(b["old"], b["name"]))}</a></li>' for b in FLEET)
    exp = "\n".join(f'<li><a href="{_exp_href(s, lang)}">{esc(l)}</a></li>' for s, l in EXP_LABELS[lang].items())
    dest = "\n".join(f'<li><a href="{url_of(s)}">{esc(l)}</a></li>' for s, l in DEST_LABELS[lang].items())
    langs = []
    for code, label in (("en", "English"), ("es", "Español"), ("pt-BR", "Português")):
        langs.append(f'<li><a href="{url_of(lang_target(old, code))}" lang="{code}" hreflang="{code}"{" aria-current=\"true\"" if code == lang else ""}>{label}</a></li>')
    return f'''<footer class="myc-footer" id="myc-footer">
      <div class="myc-footer-cta">
        <div class="myc-wrap myc-footer-cta-inner">
          <h2>{t["footer_h"]}</h2>
          <p>{t["footer_p"]}</p>
          <div class="myc-btn-row">
            <a class="myc-btn myc-btn-wa" href="{wa}" target="_blank" rel="noopener">{ICON_WA}{t["whatsapp"]}</a>
            <a class="myc-btn myc-btn-ghost" href="{TEL}">{ICON_PHONE}{t["call_full"]}</a>
          </div>
        </div>
      </div>
      <div class="myc-wrap myc-footer-grid">
        <div class="myc-footer-brand">
          <a href="{url_of(lang_target(old, lang)) if lang != "en" else "/"}" class="myc-footer-logo" aria-label="Miami Yacht Collective"><img src="{LOGO}" width="420" height="420" alt="Miami Yacht Collective" loading="lazy" decoding="async"></a>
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
            <li><a href="{url_of("yacht")}" class="myc-footer-more">{t["all_yachts"]} <span aria-hidden="true">&rarr;</span></a></li>
          </ul>
        </nav>
        <nav class="myc-footer-col" aria-labelledby="myc-f-exp">
          <h2 id="myc-f-exp">{t["exp_dest"]}</h2>
          <ul>
{exp}
{dest}
            <li><a href="{url_of("boat-rental-miami")}">{t["boats"]}</a></li>
            <li><a href="{url_of("events")}">{t["events"]}</a></li>
            <li><a href="{url_of("miami-yacht-rental-prices")}">{t["prices"]}</a></li>
            <li><a href="{url_of("guides")}">{t["guides"]}</a></li>
          </ul>
        </nav>
        <nav class="myc-footer-col" aria-labelledby="myc-f-co">
          <h2 id="myc-f-co">{t["company"]}</h2>
          <ul>
            <li><a href="{url_of("about")}">{t["about"]}</a></li>
            <li><a href="{url_of("gallery")}">{t["gallery"]}</a></li>
            <li><a href="{url_of("faq")}">{t["faq"]}</a></li>
            <li><a href="{url_of("add-ons")}">{t["addons"]}</a></li>
            <li><a href="{url_of("contact")}">{t["contact"]}</a></li>
            <li><a href="{url_of("booking")}">{t["book_short"]}</a></li>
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
        return f'''<div class="myc-sticky-cta myc-sticky-yacht" aria-label="{t["book_now"]}">
  <div class="myc-sticky-info"><span class="myc-sticky-price">{t["from_"][:1].upper() + t["from_"][1:]} {price_str(yacht)}</span><span class="myc-sticky-sub">{t["hours4"]}</span></div>
  <a href="{TEL}" class="myc-sticky-call" aria-label="{t["call_full"]}">{ICON_PHONE}</a>
  <a href="{wa}" target="_blank" rel="noopener" class="myc-sticky-wa">{t["book_now"]}</a>
</div>'''
    return f'''<div class="myc-sticky-cta" aria-label="{t["book_now"]}">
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
    rating = (f'{t["rating_v"]} <span aria-hidden="true">★</span>'
              f'<span class="myc-visually-hidden"> {t["rating_sr"]}</span>')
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
              <p class="myc-hh-trust-m"><span>{t["price_m"].format(price=price)}</span><span aria-hidden="true">·</span><span>{rating}</span></p>
            </div>
          </div>
          <div class="myc-hh-trust">
            <ul class="myc-hh-stats">
              <li><span class="myc-hh-v">{t["price_v"].format(price=price)}</span><span class="myc-hh-l">{t["price_l"]}</span></li>
              <li><span class="myc-hh-v">{rating}</span><span class="myc-hh-l">{t["rating_l"]}</span></li>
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


def breadcrumb_html(trail, lang="en"):
    t = T[lang]
    items = []
    for i, (name, url) in enumerate(trail):
        last = i == len(trail) - 1
        if last:
            items.append(f'<li aria-current="page">{name}</li>')
        else:
            items.append(f'<li><a href="{url}">{name}</a></li>')
    return f'<nav class="myc-crumbs" aria-label="{t["breadcrumb"]}"><ol>{"".join(items)}</ol></nav>'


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
    <div class="myc-card-actions"><a class="myc-link" href="{url_of(b["old"])}">{t["view"]} <span aria-hidden="true">&rarr;</span></a><a class="myc-btn myc-btn-sm" href="{wa_url("Hi! I'm interested in the " + b["name"] + ". My date:")}" target="_blank" rel="noopener">{t["book_now"]}</a></div>
  </div>
</article>'''


def cards(boat_olds, lang="en", heading="h3", show_blurb=True):
    from ia import FLEET_BY_OLD
    return '<div class="myc-cards">\n' + "\n".join(card(FLEET_BY_OLD[o], lang, heading, show_blurb) for o in boat_olds) + "\n</div>"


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
          hreflang=None, webflow=False, og_alt=None):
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
        wf = '\n  <script defer src="https://d3e54v103j8qbb.cloudfront.net/js/jquery-3.5.1.min.dc5e7f18c8.js?site=69ae24c3024e541e58b603ce" type="text/javascript" integrity="sha256-9/aliU8dGd2tb6OSsuzixeV4y/faTqgFtohetphbbj0=" crossorigin="anonymous"></script>\n  <script defer src="/js/webflow.js" type="text/javascript"></script>'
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
  <link href="/css/webflow.css" rel="stylesheet" type="text/css">
  <link href="/css/miami-yacht-collective.webflow.css" rel="stylesheet" type="text/css">
  <link href="/css/myc-theme.css" rel="stylesheet" type="text/css">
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
      <script defer src="https://unpkg.com/@studio-freight/lenis@1.0.42/dist/lenis.min.js"></script>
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
<script src="/js/tracking.js"></script>
<script defer src="/js/myc-site.js"></script>
</body>
</html>
'''
