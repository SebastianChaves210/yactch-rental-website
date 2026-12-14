# -*- coding: utf-8 -*-
"""Rebuilt templates (2026-12, phase 2): the yacht page and the yachts listing page.

One template each for all nine yachts and all three languages. Copy comes from
seo-tools/data/yacht_copy.json (captured from the live pages; yacht_copy.<lang>.json for translations),
rates and inclusion lines from seo-tools/data/rates.json. No guest count anywhere.
"""
import copy as _copy
import html as H
import json, re
from pathlib import Path

import ia
import chrome
import photos as PH
from ia import FLEET, FLEET_BY_OLD, PAGES, SITE, TEL, PHONE_DISPLAY, wa_for, wa_url
from chrome import (T, esc, lurl, money, rate, inclusion, ycard, ICON_CHEV_R, ICON_CHECK, ICON_WA, ICON_PHONE, ICON_FB, ICON_MAIL,
                    ICON_LINK, ICON_SHARE, ICON_CHEVRON, ICON_ARROW_L, ICON_ARROW_R, ICON_FUNNEL, ICON_COMPASS, ICON_PLUS, ICON_HELP)

DATA = Path(__file__).parent / "data"
COPY = {"en": json.loads((DATA / "yacht_copy.json").read_text(encoding="utf-8"))}
for _code in ("es", "pt-BR"):
    _f = DATA / f"yacht_copy.{_code}.json"
    COPY[_code] = json.loads(_f.read_text(encoding="utf-8")) if _f.exists() else {}
HUB = {}
for _code in ("en", "es", "pt-BR"):
    _f = DATA / f"hub_copy.{_code}.json"
    HUB[_code] = json.loads(_f.read_text(encoding="utf-8")) if _f.exists() else {}

SHOW_GROUP = bool(chrome.RATES.get("show_group_size_field"))


def has_copy(old, lang):
    return lang == "en" or old in COPY.get(lang, {})


def localize(html_text, lang):
    """Point internal links of translated copy at the same page in that language (where it exists)."""
    if lang == "en":
        return html_text
    by_url = {p["url"]: k for k, p in PAGES.items()}

    def fix(m):
        url, frag = m.group(1), m.group(2) or ""
        key = by_url.get(url)
        return f'href="{lurl(key, lang)}{frag}"' if key else m.group(0)
    return re.sub(r'href="(/[a-z0-9/\-]*)(#[^"]*)?"', fix, html_text)


def rates_row(old, lang, cls="myc-rates"):
    t = T[lang]
    cells = []
    for h in (4, 6, 8):
        r = rate(old, h)
        dur = t["hours"].format(n=h)
        if r:
            cells.append(f'<li><span class="p">{money(r)}</span> <span class="d"><span class="sl">/ </span>{dur}</span></li>')
        else:
            cells.append(f'<li class="is-ask"><span class="d">{dur}:</span> <span class="a">{t["ask_us"]}</span></li>')
    return f'<ul class="{cls}">' + "".join(cells) + "</ul>"


def acc(items, cls="", level="h2"):
    """Accordion. items = [(id, title, body_html, open)]."""
    out = []
    for sid, title, body, is_open in items:
        out.append(f"""<div class="myc-acc-item{" is-open" if is_open else ""}" id="{sid}">
            <{level} class="myc-acc-head"><button type="button" class="myc-acc-btn" aria-expanded="{"true" if is_open else "false"}" aria-controls="{sid}-panel"><span>{title}</span><svg class="myc-acc-chev" width="16" height="16" viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button></{level}>
            <div class="myc-acc-panel" id="{sid}-panel" role="region"><div><div class="myc-acc-body">
{body}
            </div></div></div>
          </div>""")
    return f'<div class="myc-acc {cls}">' + "\n".join(out) + "</div>"


def similar_to(b, n=6):
    """Nearest yachts by length and price (both normalised), the owner's own picks first."""
    first = [FLEET_BY_OLD[o] for o in b["similar"]]
    rest = [x for x in FLEET if x is not b and x not in first]
    rest.sort(key=lambda x: abs(x["length"] - b["length"]) / 60 + abs(x["price"] - b["price"]) / 4000)
    return (first + rest)[:n]


def service_jsonld(old, raw, lang):
    """The published Service JSON-LD, unchanged except that confirmed 6 and 8 hour rates are added as offers."""
    obj = json.loads(raw)
    if obj.get("@type") != "Service" or not isinstance(obj.get("offers"), dict):
        return obj
    base = obj["offers"]
    offers = [base]
    for h in (6, 8):
        r = rate(old, h)
        if not r:
            continue
        o = {"@type": "Offer", "name": base.get("name", "").replace("4-hour", f"{h}-hour"), "price": str(r), "priceCurrency": "USD",
             "priceSpecification": {"@type": "UnitPriceSpecification", "price": str(r), "priceCurrency": "USD", "unitText": f"{h} hours",
                                    "referenceQuantity": {"@type": "QuantitativeValue", "value": h, "unitCode": "HUR"}},
             "availability": base.get("availability"), "url": base.get("url"), "seller": base.get("seller")}
        offers.append({k: v for k, v in o.items() if v})
    if len(offers) > 1:
        obj["offers"] = offers
    return obj


def yacht_page(b, lang="en"):
    old = b["old"]
    t = T[lang]
    c = COPY[lang][old] if has_copy(old, lang) else COPY["en"][old]
    en = COPY["en"][old]
    name = b["name"]
    L = lambda s: localize(s, lang)
    hero_photo, card_photo, hero_focus = chrome.yacht_photos(old)
    g = chrome.gallery(old)
    n = len(g)
    trail = chrome.trail_for(old, lang)

    # ---- H1: the existing heading text, split into the yacht name (large, gold) and its phrase (small line above)
    h1_text = H.unescape(c["h1"])
    m = re.match(r"^(.*?)(,\s*|\s*\|\s*)(.*)$", h1_text)
    if lang == "en" and m and m.group(1).strip() == name:
        phrase, sep = m.group(3), m.group(2)
    else:
        phrase, sep = t["y_eyebrow"], ", "
    h1 = (f'<span class="myc-yh-name">{esc(name)}</span><span class="myc-visually-hidden">{esc(sep)}</span>'
          f'<span class="myc-yh-eyebrow">{esc(phrase)}</span>')

    # ---- price row + inclusion line (inside the hero's bottom block)
    book_btn = (f'<a class="myc-b myc-b-gold myc-book-btn" href="#booking" data-book-scroll data-track-name="book_this_yacht_hero">'
                f'{t["book_this"]}{ICON_CHEV_R}</a>')
    hero_extra = f"""
          <div class="myc-yh-row">
            {rates_row(old, lang)}
            {book_btn}
          </div>
          <p class="myc-yh-inc"><span>{inclusion(old, lang)}</span></p>"""
    hero = chrome.photo_hero(old, lang, size="yacht", h1=h1, photo=(hero_photo["src"], hero_focus), alt=chrome.alt_for(hero_photo, lang),
                             trail=trail, extra=hero_extra)
    hero = hero.replace('<h1 class="myc-h1">', '<h1 class="myc-h1 myc-yh-h1">', 1)

    # ---- share
    page_url = ia.lang_abs(old, lang)
    share_text = f"{name} | Miami Yacht Collective"
    from urllib.parse import quote
    share = f"""<div class="myc-share" data-share data-url="{page_url}" data-title="{esc(share_text)}" data-copied="{esc(t["link_copied"])}">
          <p class="myc-share-l">{t["share"]}</p>
          <a class="myc-share-b" href="https://wa.me/?text={quote(share_text + " " + page_url, safe="")}" target="_blank" rel="noopener" aria-label="{t["share_wa"]}" data-track-name="share_whatsapp" data-track-location="share">{ICON_WA}</a>
          <a class="myc-share-b" href="https://www.facebook.com/sharer/sharer.php?u={quote(page_url, safe="")}" target="_blank" rel="noopener" aria-label="{t["share_fb"]}" data-track-name="share_facebook">{ICON_FB}</a>
          <a class="myc-share-b" href="mailto:?subject={quote(share_text, safe="")}&amp;body={quote(page_url, safe="")}" aria-label="{t["share_mail"]}" data-track-name="share_email" data-track-location="share">{ICON_MAIL}</a>
          <button type="button" class="myc-share-b" data-share-copy aria-label="{t["share_copy"]}" data-track-name="share_copy">{ICON_LINK}</button>
          <span class="myc-share-msg" role="status" aria-live="polite"></span>
          <button type="button" class="myc-b myc-b-line-dark myc-share-native" data-share-native data-track-name="share_native">{ICON_SHARE}{t["share"]}</button>
        </div>"""

    # ---- spec strip (no guests column; a column is omitted when the owner has not given the fact)
    spec = chrome.RATES["specs"].get(old, {})
    if old == "flybridge":
        crew = {"en": "Captain and mate", "es": "Capitán y marinero", "pt-BR": "Capitão e marinheiro"}[lang]
    elif b.get("crew") is None:
        crew = {"en": "Captain and crew", "es": "Capitán y tripulación", "pt-BR": "Capitão e tripulação"}[lang]
    else:
        k = b["crew"]
        crew = {"en": f"Captain + {k} crew", "es": f"Capitán + {k} de tripulación", "pt-BR": f"Capitão + {k} de tripulação"}[lang]
    strip = [(t["spec_year"], spec.get("year")), (t["spec_length"], t["ft"].format(n=b["length"])), (t["spec_builder"], spec.get("builder")),
             (t["spec_type"], chrome.type_label(b, lang)), (t["spec_crew"], crew), (t["spec_departs"], t["departs_v"])]
    strip_html = "".join(f'<div><dt>{k}</dt><dd>{esc(str(v))}</dd></div>' for k, v in strip if v)

    # ---- highlights: five short lines from the existing amenity copy
    amen = c.get("amenities") or en["amenities"]
    hl = "".join(f"<li>{ICON_CHECK}<span>{a}</span></li>" for a in amen[:5])

    # ---- accordions: every block of the previous page is here, nothing dropped
    specs_rows = [(k, v) for k, v in c["specs"] if k not in ("Guests", "Invitados", "Convidados", "Pasajeros", "Passageiros")]
    specs_html = "".join(f"<dt>{k}</dt><dd>{L(v)}</dd>" for k, v in specs_rows)
    occ = L("".join(f'<li><a href="{u}">{lab}</a></li>' for u, lab in c["occasions"]))
    about = f"""<p class="myc-acc-lede">{L(c["lede"])}</p>
<h3>{c["overview_title"]}</h3>
{L(c["overview_html"])}
<h3>{c["onboard_title"]}</h3>
{L(c["onboard_html"])}
{L(c.get("onboard_after_html", ""))}
<h3>{t["acc_specs"]}</h3>
<dl class="myc-specs">{specs_html}</dl>
<h3>{c["occasions_title"]}</h3>
<ul class="myc-chips">{occ}</ul>
{L(c.get("occasions_after_html", ""))}"""
    inc_list = "".join(f"<li>{ICON_CHECK}<span>{i}</span></li>" for i in c["included"])
    included = f"""<p><strong>{t["hours"].format(n=4)}, {money(rate(old, 4))}.</strong> {c["tier_note"]}.</p>
<ul class="myc-checks-l">{inc_list}</ul>
{L(c["pricing_notes_html"])}
<p class="myc-note">{t["card_fee"]}</p>"""
    amen_html = '<ul class="myc-checks-l myc-checks-2">' + "".join(f"<li>{ICON_CHECK}<span>{a}</span></li>" for a in amen) + "</ul>"
    steps = "".join(f'<li><span class="t">{tm}</span><strong>{h}</strong><p>{L(p)}</p></li>' for tm, h, p in c["itinerary"])
    itin = f"""<h3>{c["itinerary_title"]}</h3>
{L(c["itinerary_intro_html"])}
<ol class="myc-tl">{steps}</ol>
{L(c.get("itinerary_after_html", ""))}"""
    qa = []
    for f in c["faq"]:
        if "q" in f:
            qa.append(f'<div class="myc-qa"><h3>{f["q"]}</h3>{L(f["a_html"])}</div>')
        else:
            qa.append(L(f["html"]))
    accordions = acc([
        ("about", t["acc_about"], about, True),
        ("included", t["acc_included"], included, False),
        ("amenities", t["acc_amenities"], amen_html, False),
        ("itinerary", t["acc_itinerary"], itin, False),
        ("faq", t["acc_questions"], "\n".join(qa), False),
    ])

    # ---- photo grid: first 6 photos (4:3 tiles), every photo in the lightbox
    tiles = []
    for i, x in enumerate(g[:6]):
        pic = PH.picture(x["src"], "gallery", chrome.alt_for(x, lang), sizes="(max-width: 767px) 50vw, 640px", eager=False,
                         img_attrs="" if i >= 2 else "")
        if i < 2:
            pic = pic.replace('loading="lazy"', 'loading="eager"')
        tiles.append(f'<a href="/{x["src"]}" data-full data-alt="{esc(chrome.alt_for(x, lang))}">{pic}</a>')
    rest = "".join(f'<li><a href="/{x["src"]}" data-full data-alt="{esc(chrome.alt_for(x, lang))}">{esc(chrome.alt_for(x, lang))}</a></li>' for x in g[6:])
    see_all = f'<button type="button" class="myc-gal-all" data-lightbox-open data-track-name="see_all_photos">{t["see_all_photos"].format(n=n)}</button>' if n > 1 else ""
    grid = f"""<div class="myc-pg{" is-single" if n == 1 else ""}" data-lightbox data-lightbox-label="{esc(t["photos_label"].format(name=name))}"
             data-lb-close="{t["lb_close"]}" data-lb-prev="{t["lb_prev"]}" data-lb-next="{t["lb_next"]}">
{chr(10).join(tiles)}
          </div>
          {'<ul class="myc-gal-rest" hidden>' + rest + "</ul>" if rest else ""}
          {see_all}"""

    # ---- booking form
    req = f' <span class="myc-req">{t["required"]}</span>'
    dur_opts = []
    for h in (4, 6, 8):
        r = rate(old, h)
        label = f'{t["hours"].format(n=h)}, {money(r)}' if r else t["hours_ask"].format(n=h)
        dur_opts.append(f'<option value="{t["hours"].format(n=h)}"{" selected" if h == 4 else ""}>{label}</option>')
    jet = chrome.RATES["jet_ski_usd"]
    addons = [(f'{t["jet_ski"]} ({money(jet)})', f"Jet ski (${jet})")]
    addon_html = "".join(f'<label class="myc-check-item"><input type="checkbox" name="addons" value="{esc(v)}">{lab}</label>' for lab, v in addons)
    group = (f'<div class="myc-field"><input type="number" id="bk-group" name="group" min="1" inputmode="numeric"><label for="bk-group">{t["f_group"]} <span class="myc-req">{t["optional"]}</span></label></div>'
             if SHOW_GROUP else "")
    wa_after = ia.WA[old] if old == "flybridge" else (
        {"en": f"Hi! I'm {{name}}. I just sent a request for the {name} on {{date}}, {{duration}}.",
         "es": f"¡Hola! Soy {{name}}. Acabo de enviar una solicitud para el {name} el {{date}}, {{duration}}.",
         "pt-BR": f"Olá! Sou {{name}}. Acabei de enviar um pedido para o {name} em {{date}}, {{duration}}."}[lang])
    review = chrome.booking_review(lang) if hasattr(chrome, "booking_review") else ""
    booking = f"""<section class="myc-sec myc-light myc-booking" id="booking" aria-labelledby="booking-h" data-track-location="booking_form">
        <div class="myc-wrap">
          <div data-reveal>
            <p class="myc-eyebrow">{t["req_eyebrow"]}</p>
            <h2 class="myc-h2" id="booking-h">{t["req_h"].format(name=esc(name))}</h2>
          </div>
          <div class="myc-bk-rates">
            {rates_row(old, lang, "myc-rates myc-rates-light")}
            <p class="myc-bk-inc">{inclusion(old, lang)}</p>
          </div>
          {chrome.trust_row(lang)}
          <form class="myc-form myc-form-3 myc-bk-form" data-request-form data-form-name="yacht_request" data-wa-after="{esc(wa_after)}" novalidate
                data-err-required="{esc(t["err_required"])}" data-err-email="{esc(t["err_email"])}" data-err-phone="{esc(t["err_phone"])}" data-ok="{esc(t["lead_ok_h"])}">
            <div class="myc-field"><input type="text" id="bk-name" name="name" autocomplete="name" required><label for="bk-name">{t["f_name"]}{req}</label></div>
            <div class="myc-field"><input type="tel" id="bk-phone" name="phone" autocomplete="tel" inputmode="tel" required><label for="bk-phone">{t["f_phone"]}{req}</label></div>
            <div class="myc-field"><input type="email" id="bk-email" name="email" autocomplete="email" inputmode="email" required><label for="bk-email">{t["f_email"]}{req}</label></div>
            <div class="myc-field"><input type="date" id="bk-date" name="date" required data-min-today><label for="bk-date">{t["f_date"]}{req}</label></div>
            <div class="myc-field"><select id="bk-duration" name="duration">{"".join(dur_opts)}</select><label for="bk-duration">{t["f_duration"]}</label></div>
            {group}
            <fieldset class="myc-checks"><legend>{t["f_addons"]}</legend><div class="myc-checks-list">{addon_html}<a class="myc-tlink" href="{lurl("add-ons", lang)}">{t["learn_addons"]}</a></div></fieldset>
            <div class="myc-field myc-field-wide"><textarea id="bk-message" name="message" rows="3" placeholder="{esc(t["f_message_ph"])}"></textarea><label for="bk-message">{t["f_message"]}</label></div>
            <input type="hidden" name="yacht" value="{esc(name)}">
            <input type="hidden" name="page_url" value="{page_url}">
            <input type="hidden" name="language" value="{lang}">
            <label class="myc-hp" for="bk-company">Leave this field empty<input type="text" id="bk-company" name="company" tabindex="-1" autocomplete="off"></label>
            <p class="myc-form-err" role="alert" hidden>{t["err_send"]}</p>
            <div class="myc-field-wide"><button type="submit" class="myc-b myc-b-gold myc-b-block" data-sending="{esc(t["sending"])}" data-track-name="request_this_yacht">{t["req_submit"]}{ICON_CHEV_R}</button></div>
          </form>
          <div class="myc-bk-done" hidden tabindex="-1" role="status">
            <p class="myc-h3" data-thanks></p>
            <p>{t["lead_ok_p"]}</p>
            <a class="myc-btn myc-btn-wa" data-wa href="{wa_for(old)}" target="_blank" rel="noopener">{ICON_WA}{t["wa_us"]}</a>
          </div>
          <div class="myc-bk-foot">
            <p class="myc-bk-note">{t["line247"]} {t["card_fee"]}</p>
            <p class="myc-bk-alt"><a class="myc-tlink" href="{wa_for(old)}" target="_blank" rel="noopener">{t["or_book_wa"]}</a><a class="myc-tlink" href="{TEL}">{t["call_num"]}</a></p>
          </div>
          {review}
        </div>
      </section>"""

    # ---- similar yachts
    sim_cards = "\n".join(f'<div class="myc-car-item">{ycard(x, lang, "h3", sizes="(max-width: 640px) 87vw, (max-width: 1119px) 50vw, 320px")}</div>' for x in similar_to(b))
    similar = f"""<section class="myc-sec myc-similar" id="similar" aria-labelledby="similar-h">
        <div class="myc-wrap">
          <div class="myc-car-head" data-reveal>
            <h2 class="myc-h2" id="similar-h">{t["similar_h"].format(name=esc(name))}</h2>
            <div class="myc-car-nav"><button type="button" class="myc-car-arrow" data-car-prev aria-label="{t["prev"]}">{ICON_ARROW_L}</button><button type="button" class="myc-car-arrow" data-car-next aria-label="{t["next"]}">{ICON_ARROW_R}</button></div>
          </div>
          {L(c.get("similar_extra_html", ""))}
          <div class="myc-car" data-carousel><div class="myc-car-track">
{sim_cards}
          </div></div>
        </div>
      </section>"""

    body = f"""
      <div class="myc-yd">
      {hero}
      <div class="myc-wrap myc-yd-body">
        {share}
        <dl class="myc-strip">{strip_html}</dl>
        <section class="myc-hl" aria-labelledby="hl-h">
          <h2 class="myc-label" id="hl-h">{t["highlights"]}</h2>
          <ul class="myc-hl-list">{hl}</ul>
        </section>
        {accordions}
        <section class="myc-photos" aria-label="{esc(t["photos_label"].format(name=name))}">
          {grid}
        </section>
      </div>
      </div>
      <a class="myc-b myc-b-gold myc-book-pin" href="#booking" data-book-scroll data-track-name="book_this_yacht_pinned" hidden>{t["book_this"]}{ICON_CHEV_R}</a>
      {booking}
      <hr class="myc-rule">
      {similar}
      {chrome.newsletter(lang)}
"""
    # ---- head: preload the hero, JSON-LD (published blocks kept; confirmed 6 and 8 hour offers added)
    blocks = []
    for i, raw in enumerate(en["jsonld"]):
        obj = service_jsonld(old, raw, lang) if i == 0 else json.loads(raw)
        blocks.append(chrome.jsonld(obj))
    head_extra = "\n".join([PH.preload(hero_photo["src"], "hero", hero_focus)] + blocks)
    title = c.get("title") or en["title"]
    desc = (c.get("desc") if lang != "en" else None) or ia.DESCRIPTIONS[old]
    return chrome.shell(old, title=title, desc=desc, body=body, head_extra=head_extra, yacht=b, lang=lang, og_alt=en["og_alt"],
                        body_class="myc-page-yacht", lean=True)


# =============================================================================== /yachts
def fleet_hub(lang="en"):
    old = "yacht"
    t = T[lang]
    hub = HUB[lang] if HUB.get(lang) else HUB["en"]
    L = lambda s: localize(s, lang)
    trail = chrome.trail_for(old, lang)
    n = len(FLEET)
    feats = []
    for b in FLEET:
        for f in chrome.features(b):
            if f not in feats:
                feats.append(f)
    order = ["jacuzzi", "flybridge", "cabin", "swim-platform"]
    feats = [f for f in order if f in feats]
    sel = lambda sid, name, label, opts: (f'<div class="myc-field"><select id="{sid}" name="{name}" data-filter="{name}">'
                                          f'<option value="">{t["any"]}</option>' + "".join(f'<option value="{v}">{l}</option>' for v, l in opts) +
                                          f'</select><label for="{sid}">{label}</label></div>')
    filters = (sel("flt-size", "size", t["f_size"], [("small", t["size_small"]), ("mid", t["size_mid"]), ("large", t["size_large"])]) +
               sel("flt-budget", "budget", t["f_budget"], [("b1", t["budget_b1"]), ("b2", t["budget_b2"]), ("b3", t["budget_b3"])]) +
               sel("flt-feature", "feature", t["f_features"], [(f, chrome.FEATURE_LABELS[lang][f]) for f in feats]))
    sort = (f'<div class="myc-field myc-sort"><select id="flt-sort" name="sort" data-filter="sort">'
            f'<option value="">{t["sort_size_desc"]}</option><option value="size-asc">{t["sort_size_asc"]}</option>'
            f'<option value="price-asc">{t["sort_price_asc"]}</option><option value="price-desc">{t["sort_price_desc"]}</option>'
            f'</select><label for="flt-sort">{t["sort_by"]}</label></div>')
    by_size = sorted(FLEET, key=lambda b: (-b["length"], -b["price"]))
    cards = "\n".join(ycard(b, lang, "h2", eager=i < 3) for i, b in enumerate(by_size))
    ask = t["ask_us"]
    rows = "\n".join(
        f'<tr><th scope="row"><a href="{lurl(b["old"], lang)}">{esc(b["name"])}</a></th><td>{t["ft"].format(n=b["length"])}</td><td>{chrome.type_label(b, lang)}</td>'
        f'<td>{money(rate(b["old"], 4))}</td><td>{money(rate(b["old"], 6)) if rate(b["old"], 6) else ask}</td><td>{money(rate(b["old"], 8)) if rate(b["old"], 8) else ask}</td>'
        f'<td>{hub["best_for"].get(b["old"], esc(b["blurb"]))}</td></tr>' for b in FLEET)
    choose = "\n".join(f'<div class="myc-choose-col"><h3 class="myc-h3">{h}</h3><p>{L(p)}</p></div>' for h, p in hub["choose"])
    faq_items = acc([(f"q{i + 1}", q, f"<p>{L(a)}</p>", i == 0) for i, (q, a) in enumerate(hub["faq"])], cls="myc-acc-q", level="h3")
    hero = chrome.photo_hero(old, lang, size="listing", h1=t["hub_h1"], alt=chrome.photo_alt(chrome.page_photo(old)[0]), trail=trail)
    body = f"""
      {hero}
      <div class="myc-rbar">
        <div class="myc-wrap myc-rbar-inner">
          <p class="myc-rbar-count" aria-live="polite" data-count-one="{t["yacht_available"]}" data-count-many="{t["yachts_available"]}"><strong data-filter-count>{n}</strong> <span data-filter-count-label>{t["yachts_available"]}</span></p>
          <div class="myc-rbar-links">
            <a class="myc-b myc-b-line" href="{lurl("services", lang)}" data-track-name="results_experiences">{ICON_COMPASS}{t["experiences"]}</a>
            <a class="myc-b myc-b-line" href="{lurl("add-ons", lang)}" data-track-name="results_addons">{ICON_PLUS}{t["addons"]}</a>
            <a class="myc-b myc-b-line" href="#faq" data-track-name="results_faqs">{ICON_HELP}{t["faqs"]}</a>
          </div>
          <div class="myc-rbar-sort">{sort}</div>
          <button type="button" class="myc-b myc-b-line myc-rbar-open" data-filter-open aria-controls="myc-filters" aria-expanded="false">{ICON_FUNNEL}{t["filter_sort"]}</button>
        </div>
      </div>
      <section class="myc-list myc-light" aria-label="{esc(t["yachts"])}">
        <div class="myc-wrap myc-list-grid">
          <aside class="myc-flt" id="myc-filters" aria-label="{t["filter_by"]}">
            <div class="myc-flt-inner">
              <div class="myc-flt-head"><p class="myc-label">{ICON_FUNNEL}{t["filter_by"]}</p><button type="button" class="myc-flt-x" data-filter-close aria-label="{t["close"]}">{chrome.ICON_X}</button></div>
              <form class="myc-form myc-flt-form" data-filter-form>
                {filters}
                <div class="myc-flt-sort-m"></div>
              </form>
              <button type="button" class="myc-tlink" data-filter-reset>{t["clear_filters"]}</button>
              <button type="button" class="myc-b myc-b-gold myc-b-block myc-flt-apply" data-filter-close>{t["show_results"]}</button>
            </div>
          </aside>
          <div class="myc-list-main">
            <div class="myc-ygrid" data-filter-grid>
{cards}
            </div>
            <div class="myc-empty" data-filter-empty hidden>
              <p class="myc-h3">{t["no_match"]}</p>
              <div class="myc-empty-actions"><button type="button" class="myc-tlink" data-filter-reset>{t["clear_filters"]}</button>{chrome.lead_button(old, lang, cls="myc-b myc-b-line", name="filter_empty_specialist")}</div>
            </div>
            <p class="myc-list-intro">{L(hub["intro"])}</p>
          </div>
        </div>
      </section>
      <section class="myc-sec myc-glance" aria-labelledby="glance-h">
        <div class="myc-wrap">
          <h2 class="myc-h2" id="glance-h" data-reveal>{t["glance_h"]}</h2>
          <div class="myc-table-wrap"><table class="myc-tbl">
<thead><tr><th scope="col">{t["th_yacht"]}</th><th scope="col">{t["th_length"]}</th><th scope="col">{t["th_type"]}</th><th scope="col">{t["th_4h"]}</th><th scope="col">{t["th_6h"]}</th><th scope="col">{t["th_8h"]}</th><th scope="col">{t["th_best"]}</th></tr></thead>
<tbody>
{rows}
</tbody></table></div>
          <p class="myc-glance-note">{L(hub["table_note"])} {t["card_fee"]}</p>
        </div>
      </section>
      <section class="myc-sec myc-light myc-choose" aria-labelledby="choose-h">
        <div class="myc-wrap">
          <h2 class="myc-h2" id="choose-h" data-reveal>{t["choose_h"]}</h2>
          <div class="myc-choose-grid" data-stagger>
{choose}
          </div>
          <p class="myc-choose-after">{L(hub["choose_after"])}</p>
        </div>
      </section>
      <section class="myc-sec myc-hubfaq" id="faq" aria-labelledby="hubfaq-h">
        <div class="myc-wrap myc-col-wide">
          <h2 class="myc-h2" id="hubfaq-h" data-reveal>{t["faq_h"]}</h2>
          {faq_items}
        </div>
      </section>
      {chrome.newsletter(lang)}
"""
    faq_ld = chrome.jsonld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": H.unescape(q), "acceptedAnswer": {"@type": "Answer", "text": H.unescape(re.sub(r"<[^>]+>", "", a))}} for q, a in hub["faq"]]})
    items = chrome.jsonld({"@context": "https://schema.org", "@type": "ItemList", "name": "Miami Yacht Collective Fleet", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": b["name"], "url": ia.lang_abs(b["old"], lang)} for i, b in enumerate(FLEET)]})
    head_extra = "\n".join([PH.preload(chrome.page_photo(old)[0], "hero", chrome.page_photo(old)[1]), items, chrome.breadcrumb_jsonld(ia.section_crumb(old)), faq_ld, chrome.org_jsonld()])
    return chrome.shell(old, title=hub["title"], desc=hub.get("desc") or ia.DESCRIPTIONS[old], body=body, head_extra=head_extra, lang=lang,
                        og_alt=hub["og_alt"], body_class="myc-page-yachts", lean=True)
