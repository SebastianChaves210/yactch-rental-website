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


def finish(doc, old, lang):
    """Self canonical and og:url on the translated URL; hidden (noindex) until published; hreflang when published."""
    url = ia.lang_abs(old, lang)
    en = SITE + PAGES[old]["url"]
    doc = doc.replace(f'<link rel="canonical" href="{en}">', f'<link rel="canonical" href="{url}">', 1)
    doc = doc.replace(f'<meta property="og:url" content="{en}">', f'<meta property="og:url" content="{url}">', 1)
    if ia.I18N_PUBLISHED:
        alts = "".join(f'\n  <link rel="alternate" hreflang="{c}" href="{ia.lang_abs(old, c)}">' for c in ("en", "es", "pt-BR"))
        alts += f'\n  <link rel="alternate" hreflang="x-default" href="{en}">'
        doc = doc.replace(f'<link rel="canonical" href="{url}">', f'<link rel="canonical" href="{url}">{alts}', 1)
    else:
        doc = doc.replace('<link rel="canonical"', '<meta name="robots" content="noindex, follow">\n  <link rel="canonical"', 1)
    return doc


def build_all(write_lang):
    import yacht_tpl
    olds = available()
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
    finally:
        ia.I18N_CONTEXT = False
        ia.WA.clear(); ia.WA.update(saved_wa)
