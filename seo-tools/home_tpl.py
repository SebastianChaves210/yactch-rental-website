# -*- coding: utf-8 -*-
"""Homepage sections below the hero (rebuild 2026-12, phase 4).

The hero (video, headline, buttons) is rendered by chrome.home_hero() and is not touched here.
Everything in this file sits between the myc-home-body markers in index.html and is re-rendered by
ia_migrate.patch_index. Text is existing site copy or owner-confirmed fact; nothing is invented.
"""
import json
from pathlib import Path

import ia
import chrome
import photos as PH
from ia import FLEET, FLEET_BY_OLD, PAGES, INSTAGRAM
from chrome import T, esc, lurl, money, rate, ycard, ICON_CHEV_R, ICON_ARROW_L, ICON_ARROW_R, ICON_SEARCH, ICON_IG

START, END = "<!-- myc-home-body START -->", "<!-- myc-home-body END -->"
TAIL_START, TAIL_END = "<!-- myc-home-tail START -->", "<!-- myc-home-tail END -->"

HOME = json.loads((Path(__file__).parent / "i18n" / "home.en.json").read_text(encoding="utf-8"))
HOME_I18N = {"en": HOME}
for _code in ("es", "pt-BR"):
    _f = Path(__file__).parent / "i18n" / f"home.{_code}.json"
    if _f.exists():
        HOME_I18N[_code] = json.loads(_f.read_text(encoding="utf-8"))

SHOWCASE = ("empire", "aicon", "azimut-lchaim", "flybridge")
EXPERIENCE_ROW = [s for s, _, _ in ia.EXPERIENCES]
SECOND_ROW = [s for s, _ in ia.EVENTS] + ["boat-rental-miami", "services", "yacht", "miami-yacht-rental-prices", "azimut"]
INSTA = ["photos/azimut-lchaim-65/2.jpg", "photos/empire-85/empire85-02.jpg", "photos/anvera-62/anveras-41.jpg",
         "photos/50-isabella/isabella50-02.jpg", "photos/aicon-75/aicon75-03.jpg"]


def photo_card(old, lang, label, name, sizes="(max-width: 640px) 70vw, (max-width: 1119px) 40vw, 300px"):
    """4:5 photo card: small label and a serif name on a bottom gradient. The whole card is the link."""
    if old in FLEET_BY_OLD:
        hero, _, focus = chrome.yacht_photos(old)
        src, alt = hero["src"], chrome.alt_for(hero, lang)
    else:
        src, focus = chrome.page_photo(old)
        alt = chrome.photo_alt(src)
    pic = PH.picture(src, "portrait", alt, sizes=sizes, focus=focus)
    return (f'<a class="myc-pc" href="{lurl(old, lang)}">{pic}<span class="myc-pc-txt"><span class="myc-pc-l">{label}</span>'
            f'<span class="myc-pc-n">{name}</span></span></a>')


def carousel(items, cls=""):
    cells = "\n".join(f'<div class="myc-car-item">{x}</div>' for x in items)
    return f'<div class="myc-car {cls}" data-carousel><div class="myc-car-track">\n{cells}\n</div></div>'


def arrows(t):
    return (f'<div class="myc-car-nav"><button type="button" class="myc-car-arrow" data-car-prev aria-label="{t["prev"]}">{ICON_ARROW_L}</button>'
            f'<button type="button" class="myc-car-arrow" data-car-next aria-label="{t["next"]}">{ICON_ARROW_R}</button></div>')


def body(lang="en"):
    t = T[lang]
    h = HOME_I18N.get(lang, HOME)
    # ---- 4.1 search bar
    occ = "".join(f'<option value="{s}">{esc(chrome.EXP_LABELS[lang].get(s, PAGES[s]["label"]))}</option>' for s in EXPERIENCE_ROW)
    search = f"""<section class="myc-search" id="down" aria-label="{esc(h["search_aria"])}" data-track-location="search">
        <form class="myc-search-panel myc-form" action="{lurl("yacht", lang)}" method="get" data-search-form>
          <div class="myc-field"><select id="s-occasion" name="occasion"><option value="">{t["any"]}</option>{occ}</select><label for="s-occasion">{h["occasion"]}</label></div>
          <div class="myc-field"><select id="s-budget" name="budget"><option value="">{t["any"]}</option><option value="b1">{t["budget_b1"]}</option><option value="b2">{t["budget_b2"]}</option><option value="b3">{t["budget_b3"]}</option></select><label for="s-budget">{t["f_budget"]}</label></div>
          <button type="submit" class="myc-b myc-b-line" data-track-name="find_my_yacht">{ICON_SEARCH}{h["find"]}</button>
        </form>
      </section>"""
    # ---- 4.6 one sentence from the About page + About us
    about = f"""<section class="myc-sec myc-light myc-home-about">
        <div class="myc-wrap myc-home-about-inner" data-reveal>
          <p class="myc-eyebrow">{h["about_eyebrow"]}</p>
          <h2 class="myc-h2">{h["about_h"]}</h2>
          <a class="myc-b myc-b-line" href="{lurl("about", lang)}" data-track-name="home_about">{h["about_btn"]}{ICON_CHEV_R}</a>
        </div>
      </section>"""
    # ---- 4.2 showcase slider
    slides, thumbs = [], []
    for i, old in enumerate(SHOWCASE):
        b = FLEET_BY_OLD[old]
        hero, _, focus = chrome.yacht_photos(old)
        pic = PH.picture(hero["src"], "hero", chrome.alt_for(hero, lang), sizes="(max-width: 991px) 92vw, 75vw", focus=focus)
        slides.append(f"""<article class="myc-show-slide{" is-on" if i == 0 else ""}" data-slide aria-roledescription="slide" aria-label="{i + 1} / {len(SHOWCASE)}">
              <div class="myc-show-photo">{pic}<h3 class="myc-show-name">{esc(b["name"])}</h3></div>
              <div class="myc-show-row">
                <dl class="myc-show-facts">
                  <div><dt>{t["from_cap"]}</dt><dd>{money(rate(old, 4))} {t["per4_short"]}</dd></div>
                  <div><dt>{t["spec_length"]}</dt><dd>{t["ft"].format(n=b["length"])}</dd></div>
                  <div><dt>{t["spec_departs"]}</dt><dd>{t["departs_v"]}</dd></div>
                </dl>
                <a class="myc-b myc-b-gold" href="{lurl(old, lang)}" data-track-name="showcase_view_yacht">{t["view_yacht"]}{ICON_CHEV_R}</a>
              </div>
            </article>""")
        thumbs.append(f'<button type="button" class="myc-show-thumb{" is-on" if i == 0 else ""}" data-go="{i}" aria-label="{esc(b["name"])}">'
                      f'<img src="{PH.thumb(hero["src"], focus).replace("-144.webp", "-144.webp")}" width="120" height="80" alt="" role="presentation" loading="lazy" decoding="async"></button>')
    showcase = f"""<section class="myc-sec myc-dark myc-show" aria-labelledby="show-h" data-showcase>
        <div class="myc-wrap">
          <h2 class="myc-h2 myc-center" id="show-h" data-reveal>{h["show_h"]}</h2>
          <div class="myc-show-stage">
            <div class="myc-show-track">
{chr(10).join(slides)}
            </div>
          </div>
          <div class="myc-show-ctl">
            <p class="myc-show-count"><span data-cur>1</span><span class="myc-show-line"><i data-bar style="width:{100 // len(SHOWCASE)}%"></i></span><span>{len(SHOWCASE)}</span></p>
            {arrows(t)}
            <div class="myc-show-thumbs">{"".join(thumbs)}</div>
          </div>
        </div>
      </section>"""
    # ---- grid of all nine + large text link
    by_size = sorted(FLEET, key=lambda b: (-b["length"], -b["price"]))
    grid = f"""<section class="myc-sec myc-light myc-home-fleet" aria-labelledby="fleet-h">
        <div class="myc-wrap">
          <div data-reveal><p class="myc-eyebrow">{h["fleet_eyebrow"]}</p><h2 class="myc-h2" id="fleet-h">{h["fleet_h"]}</h2></div>
          <div class="myc-ygrid">
{chr(10).join(ycard(b, lang, "h3") for b in by_size)}
          </div>
          <hr class="myc-rule">
          <p class="myc-biglink"><a class="myc-tlink" href="{lurl("yacht", lang)}" data-track-name="home_view_all_yachts">{h["view_all"]}{ICON_CHEV_R}</a></p>
        </div>
      </section>"""
    # ---- 4.3 destinations carousel
    dest_cards = [photo_card(s, lang, h["dest_label"], esc(chrome.DEST_LABELS[lang][s])) for s, _, _ in ia.DESTINATIONS]
    dests = f"""<section class="myc-sec myc-dark myc-split" aria-labelledby="dest-h">
        <div class="myc-wrap myc-split-grid">
          <div class="myc-split-head" data-reveal>
            <p class="myc-eyebrow">{t["destinations"]}</p>
            <h2 class="myc-h2" id="dest-h">{h["dest_h"]}</h2>
            <p class="myc-split-p">{h["dest_p"]}</p>
            <a class="myc-b myc-b-line-dark" href="{lurl("destinations", lang)}" data-track-name="home_all_destinations">{t["all_dest"]}{ICON_CHEV_R}</a>
            {arrows(t)}
          </div>
          {carousel(dest_cards, "myc-car-3")}
        </div>
      </section>"""
    # ---- 4.4 lifestyle photo band, no text
    band_src = "photos/azimut-lchaim-65/60_AZI_WEB-13.jpg"
    band = f"""<section class="myc-photoband" aria-hidden="true">{PH.picture(band_src, "band", "", sizes="100vw", img_attrs=' role="presentation"')}</section>"""
    # ---- 4.5 why book with us
    why_src = "photos/azimut-lchaim-65/32.jpg"
    items = [(f"why{i + 1}", q, f"<p>{a}</p>", i == 0) for i, (q, a) in enumerate(h["why"])]
    import yacht_tpl
    why = f"""<section class="myc-sec myc-light myc-why" aria-labelledby="why-h">
        <div class="myc-wrap myc-why-grid">
          <div class="myc-why-photo" data-reveal>{PH.picture(why_src, "portrait", chrome.photo_alt(why_src), sizes="(max-width: 991px) 100vw, 520px", focus=(0.6, 0.5))}</div>
          <div class="myc-why-txt">
            <p class="myc-eyebrow">{h["why_eyebrow"]}</p>
            <h2 class="myc-h2" id="why-h">{h["why_h"]}</h2>
            {yacht_tpl.acc(items, cls="myc-acc-q", level="h3")}
            <p class="myc-why-cta">{chrome.lead_button("index", lang, cls="myc-b myc-b-line", name="home_why_specialist", label=t["specialist"], heading=t["lead_h"], context="Homepage")}</p>
          </div>
        </div>
      </section>"""
    # ---- 6.2 reviews (rendered only when data/reviews.json is verified)
    reviews = chrome.reviews_section(lang) if hasattr(chrome, "reviews_section") and chrome.reviews_live() else ""
    # ---- 4.7 explore: two rows of photo cards, every link of the old paragraphs kept
    exp_cards = [photo_card(s, lang, t["experiences"], esc(PAGES[s]["label"])) for s in EXPERIENCE_ROW]
    labels = h["second_row_labels"]
    second = [photo_card(s, lang, labels[s][0], labels[s][1]) for s in SECOND_ROW]
    explore = f"""<section class="myc-sec myc-explore" aria-labelledby="explore-h">
        <div class="myc-wrap">
          <div class="myc-car-head" data-reveal><h2 class="myc-h2" id="explore-h">{h["explore_h"]}</h2>{arrows(t)}</div>
          <p class="myc-explore-p">{h["explore_p1"]}</p>
          {carousel(exp_cards)}
        </div>
        <div class="myc-wrap myc-explore-2">
          <div class="myc-car-head"><p class="myc-explore-p">{h["explore_p2"]}</p>{arrows(t)}</div>
          {carousel(second)}
          <p class="myc-explore-p myc-explore-foot">{h["explore_p3"]}</p>
        </div>
      </section>"""
    # ---- 4.8 journal carousel
    j_cards = []
    for s, label in ia.GUIDES:
        src, focus = chrome.page_photo(s)
        j_cards.append(f'<a class="myc-jc" href="{lurl(s, lang)}"><span class="myc-jc-media">{PH.picture(src, "card", chrome.photo_alt(src), sizes="(max-width: 640px) 87vw, 420px", focus=focus)}</span>'
                       f'<span class="myc-jc-cat">{t["nav_journal"]}</span><span class="myc-jc-title">{esc(label)}</span></a>')
    journal = f"""<section class="myc-sec myc-light myc-journal" aria-labelledby="journal-h">
        <div class="myc-wrap">
          <p class="myc-ghost" aria-hidden="true">{t["nav_journal"]}</p>
          <div class="myc-car-head" data-reveal><div><p class="myc-eyebrow">{t["nav_journal"]}</p><h2 class="myc-h2" id="journal-h">{h["journal_h"]}</h2></div>{arrows(t)}</div>
          {carousel(j_cards, "myc-car-3")}
          <p class="myc-biglink"><a class="myc-tlink" href="{lurl("guides", lang)}" data-track-name="home_journal">{h["journal_all"]}{ICON_CHEV_R}</a></p>
        </div>
      </section>"""
    return "\n      ".join([START, search, about, showcase, grid, dests, band, why, reviews, explore, journal, END])


def tail(lang="en"):
    """After the FAQ: Instagram strip and newsletter."""
    t = T[lang]
    h = HOME_I18N.get(lang, HOME)
    tiles = "".join(f'<a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram: {esc(chrome.photo_alt(s))}">'
                    f'{PH.picture(s, "square", chrome.photo_alt(s), sizes="(max-width: 767px) 50vw, 20vw")}</a>' for s in INSTA)
    insta = f"""<section class="myc-insta" aria-labelledby="insta-h" data-track-location="instagram">
        <div class="myc-wrap myc-insta-head"><h2 class="myc-h3" id="insta-h">{h["insta_h"]}</h2><a class="myc-tlink" href="{INSTAGRAM}" target="_blank" rel="noopener">{ICON_IG}@miamiyachtcollective</a></div>
        <div class="myc-insta-grid">{tiles}</div>
      </section>"""
    return "\n      ".join([TAIL_START, insta, chrome.newsletter(lang), TAIL_END])
