# -*- coding: utf-8 -*-
"""Spanish (/es/...) and Brazilian Portuguese (/pt/...) versions of the rebuilt templates (phase 1.4).

Same templates and design as English; text from seo-tools/i18n/<lang>.json, data/yacht_copy.<lang>.json,
data/hub_copy.<lang>.json and i18n/alt.<lang>.json.

While ia.I18N_PUBLISHED is False every translated page is hidden: noindex, not in the sitemap, no hreflang,
and nothing on the English site links to it. Flip the flag after the owner approves the text.
"""
import json, re
from pathlib import Path

import ia
import chrome
from ia import FLEET, PAGES, SITE

LANGS = ("es", "pt-BR")
WA_LANG = {"es": "¡Hola! Me interesa el {name}. Mi fecha:", "pt-BR": "Olá! Tenho interesse no {name}. Minha data:"}
WA_HUB = {"es": "¡Hola! Quiero reservar uno de sus yates. Mi fecha:", "pt-BR": "Olá! Quero reservar um dos seus iates. Minha data:"}


def available():
    """Pages that have a translation in every language."""
    import yacht_tpl
    olds = [b["old"] for b in FLEET if all(b["old"] in yacht_tpl.COPY.get(l, {}) for l in LANGS)]
    if all(yacht_tpl.HUB.get(l) for l in LANGS):
        olds.append("yacht")
    return olds


LEAD_OK = {"es": "Recibido, le respondemos enseguida.", "pt-BR": "Recebido, respondemos em instantes."}
FORM_TPL = {
    "Hi! I'm {name}. I'd like to book the {yacht} on {date}. You can reach me at {contact}. Is it available?": {
        "es": "¡Hola! Soy {name}. Quiero reservar el {yacht} el {date}. Pueden contactarme en {contact}. ¿Está disponible?",
        "pt-BR": "Olá! Sou {name}. Quero reservar o {yacht} em {date}. Meu contato: {contact}. Está disponível?"},
    "Hi! I'm {name}. I'd like to book a private yacht in Miami on {date}. You can reach me at {contact}.": {
        "es": "¡Hola! Soy {name}. Quiero reservar un yate privado en Miami el {date}. Pueden contactarme en {contact}.",
        "pt-BR": "Olá! Sou {name}. Quero reservar um iate privativo em Miami em {date}. Meu contato: {contact}."},
}
WA_PAGE = {"es": "¡Hola! Quiero reservar un yate privado en Miami. Mi fecha:", "pt-BR": "Olá! Quero reservar um iate privativo em Miami. Minha data:"}


def page_ready(old, dicts):
    import i18n_pages as ip
    return all(ip.translate_page(old, l, dicts[l])[0] is not None for l in LANGS)


def build_page(old, lang, d):
    """A hand-edited page in `lang`: translated <main>, chrome re-rendered in that language, attributes localised."""
    import i18n_pages as ip, ia_migrate, home_tpl
    doc, missing = ip.translate_page(old, lang, d)
    assert doc is not None, (old, lang, missing[:3])
    doc = ia_migrate.refresh_chrome(old, doc)
    if old == "index":
        doc = re.sub(r"(<!-- myc-home-hero START -->\n        ).*?(\n        <!-- myc-home-hero END -->)",
                     lambda m: m.group(1) + chrome.home_hero("index", lang) + m.group(2), doc, count=1, flags=re.S)
    t, en = chrome.T[lang], chrome.T["en"]
    pairs = [(en["lead_h"], t["lead_h"])] + [(v["en"][1], v[lang][1]) for v in chrome.CTA["pages"].values()]
    for a_, b_ in pairs:
        doc = doc.replace(f'data-lead-heading="{chrome.esc(a_)}"', f'data-lead-heading="{chrome.esc(b_)}"')
    doc = doc.replace(f'data-ok="{chrome.esc(chrome.LEAD_OK)}"', f'data-ok="{chrome.esc(LEAD_OK[lang])}"')
    for a_, b_ in FORM_TPL.items():
        doc = doc.replace(f'data-wa-template="{chrome.esc(a_)}"', f'data-wa-template="{chrome.esc(b_[lang])}"')
    return finish(doc, old, lang)


def finish(doc, old, lang):
    """Self canonical and og:url on the translated URL; hidden (noindex) until published; hreflang when published."""
    url = ia.lang_abs(old, lang)
    en = SITE + PAGES[old]["url"]
    doc = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", doc)   # the English page's own pairs
    doc = doc.replace(f'<link rel="canonical" href="{en}">', f'<link rel="canonical" href="{url}">', 1)
    doc = doc.replace(f'<meta property="og:url" content="{en}">', f'<meta property="og:url" content="{url}">', 1)
    if old == "index" and '"BreadcrumbList"' not in doc:
        doc = doc.replace("</head>", chrome.breadcrumb_jsonld([(chrome.T[lang]["home"], ia.lang_url(old, lang))]) + "\n</head>", 1)
    if ia.I18N_PUBLISHED:
        alts = "".join(f'\n  <link rel="alternate" hreflang="{c}" href="{ia.lang_abs(old, c)}">' for c in ("en", "es", "pt-BR"))
        alts += f'\n  <link rel="alternate" hreflang="x-default" href="{en}">'
        doc = doc.replace(f'<link rel="canonical" href="{url}">', f'<link rel="canonical" href="{url}">{alts}', 1)
    else:
        doc = doc.replace('<link rel="canonical"', '<meta name="robots" content="noindex, follow">\n  <link rel="canonical"', 1)
    return doc


def build_all(write_lang):
    import yacht_tpl
    import i18n_pages as ip
    dicts = {l: ip.load_dict(l) for l in LANGS}
    page_olds = [o for o in ip.pages() if page_ready(o, dicts)]
    not_ready = [o for o in ip.pages() if o not in page_olds]
    if not_ready:
        print("i18n: not fully translated yet, skipped:", ", ".join(not_ready))
    olds = available() + page_olds
    (Path(__file__).parent / "data" / "i18n_pages.json").write_text(json.dumps(olds, indent=1) + "\n", encoding="utf-8")
    ia.I18N_PAGES = set(olds)
    if not olds:
        print("i18n: no complete translations yet")
        return
    saved_wa = dict(ia.WA)
    ia.I18N_CONTEXT = True
    try:
        for lang in LANGS:
            for b in FLEET:
                if b["old"] not in olds:
                    continue
                if b["old"] != "flybridge":   # the lead bot matches the English sentence on the Flybridge page
                    ia.WA[b["old"]] = WA_LANG[lang].format(name=b["name"])
                write_lang(b["old"], lang, finish(yacht_tpl.yacht_page(b, lang), b["old"], lang))
            if "yacht" in olds:
                ia.WA["yacht"] = WA_HUB[lang]
                write_lang("yacht", lang, finish(yacht_tpl.fleet_hub(lang), "yacht", lang))
            ia.WA.clear(); ia.WA.update(saved_wa)
            for old in page_olds:
                ia.WA[old] = WA_PAGE[lang]
                write_lang(old, lang, build_page(old, lang, dicts[lang]))
            ia.WA.clear(); ia.WA.update(saved_wa)
    finally:
        ia.I18N_CONTEXT = False
        ia.WA.clear(); ia.WA.update(saved_wa)
