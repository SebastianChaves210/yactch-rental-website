# -*- coding: utf-8 -*-
"""Migrate the flat Webflow-era pages to the 2026-10 information architecture.

    python3 seo-tools/ia_migrate.py            # dry run: report what would change
    python3 seo-tools/ia_migrate.py --write    # move pages, swap chrome, rewrite links, write vercel.json/robots/llms

Idempotent: a page that has already been migrated (new chrome present) is only re-linked.
Pages that are rebuilt from scratch (yacht pages, hubs, legal, FAQ, 404, book) are produced by
build_site.py; this script only removes their legacy source files once the new file exists.
"""
import html as H
import json, re, subprocess, sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import ia
from ia import PAGES, FLEET, SITE, REPO, rewrite_links, wa_for, og_card
import chrome
from occasions import SLUGS as OCCASION_SLUGS

FLEET_BY_NAME = {b["name"]: b for b in FLEET}

WRITE = "--write" in sys.argv


# Experiences hub lastmod was bumped on 2026-12-07 for a Search Console recrawl
# without a content edit. A later commit that touches the file still wins.
EXPERIENCES_LASTMOD_FLOOR = "2026-12-07"


def page_lastmod(old):
    """Sitemap lastmod from the last commit that touched the page file.

    A page with uncommitted edits uses today's date so the value matches the
    commit that is about to land. Git history is the source, not a fixed stamp.
    """
    rel = PAGES[old]["file"]
    status = subprocess.run(["git", "status", "--porcelain", "--", rel], cwd=REPO, capture_output=True, text=True)
    if status.stdout.strip():
        day = date.today().isoformat()
    else:
        log = subprocess.run(["git", "log", "-1", "--format=%cs", "--", rel], cwd=REPO, capture_output=True, text=True)
        day = (log.stdout or "").strip() or date.today().isoformat()
    if old == "services":
        day = max(day, EXPERIENCES_LASTMOD_FLOOR)
    return day

# pages that build_site.py rebuilds entirely (legacy file is removed, not transformed)
REBUILT = {"yacht", "booking", "404"} | {b["old"] for b in FLEET} | set(OCCASION_SLUGS)
# pages build_site.py renders from the rebuilt (2026-12) templates; ia_migrate leaves them alone.
# Every other generated page carries hand edits made after its last build, so only its chrome is refreshed.
REBUILT_NOW = {"yacht"} | {b["old"] for b in FLEET}
# generated pages with no legacy source
NEW = {k for k, p in PAGES.items() if p["new"]}
# legacy files left untouched (template artifacts, redirected away)
LEAVE = {"401", "search", "logo-preview"}

HEADER_RE = re.compile(r'\s*<div data-animation="default" class="header-section w-nav".*?</div>\s*</div>\s*</div>\s*</div>\s*(?=<div class="main-wrapper">)', re.S)
FOOTER_RE = re.compile(r'<section[^>]*class="footer-section">.*?</section>\s*', re.S)
STICKY_RE = re.compile(r'<div class="myc-sticky-cta"[^>]*>.*?</div>\s*', re.S)
MODAL_RE = re.compile(r'<div class="modal-backdrop" id="modalBackdrop".*?</script>\s*', re.S)
CURSOR_RE = re.compile(r'\s*<section class="cursor-secition">.*?</section>', re.S)
WEBFLOW_RE = re.compile(r'\s*<script src="https://d3e54v103j8qbb\.cloudfront\.net/js/jquery[^>]*></script>\s*<script src="/?js/webflow\.js" type="text/javascript"></script>', re.S)
TRACK_RE = re.compile(r'<script src="/?js/tracking\.js"></script>')
NEW_HEADER_RE = re.compile(r'<a class="myc-skip".*?</header>', re.S)
NEW_FOOTER_RE = re.compile(r'<footer class="myc-footer".*?</footer>', re.S)
CARDS_RE = re.compile(r'<div class="myc-cards[^"]*">\n(?:<article class="myc-(?:card|yc)".*?</article>\n)+</div>', re.S)
WEBFLOW_SYNC_RE = re.compile(r'<script src="(https://d3e54v103j8qbb\.cloudfront\.net/js/jquery[^"]*|/js/webflow\.js)"')
REVIEWS_RE = re.compile(r'[ \t]*<section class="myc-reviews".*?</section>\n', re.S)
LEAD_RE = re.compile(r'[ \t]*<section class="myc-section myc-section-ivory myc-lead-section".*?</section>\n', re.S)


def apply_public_email(s):
    """Keep published mailto links and schema email fields on ia.EMAIL."""
    email = ia.EMAIL
    s = re.sub(r'("email"\s*:\s*")[^"]*(")', lambda m: m.group(1) + email + m.group(2), s)
    s = re.sub(r'mailto:[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+', 'mailto:' + email, s)
    s = re.sub(r'>[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+<', '>' + email + '<', s)
    return s


def refresh_cards(s, lang):
    """Re-render every fleet-card block from chrome.card() so label/price/photo edits propagate to migrated pages."""
    def rerender(m):
        arts = re.findall(r'<article class="myc-(?:card|yc)".*?</article>', m.group(0), re.S)
        olds = []
        for a in arts:
            slug = re.search(r'href="/yachts/([a-z0-9-]+)"', a)
            if not slug or slug.group(1) not in ia.FLEET_BY_SLUG:
                return m.group(0)
            olds.append(ia.FLEET_BY_SLUG[slug.group(1)]["old"])
        return chrome.cards(olds, lang) if olds else m.group(0)
    return CARDS_RE.sub(rerender, s)


LENIS_CDN = "https://unpkg.com/@studio-freight/lenis@1.0.42/dist/lenis.min.js"
LENIS_LOCAL = "/js/lenis.min.js"
JQUERY_CDN = "https://d3e54v103j8qbb.cloudfront.net/js/jquery-3.5.1.min.dc5e7f18c8.js?site=69ae24c3024e541e58b603ce"
JQUERY_LOCAL = "/js/jquery-3.5.1.min.js"  # same file, same integrity hash, hosted locally (phase 8)
EXTRAS_RE = re.compile(re.escape(chrome.EXTRAS_START) + r".*?" + re.escape(chrome.EXTRAS_END), re.S)


def apply_extras(s, old, lang):
    """Lead pop-up + floating WhatsApp button, between the myc-extras markers, right before tracking.js."""
    block = chrome.extras(old, lang)
    if chrome.EXTRAS_START in s:
        return EXTRAS_RE.sub(lambda m: block, s, count=1)
    assert TRACK_RE.search(s), f"{old}: tracking.js tag not found"
    return TRACK_RE.sub(lambda m: block + "\n" + m.group(0), s, count=1)


HERO_RE = re.compile(r'<section class="(myc-hero|myc-yhero)">\s*<div class="[^"]*">(.*?)</div>\s*</section>', re.S)
_SIZE = {"yacht": "listing", "services": "listing", "destinations": "listing", "events": "listing", "guides": "listing"}


def convert_hero(old, s, lang):
    """Navy text hero (.myc-hero / .myc-yhero) -> shared photo hero (rebuild 1.5). Idempotent: runs once.

    The H1, the intro paragraph and the fact tiles are carried over unchanged. The breadcrumb is re-rendered
    from the page registry. The old "Check availability" button becomes the page's own pop-up button.
    """
    if old in {b["old"] for b in FLEET} or old == "yacht":
        return s
    m = HERO_RE.search(s)
    if not m:
        return s
    inner = m.group(2)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", inner, re.S)
    if not h1:
        return s
    lede = re.search(r'<p class="myc-lede">(.*?)</p>', inner, re.S)
    kicker = re.search(r'<span class="myc-kicker"[^>]*>(.*?)</span>', inner, re.S)
    facts = re.findall(r'<div class="myc-fact"><div class="k">(.*?)</div><div class="v">(.*?)</div></div>', inner, re.S)
    facts += re.findall(r'<li><span class="k">(.*?)</span><span class="v">(.*?)</span></li>', inner, re.S)
    had_button = "data-modal" in inner or PAGES[old]["section"] in ("experiences", "destinations", "events")
    section = PAGES[old]["section"]
    actions = ""
    if had_button or old in ("booking", "faq", "add-ons"):
        actions = chrome.lead_button(old, lang, name="hero_" + old)
        if section in ("experiences", "events", "destinations") and old not in ("services", "destinations", "events") and 'id="faq"' in s:
            actions += f'<a class="myc-tlink" href="#faq">{chrome.CTA["common_questions"][lang]}</a>'
    src, focus = chrome.page_photo(old)
    hero = chrome.photo_hero(old, lang, size=_SIZE.get(old, "page"), h1=h1.group(1).strip(),
                             lede=lede.group(1).strip() if lede else "", eyebrow=kicker.group(1).strip() if kicker else "",
                             facts=facts, actions=actions, alt=chrome.photo_alt(src))
    return s[:m.start()] + hero + s[m.end():]


def tag_faq(s):
    """Give the page's FAQ heading id="faq" so the hero's "Common questions" link has a target."""
    if 'id="faq"' in s:
        return s
    return re.sub(r"<h2>((?:Frequently asked questions|Preguntas frecuentes|Perguntas frequentes)[^<]*)</h2>", r'<h2 id="faq">\1</h2>', s, count=1)


def facts_2026_12(old, s):
    """Owner instructions of 2026-12-13, applied to pages that are not rebuilt from data. Idempotent.

    Jet skis are $200 (every "$150" on the site was the jet ski price). No guests field on any form.
    No em or en dashes in the share-card alt text. No arrows typed as characters.
    """
    s = s.replace("$150", "$200")
    s = re.sub(r'\s*<div><label for="[a-z]-guests">Guests</label><input[^>]*name="guests"[^>]*></div>', "", s)
    s = s.replace(" for {guests} guests.", ".").replace(" for {guests} guests,", ",")
    s = re.sub(r'(<meta (?:property="og:image:alt"|name="twitter:image:alt") content="[^"]*?) (?:—|–|&mdash;|&ndash;) ', r"\1 | ", s)
    s = s.replace(' <span aria-hidden="true">&rarr;</span>', "").replace('<span aria-hidden="true">&rarr;</span>', "")
    s = s.replace(" &rarr;</a>", "</a>")
    # dashes in visible copy: the same wording the generator already uses
    for a_, b_ in (("phone &mdash; most charters", "phone: most charters"), ("budget &mdash; no platforms", "budget: no platforms"),
                   ("dock &mdash; about 10 minutes from Brickell and 15 from Miami Beach &mdash; and", "dock, about 10 minutes from Brickell and 15 from Miami Beach, and"),
                   ("group size &mdash; most charters", "group size: most charters"), ("Open 24/7 — call", "Open 24/7: call"),
                   ("WhatsApp — tell us", "WhatsApp: tell us"), ("</strong> &mdash; no third-party", "</strong>, no third-party"),
                   ("668 NW N River Dr &mdash; 10 minutes", "668 NW N River Dr, 10 minutes"),
                   ("DRAFT &ndash; owner", "DRAFT: owner"), (" — $", ", $"), (" , $", ", $")):
        s = s.replace(a_, b_)
    return s


def refresh_chrome(old, s):
    """Shared chrome only: header, footer, sticky bar, booking modal, pop-up, local Lenis. No content or <head> edits.

    Used for generated pages that carry hand edits (so they are not rebuilt) and for the photoshoot page.
    """
    lang = lang_of(s)
    s = NEW_HEADER_RE.sub(lambda m: chrome.header(old, lang), s, count=1)
    s = NEW_FOOTER_RE.sub(lambda m: chrome.footer(old, lang), s, count=1)
    if 'myc-sticky-yacht' not in s:
        s = STICKY_RE.sub(lambda m: chrome.sticky(old, lang, None) + "\n", s, count=1)
    s = MODAL_RE.sub(lambda m: chrome.modal(old, lang) + "\n", s, count=1)
    s = apply_extras(s, old, lang)
    s = s.replace(LENIS_CDN, LENIS_LOCAL).replace(JQUERY_CDN, JQUERY_LOCAL)
    if old not in chrome.SAME_AS_SKIP:
        s = convert_hero(old, tag_faq(s), lang)
        s = facts_2026_12(old, refresh_cards(s, lang))
        import phase5
        s = phase5.apply(old, s, lang)
    if not chrome.reviews_live():
        s = REVIEWS_RE.sub("", s)
    return s


def sh(*cmd):
    return subprocess.run(cmd, cwd=REPO, check=True, capture_output=True, text=True).stdout


def git_mv(src, dst):
    Path(REPO / dst).parent.mkdir(parents=True, exist_ok=True)
    sh("git", "mv", "-f", src, dst)


def lang_of(s):
    m = re.search(r'<html[^>]*lang="([^"]+)"', s)
    return m.group(1) if m else "en"


def needs_webflow(s):
    """Keep jQuery/webflow.js only where Webflow interactions or components are used."""
    return bool(re.search(r'opacity:0|w-slider|w-tabs|w-dropdown|w-lightbox|w-background-video|w-form', s))


def strip_hub_crumb(s, old):
    """Pages that moved from Experiences to Destinations/Events get a new breadcrumb + BreadcrumbList."""
    p = PAGES[old]
    if p["section"] not in ("destinations", "events"):
        return s
    trail = ia.section_crumb(old)
    hub_label, hub_url = trail[1]
    s = re.sub(r'(<div class="myc-breadcrumb">.*?)<a href="/experiences">Experiences</a>', lambda m: m.group(1) + f'<a href="{hub_url}">{hub_label}</a>', s, count=1, flags=re.S)
    s = s.replace('"name": "Experiences",\n   "item": "https://miamiyachtcollective.com/experiences"', f'"name": "{hub_label}",\n   "item": "{SITE}{hub_url}"')
    return s


def transform(old, s):
    """Apply the new chrome + final URLs to a legacy page. Returns the new document."""
    # Film register. Leave the published page byte-for-byte, including its JSON-LD.
    if old in chrome.SAME_AS_SKIP:
        return refresh_chrome(old, s)
    lang = lang_of(s)
    yacht = ia.FLEET_BY_OLD.get(old)
    already = 'class="myc-header"' in s
    s = rewrite_links(s)
    # --- head: canonical, og:url, share card
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{ia.abs_url(old)}">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{ia.abs_url(old)}">', s, count=1)
    if old in ia.DESCRIPTIONS:
        d = ia.DESCRIPTIONS[old].replace("&", "&amp;").replace('"', "&quot;")
        s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{d}">', s, count=1)
        s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{d}">', s, count=1)
        s = re.sub(r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{d}">', s, count=1)
    # --- chrome
    if not already:
        assert HEADER_RE.search(s), f"{old}: header not found"
        s = HEADER_RE.sub("\n    " + chrome.header(old, lang) + "\n    ", s, count=1)
        # main wrapper -> <main>
        assert '<div class="main-wrapper">' in s, f"{old}: main-wrapper missing"
        s = s.replace('<div class="main-wrapper">', '<main id="main" class="main-wrapper">', 1)
        m = FOOTER_RE.search(s)
        assert m, f"{old}: footer not found"
        before = s[:m.start()]
        close = before.rfind("</div>")
        before = before[:close] + "</main>" + before[close + 6:]
        s = before + chrome.footer(old, lang) + "\n  " + s[m.end():]
        s = STICKY_RE.sub(chrome.sticky(old, lang, yacht) + "\n", s, count=1)
        s = MODAL_RE.sub(chrome.modal(old, lang) + "\n", s, count=1)
        if not needs_webflow(s):
            s = WEBFLOW_RE.sub("", s)
            s = CURSOR_RE.sub("", s)
        s = TRACK_RE.sub('<script src="/js/tracking.js"></script>\n<script defer src="/js/myc-site.js"></script>', s, count=1)
    else:
        # already migrated: refresh the shared chrome so header/footer edits propagate
        s = NEW_HEADER_RE.sub(lambda m: chrome.header(old, lang), s, count=1)
        s = NEW_FOOTER_RE.sub(lambda m: chrome.footer(old, lang), s, count=1)
        s = STICKY_RE.sub(chrome.sticky(old, lang, yacht) + "\n", s, count=1)
        s = MODAL_RE.sub(chrome.modal(old, lang) + "\n", s, count=1)
    s = apply_extras(s, old, lang)
    s = s.replace(LENIS_CDN, LENIS_LOCAL).replace(JQUERY_CDN, JQUERY_LOCAL)
    # --- decorative images: alt="" needs role="presentation"
    s = re.sub(r'<img(?![^>]*role=)([^>]*?)alt=""', r'<img\1alt="" role="presentation"', s)
    # --- modal triggers never point at "#": give them the WhatsApp URL as the no-JS fallback
    wa = wa_for(old)
    s = re.sub(r'<a([^>]*?)href="#"([^>]*?)data-modal', lambda m: f'<a{m.group(1)}href="{wa}"{m.group(2)}data-modal', s)
    s = re.sub(r'<a([^>]*?)data-modal([^>]*?)href="#"', lambda m: f'<a{m.group(1)}data-modal{m.group(2)}href="{wa}"', s)
    # --- site-wide Organization (+ LocalBusiness unless the page already defines it, + WebSite on the home page)
    # The photoshoot page keeps its published JSON-LD. Do not stamp MAPS_CID onto it.
    if "/#organization" not in s and old not in chrome.SAME_AS_SKIP:
        defines_business = '"streetAddress"' in s
        s = s.replace("</head>", chrome.org_jsonld(include_business=not defines_business, website=(old == "index")) + "\n</head>", 1)
    s = strip_hub_crumb(s, old)
    if old != "index" and '"BreadcrumbList"' not in s:
        s = s.replace("</head>", chrome.breadcrumb_jsonld(ia.section_crumb(old)) + "\n</head>", 1)
    if old in PATCHES:
        s = PATCHES[old](s)
    if PAGES[old]["section"] in ("experiences", "destinations", "events") or old in ("boat-rental-miami",):
        s = patch_landing(old, s)
    if PAGES[old]["section"] == "guides" and old != "guides":
        s = patch_guide(old, s)
    s = refresh_cards(s, lang)
    s = convert_hero(old, tag_faq(s), lang)
    s = facts_2026_12(old, s)
    import phase5
    s = phase5.apply(old, s, lang)
    # jQuery / webflow.js are only needed after parse: defer them (they keep their relative order)
    s = WEBFLOW_SYNC_RE.sub(r'<script defer src="\1"', s)
    s = apply_public_email(s)
    return s


# ---------------------------------------------------------------- page-specific patches (idempotent)
STEPS_HTML = """<div class="myc-steps">
  <div class="myc-step"><div class="num">Step 1</div><h3>Call or WhatsApp</h3><p>Tell us your date, group size and the occasion. We answer 24/7 and check live availability while you&rsquo;re on the line.</p></div>
  <div class="myc-step"><div class="num">Step 2</div><h3>We match the yacht</h3><p>We recommend the right boat from our 9-vessel fleet for your group and budget: no platforms, no broker markup.</p></div>
  <div class="myc-step"><div class="num">Step 3</div><h3>Step aboard</h3><p>Meet us at our Miami River dock, about 10 minutes from Brickell and 15 from Miami Beach, and your captain takes it from there.</p></div>
</div>"""


def patch_index(s):
    # Homepage hero (2026-12-14): re-rendered from chrome.home_hero between its markers on every run
    s = re.sub(r'(<!-- myc-home-hero START -->\n        ).*?(\n        <!-- myc-home-hero END -->)',
               lambda m: m.group(1) + chrome.home_hero("index", "en") + m.group(2), s, count=1, flags=re.S)
    # Rebuild 2026-12, phase 4: everything between the hero and the FAQ, and after the FAQ, comes from home_tpl.
    import home_tpl
    if home_tpl.START in s:
        s = re.sub(re.escape(home_tpl.START) + r".*?" + re.escape(home_tpl.END), lambda m: home_tpl.body("en"), s, count=1, flags=re.S)
        s = re.sub(re.escape(home_tpl.TAIL_START) + r".*?" + re.escape(home_tpl.TAIL_END), lambda m: home_tpl.tail("en"), s, count=1, flags=re.S)
    else:
        a0 = s.index('<section id="down"'); a1 = s.index('<section class="home-faq-section">')
        s = s[:a0] + home_tpl.body("en") + "\n      " + s[a1:]
        b0 = s.index('<section data-w-id="09ed3c19-8373-53d0-791a-061f467a2836" class="marquee-section">'); b1 = s.index("</main>")
        s = s[:b0] + home_tpl.tail("en") + "\n    " + s[b1:]
    if 'href="/destinations"' not in s:
        s = s.replace('<h2>Explore the Fleet &amp; Experiences</h2>',
                      '<h2>Explore the Fleet &amp; Experiences</h2>\n          <p>Choose by place on the <a href="/destinations">destinations</a> pages, the sandbar, Star Island, Miami Beach, South Beach and Brickell, or by date on the <a href="/events">Miami event weeks</a> pages. Questions first? The <a href="/faq">FAQ</a> answers the ones we hear most, and <a href="/book">booking</a> takes one message.</p>', 1)
    if "TODO(owner): reviews" not in s:
        s = s.replace('<section class="testimonial-section">', '<!-- TODO(owner): reviews: the testimonials below predate this rebuild; confirm they are real guests, or replace with Google reviews / a Google Business Profile link. Never fabricate reviews or ratings. -->\n      <section class="testimonial-section">', 1)
    # Google reviews (verbatim, from chrome.REVIEWS) right after the fleet grid; re-rendered on every run
    # Hidden (not rendered at all) until seo-tools/data/reviews.json is marked verified.
    s = REVIEWS_RE.sub("", s)
    if chrome.reviews_live():
        block = "      " + chrome.reviews_block().replace("\n", "\n      ") + "\n"
        s = s.replace('      <section class="home-explore-section">', block + '      <section class="home-explore-section">', 1)
    return s


def patch_services(s):
    if 'class="myc-cards' not in s:
        s = s.replace('<h2>Sandbar &amp; Stiltsville day trips</h2>',
                      '<h2>Choose by destination</h2>\n<p>Prefer to pick the place first? The <a href="/destinations">destinations</a> pages cover the <a href="/destinations/sandbar-yacht-charter-miami">sandbar</a>, <a href="/destinations/star-island-boat-tour-miami">Star Island</a>, and the easiest way to the dock from <a href="/destinations/yacht-rental-miami-beach">Miami Beach</a>, <a href="/destinations/south-beach-yacht-rental">South Beach</a> and <a href="/destinations/yacht-rental-brickell">Brickell</a>.</p>\n\n<h2>The yachts groups book most</h2>\n' + chrome.cards(["isabella", "azimut-lchaim", "empire", "azimut"]) + '\n<p style="margin-top:16px">Compare all nine on the <a href="/yachts">fleet page</a> or the <a href="/prices">price guide</a>.</p>\n\n<h2>Sandbar &amp; Stiltsville day trips</h2>', 1)
    events_p = ('<h2 id="events">Miami events on a yacht</h2>\n'
                '<p>The big weeks on the Miami calendar are the best weeks to be on the water. Art Basel, spring break and Grand Prix weekend use our regular prices. New Year\'s Eve and New Year\'s Day are priced separately. Each page below has the dates and how a 4-hour charter fits around them, or see <a href="/events">all event weeks</a>.</p>')
    s = s.replace('<h2 id="events">Miami events on a yacht</h2>\n<p>The big weeks on the Miami calendar are the best weeks to be on the water, and we charge the same prices every week of the year. Each page below has the dates and how a 4-hour charter fits around them.</p>', events_p, 1)
    s = s.replace('<h2 id="events">Miami events on a yacht</h2>\n<p>The big weeks on the Miami calendar are the best weeks to be on the water, and we charge the same prices every week of the year. Each page below has the dates and how a 4-hour charter fits around them, or see <a href="/events">all event weeks</a>.</p>', events_p, 1)
    return s


def patch_guides_hub(s):
    if '"@type": "ItemList"' not in s:
        items = [(PAGES[g]["label"], ia.abs_url(g)) for g, _ in ia.GUIDES]
        s = s.replace("</head>", chrome.jsonld({"@context": "https://schema.org", "@type": "ItemList", "name": "Miami yacht charter guides",
                                               "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": u} for i, (n, u) in enumerate(items)]}) + "\n</head>", 1)
    return s


def patch_about(s):
    if "How booking works" not in s:
        block = ('      <section class="myc-section myc-on-light" id="how-booking-works">\n        <div class="myc-wrap myc-prose" style="max-width:980px">\n'
                 '          <h2>How booking works</h2>\n          ' + STEPS_HTML + '\n'
                 '          <p>Every charter is 4 hours with a licensed captain and crew, the prices are the same on every regular date of the year, and we book in English and Spanish. See the <a href="/faq">FAQ</a> for the rest.</p>\n'
                 '          <!-- TODO(owner): team and story section: names, roles, years on the water, a photo of the crew. Nothing is published here until supplied. -->\n'
                 '        </div>\n      </section>\n')
        s = s.replace('      <section class="about-feature-photo-section"', block + '      <section class="about-feature-photo-section"', 1)
    return s


def _retag(s, old_tag, cls, new_tag):
    """<h4 class="cls" ...>text</h4> -> <new_tag class="cls" ...>text</new_tag> (same class, so the CSS look is unchanged)."""
    return re.sub(r'<%s(\s[^>]*class="%s[^"]*"[^>]*)>(.*?)</%s>' % (old_tag, cls, old_tag), r'<%s\1>\2</%s>' % (new_tag, new_tag), s, flags=re.S)


def _demote_hidden(s, section_class):
    """Headings inside a hidden legacy section become <p> so they no longer break the outline."""
    m = re.search(r'<section[^>]*class="%s"[^>]*hidden.*?</section>\s*</section>|<section[^>]*class="%s"[^>]*hidden.*?</section>' % (section_class, section_class), s, re.S)
    if not m:
        return s
    blk = re.sub(r'<h[1-6](\s|>)', r'<p\1', m.group(0))
    blk = re.sub(r'</h[1-6]>', '</p>', blk)
    return s[:m.start()] + blk + s[m.end():]


def patch_index_headings(s):
    s = _retag(s, "h3", "home-about-title", "h2")
    s = _retag(s, "h4", "home-fleet-title", "div")
    s = _retag(s, "h4", "home-benefits-card-title", "h3")
    s = _retag(s, "h4", "testimonial-subtitle", "h3")
    s = _retag(s, "h5", "testimonial-author-name", "p")
    s = _retag(s, "h5", "overview-text", "p")
    return patch_index(s)


def patch_about_headings(s):
    s = _demote_hidden(s, "about-legacy-content")
    s = _demote_hidden(s, "about-wrapper-section")
    return patch_about(s)


CONTACT_TPL = "Hi! I'm {name}. I'd like to book a private yacht in Miami on {date} . You can reach me at {contact}."


def contact_lead_section():
    return ('      <section class="myc-section myc-section-ivory myc-lead-section" id="request" aria-labelledby="myc-lead-h">\n'
            '        <div class="myc-wrap">\n'
            '          <div class="myc-lead">\n'
            '            <h2 id="myc-lead-h">Send us your date</h2>\n'
            '            <p class="myc-lead-p">Four details and we reply by WhatsApp or phone, usually in minutes, with the yachts available for your group.</p>\n'
            '            ' + chrome.lead_form("contact", prefix="c", page="Contact", template=CONTACT_TPL).replace("\n", "\n            ") + '\n'
            '          </div>\n'
            '        </div>\n'
            '      </section>\n')


def patch_contact(s):
    s = _demote_hidden(s, "contact-details-section-legacy")
    s = re.sub(r'<h5(\s[^>]*)?>(Easy to reach|When you book|On the day)</h5>', lambda m: f'<h3{m.group(1) or ""}>{m.group(2)}</h3>', s)  # inline styles keep the look
    # lead-capture form between the phone display and the (hidden) legacy details; re-rendered on every run
    s = LEAD_RE.sub("", s)
    s = s.replace('      <section class="contact-details-section-legacy"', contact_lead_section() + '      <section class="contact-details-section-legacy"', 1)
    return s


def patch_prices(s):
    """Keep the /prices ItemList on the three published offers. The visible fleet table is separate."""
    block = chrome.jsonld(ia.published_offer_itemlist())

    def repl(m):
        if '"@type": "ItemList"' in m.group(0) or '"@type":"ItemList"' in m.group(0):
            return block
        return m.group(0)

    return re.sub(r'<script type="application/ld\+json">.*?</script>', repl, s, flags=re.S)


PATCHES = {"index": patch_index_headings, "services": patch_services, "guides": patch_guides_hub, "about": patch_about_headings, "contact": patch_contact,
           "miami-yacht-rental-prices": patch_prices}

GUIDE_FOR = {"destinations": "miami-sandbar-guide", "events": "best-time-yacht-charter-miami", "celebrations": "what-to-bring-yacht-charter-miami",
             "romance": "best-time-yacht-charter-miami", "groups": "what-to-bring-yacht-charter-miami", "days": "boating-license-miami-boat-rental"}
GUIDE_LABEL = {"miami-sandbar-guide": "The Miami sandbar guide", "best-time-yacht-charter-miami": "Best time for a Miami yacht charter",
               "what-to-bring-yacht-charter-miami": "What to bring on a yacht charter", "boating-license-miami-boat-rental": "Do you need a boating license?"}
EXP_DEFAULT = ["private-sunset-cruise-miami", "yacht-party-miami", "birthday-yacht-party-miami", "sandbar-yacht-charter-miami"]
EXP_LABEL = {"private-sunset-cruise-miami": "Private sunset cruise", "yacht-party-miami": "Yacht parties", "birthday-yacht-party-miami": "Birthday yacht parties",
             "sandbar-yacht-charter-miami": "Sandbar charter"}
RELATED_RE = re.compile(r'(<div class="myc-related"><h2>[^<]*</h2><ul>)(.*?)(</ul></div>)', re.S)


def _related_links(block):
    return re.findall(r'href="([^"]+)"', block)


def patch_landing(old, s):
    p = PAGES[old]
    if p["lang"] != "en":
        return s
    # recommended yachts: cards for the first three boats of the page's own table
    if 'class="myc-cards' not in s and old != "new-years-eve-yacht-miami":  # NYE prices differ from the card prices
        m = re.search(r'<div class="myc-table-wrap"><table class="myc-table">.*?</table></div>', s, re.S)
        if m:
            slugs = re.findall(r'href="/yachts/([a-z0-9-]+)"', m.group(0))
            olds = [ia.FLEET_BY_SLUG[x]["old"] for x in slugs if x in ia.FLEET_BY_SLUG][:3]
            if olds:
                s = s[:m.end()] + "\n" + chrome.cards(olds) + s[m.end():]
    # related block: >= 2 experiences + 1 guide
    m = RELATED_RE.search(s)
    if m:
        links = _related_links(m.group(2))
        exp = [l for l in links if l.startswith("/experiences/") or l.startswith("/destinations/")]
        guides = [l for l in links if l.startswith("/guides/")]
        add = ""
        need = 2 - len(exp)
        for e in EXP_DEFAULT:
            if need <= 0:
                break
            u = ia.url_of(e)
            if u in links or e == old:
                continue
            add += f'<li><a href="{u}">{EXP_LABEL[e]}</a></li>'
            need -= 1
        if not guides:
            g = GUIDE_FOR.get(p["section"] if p["section"] != "experiences" else (p["group"] or "days"), "what-to-bring-yacht-charter-miami")
            add += f'<li><a href="{ia.url_of(g)}">{GUIDE_LABEL[g]}</a></li>'
        if add:
            s = s[:m.start(3)] + add + s[m.start(3):]
    return s


def patch_guide(old, s):
    """Every guide links to at least 2 yachts and 2 experiences with descriptive anchors."""
    if old == "miami-sandbar-guide" and "/destinations/haulover-sandbar-boat-party-miami" not in s:
        s = s.replace(
            "<h2>Haulover Sandbar</h2>\n",
            "<h2>Haulover Sandbar</h2>\n"
            '<p>To book a boat for this spot, see the <a href="/destinations/haulover-sandbar-boat-party-miami">Haulover sandbar boat party</a>. The charter still boards at the Miami River dock, not at Haulover Park.</p>\n',
            1,
        )
    m = RELATED_RE.search(s)
    if not m:
        return s
    links = _related_links(m.group(2))
    body_links = re.findall(r'href="(/yachts/[a-z0-9-]+|/experiences/[a-z0-9-]+|/destinations/[a-z0-9-]+)"', s)
    yachts = {l for l in body_links if l.startswith("/yachts/")}
    exps = {l for l in body_links if not l.startswith("/yachts/")}
    add = ""
    for b in ("isabella", "empire", "azimut-lchaim"):
        if len(yachts) >= 2:
            break
        u = ia.url_of(b)
        if u not in yachts:
            add += f'<li><a href="{u}">The {ia.FLEET_BY_OLD[b]["name"]}</a></li>'
            yachts.add(u)
    for e in EXP_DEFAULT:
        if len(exps) >= 2:
            break
        u = ia.url_of(e)
        if u not in exps:
            add += f'<li><a href="{u}">{EXP_LABEL[e]}</a></li>'
            exps.add(u)
    if add:
        s = s[:m.start(3)] + add + s[m.start(3):]
    return s


def write_vercel():
    vj = json.loads((REPO / "vercel.json").read_text(encoding="utf-8"))
    r, rewrites = [], []
    def add(src, dst, code=301):
        r.append({"source": src, "destination": dst, "statusCode": code})
    def serve(url, file):
        """Clean URL -> .html file on disk (internal rewrite), and the file's own .html URL -> clean URL (one 301).

        /404 and /401 are not rewritten. A rewrite would serve the file with
        HTTP 200. /404 must miss the filesystem so Vercel serves 404.html as
        the not-found page (status 404). vercel.json cannot attach a 401
        status to a static file, so /401 is left unmatched and returns 404
        as well. The existing .html -> clean 301s are unchanged.
        """
        have = {x["source"] for x in r}
        sources = ["/" + file]
        if file.endswith("index.html"):
            sources.append("/" + file[:-5])  # /yachts/index.html -> /yachts/index
            if url != "/":
                sources.append(url + ".html")  # /yachts.html: cleanUrls used to 308 this
        for src in sources:
            if src not in have and src != url:
                add(src, url)
        if url not in ("/", "/404", "/401"):
            rewrites.append({"source": url, "destination": "/" + file})
    # Webflow template artifacts (both spellings) and legacy aliases
    add("/utility/:path*", "/")
    add("/detail_:name(category|guest|length|locations|price|services|type|yacht).html", "/yachts")
    add("/detail_:name(category|guest|length|locations|price|services|type|yacht)", "/yachts")
    add("/logo-preview.html", "/"); add("/logo-preview", "/")
    add("/yacht-details.html", "/yachts"); add("/yacht-details", "/yachts")
    add("/index.html", "/")
    legacy = {
        "/bachelorette-yacht-miami": "bachelorette-yacht-party-miami", "/yacht-parties-miami": "yacht-party-miami",
        "/corporate-yacht-miami": "corporate-yacht-charter-miami", "/boat-tours-miami": "sandbar-yacht-charter-miami",
        "/yacht-catering-miami": "services", "/blog": "guides", "/detail_blog": "guides",
        "/blog/how-much-does-yacht-rental-miami-cost": "miami-yacht-rental-prices", "/blog/how-to-plan-a-yacht-party-miami": "yacht-party-miami",
        "/blog/miami-bachelorette-yacht-party": "bachelorette-yacht-party-miami", "/blog/best-places-to-anchor-biscayne-bay": "miami-sandbar-guide",
        "/blog/miami-yacht-charter-vs-boat-rental": "yacht", "/acgua-alberti": "empire",
        "/deep-blue": "empire", "/yachts/90-deep-blue": "empire",  # 90' Deep Blue replaced by the 85' Empire II (2026-11-30)
        "/yachts/48-isabella": "isabella", "/maxum": "isabella", "/yachts/46-maxum": "isabella",  # 48' Isabella and 46' Maxum replaced by the 50' Isabella (2026-11-30)
        "/ferretti": "aicon", "/yachts/75-ferretti": "aicon",  # 75' Ferretti replaced by the 75' Aicon (2026-11-27)
    }
    for src, tgt in legacy.items():
        add(src + ".html", PAGES[tgt]["url"]); add(src, PAGES[tgt]["url"])
    # Retired /pay/ URLs 301 to a public page. robots.txt Allows each one.
    for src, dst in PAY_PUBLIC_301:
        add(src, dst)
    # every page: old .html and old extensionless slug -> final URL
    for old, p in PAGES.items():
        if p["new"] or old in ("index", "404"):
            continue
        add(f"/{old}.html", p["url"])
        if p["url"] != f"/{old}":
            add(f"/{old}", p["url"])
    add("/es", PAGES["alquiler-de-yates-miami"]["url"]); add("/pt", PAGES["aluguel-de-iate-em-miami"]["url"])
    # every page served today: .html URL -> clean URL, clean URL -> file
    for old, p in PAGES.items():
        serve(p["url"], p["file"])
    # "review" is the standalone post-trip Google review page: noindex, not in PAGES, not in the sitemap
    for name in ("401", "search", "review"):
        serve(f"/{name}", f"{name}.html")
    for f in sorted((REPO / "pay").glob("*.html")):
        serve("/pay" if f.name == "index.html" else f"/pay/{f.stem}", f"pay/{f.name}")
    # translated pages (rebuild 2026-12): /es/<path> and /pt/<path>, served by rewrite like every other page
    for old in sorted(ia.I18N_PAGES):
        for code, d in ia.LANG_DIR.items():
            u = PAGES[old]["url"]
            url = ia.LANG_PREFIX[code] + ("" if u == "/" else u)
            file = f"{d}/{PAGES[old]['file']}"
            if not (REPO / file).exists():
                continue
            if url in {x["source"] for x in r}:
                # /es and /pt still 301 to the two keyword landing pages (owner decision pending, REBUILD-NOTES.md).
                # Until then the translated homepage is only reachable for review at /es/home and /pt/home.
                rewrites.append({"source": url + "/home", "destination": "/" + file})
                continue
            add("/" + file, url)
            rewrites.append({"source": url, "destination": "/" + file})
    # cleanUrls stays off: Vercel runs its 308 (/x.html -> /x) before these redirects, which made every .html URL a two-hop chain
    sources = [x["source"] for x in r]
    assert len(sources) == len(set(sources)), "duplicate redirect source"
    assert not {x["destination"] for x in r} & set(sources), "redirect chain"
    assert not {x["source"] for x in rewrites} & set(sources), "a served URL is also a redirect source"
    # /404 and /401 are intentional non-200s. Their .html URLs still 301 to the clean path.
    assert {x["destination"] for x in r} <= {x["source"] for x in rewrites} | {"/", "/404", "/401"}, "redirect to a URL that is not served"
    vj["cleanUrls"] = False
    vj["trailingSlash"] = False
    vj["redirects"] = r
    vj["rewrites"] = rewrites
    vj["headers"] = pay_noindex_headers(vj.get("headers", []), set(sources))
    return json.dumps(vj, indent=2, ensure_ascii=False) + "\n"


# Old /pay/ URLs that 301 to a public page. Each path, including the
# .html spelling, the trailing slash, and the deposit variants, is an Allow
# in robots.txt. Disallow: /pay/ still covers the live payment pages.
#
# The 25' Yamaha and 28' Axopar pay pages were removed because their Stripe
# links still charge $1,000 and $1,200, under the $1,500 floor. Every spelling
# 301s to /prices. The yacht pages stay up and book through WhatsApp.
PAY_PUBLIC_301 = (
    ("/pay/acgua-alberti.html", "/yachts/85-empire"),
    ("/pay/acgua-alberti", "/yachts/85-empire"),
    ("/pay/acgua-alberti-deposit-1000.html", "/yachts/85-empire"),
    ("/pay/acgua-alberti-deposit-1000", "/yachts/85-empire"),
    ("/pay/deep-blue.html", "/yachts/85-empire"),
    ("/pay/deep-blue", "/yachts/85-empire"),
    ("/pay/deep-blue-deposit-1000.html", "/yachts/85-empire"),
    ("/pay/deep-blue-deposit-1000", "/yachts/85-empire"),
    ("/pay/isabella.html", "/yachts/50-isabella"),
    ("/pay/isabella", "/yachts/50-isabella"),
    ("/pay/maxum.html", "/yachts/50-isabella"),
    ("/pay/maxum", "/yachts/50-isabella"),
    ("/pay/ferretti.html", "/yachts/75-aicon"),
    ("/pay/ferretti", "/yachts/75-aicon"),
    ("/pay/aicon-75.html", "/yachts/75-aicon"),
    ("/pay/aicon-75", "/yachts/75-aicon"),
    ("/pay/yamaha-255xd.html", "/prices"),
    ("/pay/yamaha-255xd.html/", "/prices"),
    ("/pay/yamaha-255xd", "/prices"),
    ("/pay/yamaha-255xd/", "/prices"),
    ("/pay/axopar-brabus.html", "/prices"),
    ("/pay/axopar-brabus.html/", "/prices"),
    ("/pay/axopar-brabus", "/prices"),
    ("/pay/axopar-brabus/", "/prices"),
)


def pay_noindex_headers(headers, redirect_sources):
    """X-Robots-Tag: noindex, nofollow on every /pay/ response.

    Source /pay/(.*) matches live pay pages and the old payment URLs that 301
    to public yacht pages. Google can still crawl those 301s because robots.txt
    Allows each one. /pay itself is a separate rule: /pay/(.*) requires the slash.
    """
    kept = []
    for rule in headers:
        src = rule.get("source", "")
        marks_pay = src == "/pay" or src.startswith("/pay/") or src.startswith("/pay:")
        if marks_pay and any(h.get("key", "").lower() == "x-robots-tag" for h in rule.get("headers", [])):
            continue
        kept.append(rule)
    kept.append({
        "source": "/pay/(.*)",
        "headers": [{"key": "X-Robots-Tag", "value": "noindex, nofollow"}],
    })
    if "/pay" not in redirect_sources and (REPO / "pay" / "index.html").is_file():
        kept.append({
            "source": "/pay",
            "headers": [{"key": "X-Robots-Tag", "value": "noindex, nofollow"}],
        })
    return kept


def fix_pay_canonicals():
    """Point live pay-page canonicals at the clean URL.

    /pay/<boat>.html 301s to /pay/<boat>. A canonical that names the .html
    URL points at a redirect that points back, which Search Console reports
    as a canonical loop. noindex is left as it is. Customer-facing copy
    buttons are not changed.
    """
    changed = []
    for f in sorted((REPO / "pay").glob("*.html")):
        if f.name == "index.html":
            continue
        clean = f"https://miamiyachtcollective.com/pay/{f.stem}"
        s = f.read_text(encoding="utf-8")
        n = re.sub(
            r'(<link rel="canonical" href=")https://miamiyachtcollective\.com/pay/' + re.escape(f.stem) + r'\.html(")',
            r"\1" + clean + r"\2",
            s,
            count=1,
        )
        n = re.sub(
            r'(<meta property="og:url" content=")https://miamiyachtcollective\.com/pay/' + re.escape(f.stem) + r'\.html(")',
            r"\1" + clean + r"\2",
            n,
            count=1,
        )
        if n != s:
            f.write_text(n, encoding="utf-8")
            changed.append(f.name)
    return changed


def write_robots():
    allows = "".join(f"Allow: {src}\n" for src, _dst in PAY_PUBLIC_301)
    rules = f"""Allow: /

# Block Webflow template artifacts that should not be indexed.
# /search is allowed: the page is noindex, and Google has to fetch it to see that.
# Disallow: /pay/ keeps the live payment pages out of the crawl.
# Allow each old /pay URL that 301s to a public page, including the
# .html, trailing-slash and deposit spellings, so Google can follow that redirect.
{allows}Disallow: /pay/
Disallow: /detail_category.html
Disallow: /detail_guest.html
Disallow: /detail_length.html
Disallow: /detail_locations.html
Disallow: /detail_price.html
Disallow: /detail_services.html
Disallow: /detail_type.html
Disallow: /detail_yacht.html
Disallow: /detail_
Disallow: /utility/
Disallow: /401.html
Disallow: /401
Disallow: /logo-preview.html
Disallow: /logo-preview
"""
    return (
        "User-agent: *\n"
        + rules
        + "\n# AI crawlers (allowed for citation/discoverability; same exclusions as above)\n"
        + "User-agent: GPTBot\n"
        + "User-agent: OAI-SearchBot\n"
        + "User-agent: ChatGPT-User\n"
        + "User-agent: PerplexityBot\n"
        + "User-agent: ClaudeBot\n"
        + "User-agent: Google-Extended\n"
        + rules
        + "\nSitemap: https://miamiyachtcollective.com/sitemap.xml\n"
    )


def write_sitemap():
    """Final 200 URLs only; noindex drafts excluded; hreflang alternates where a translation exists."""
    clusters = [{k: ia.abs_url(v) for k, v in c.items()} for c in ia.TRANSLATIONS.values()]
    alts = {}
    for c in clusters:
        for u in c.values():
            alts[u] = c
    order = ["index", "yacht"] + [b["old"] for b in FLEET] + ["services"] + [s for s, _, _ in ia.EXPERIENCES] + ["boat-rental-miami"] + \
            ["destinations"] + [s for s, _, _ in ia.DESTINATIONS] + ["events"] + [s for s, _ in ia.EVENTS] + \
            ["miami-yacht-rental-prices", "guides"] + [s for s, _ in ia.GUIDES] + ["faq", "gallery", "about", "contact", "booking",
            "alquiler-de-yates-miami", "fiesta-en-yate-miami", "aluguel-de-iate-em-miami"]
    seen = set()
    out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for old in order:
        if old in ia.NOINDEX or old in seen:
            continue
        seen.add(old)
        u = ia.abs_url(old)
        out.append(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{page_lastmod(old)}</lastmod>")
        if ia.I18N_PUBLISHED and old in ia.I18N_PAGES:
            for code in ("en", "es", "pt-BR"):
                out.append(f'    <xhtml:link rel="alternate" hreflang="{code}" href="{ia.lang_abs(old, code)}"/>')
            out.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{u}"/>')
        elif u in alts:
            for code, uu in alts[u].items():
                out.append(f'    <xhtml:link rel="alternate" hreflang="{code}" href="{uu}"/>')
            out.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{alts[u]["en"]}"/>')
        out.append("  </url>")
        if ia.I18N_PUBLISHED and old in ia.I18N_PAGES:
            for lc in ("es", "pt-BR"):
                out.append(f"  <url>\n    <loc>{ia.lang_abs(old, lc)}</loc>\n    <lastmod>{page_lastmod(old)}</lastmod>")
                for code in ("en", "es", "pt-BR"):
                    out.append(f'    <xhtml:link rel="alternate" hreflang="{code}" href="{ia.lang_abs(old, code)}"/>')
                out.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{u}"/>\n  </url>')
    out.append("</urlset>\n")
    missing = [k for k in PAGES if k not in seen and k not in ia.NOINDEX]
    assert not missing, f"sitemap missing {missing}"
    return "\n".join(out)


def write_llms():
    s = (REPO / "llms.txt").read_text(encoding="utf-8")
    s = rewrite_links(s)
    s = re.sub(r"(?m)^- Email:.*$", f"- Email: {ia.EMAIL}", s)
    s = s.replace("- Fleet listing: https://miamiyachtcollective.com/yachts",
                  "- Fleet listing (filter by size and budget): https://miamiyachtcollective.com/yachts")
    if "/destinations" not in s:
        s = s.replace("### Guides", "### Hubs\n\n- Destinations (sandbar, Star Island, Miami Beach, South Beach, Brickell): https://miamiyachtcollective.com/destinations\n- Miami event weeks (Art Basel, New Year's Eve, spring break, Grand Prix): https://miamiyachtcollective.com/events\n- Frequently asked questions: https://miamiyachtcollective.com/faq\n\n### Guides")
    return s


def main():
    report = []
    # 1. legacy pages -> transformed at their new path
    for old, p in PAGES.items():
        if old in NEW or old in REBUILT or old in LEAVE:
            continue
        src = REPO / f"{old}.html"
        dst = REPO / p["file"]
        if src.exists():
            s = src.read_text(encoding="utf-8")
            new = transform(old, s)
            report.append(f"migrate  {old}.html -> {p['file']}")
            if WRITE:
                if str(src) != str(dst):
                    git_mv(f"{old}.html", p["file"])
                dst.write_text(new, encoding="utf-8")
        elif dst.exists():
            s = dst.read_text(encoding="utf-8")
            new = transform(old, s)
            if new != s:
                report.append(f"re-link  {p['file']}")
                if WRITE:
                    dst.write_text(new, encoding="utf-8")
        else:
            report.append(f"MISSING  {old}")
    # 1b. generated pages that are not rebuilt in this run: refresh the shared chrome in place (content untouched)
    for old in sorted((NEW | REBUILT) - REBUILT_NOW):
        dst = REPO / PAGES[old]["file"]
        if not dst.exists():
            continue
        s = dst.read_text(encoding="utf-8")
        new = refresh_chrome(old, s)
        if new != s:
            report.append(f"chrome   {PAGES[old]['file']}")
            if WRITE:
                dst.write_text(new, encoding="utf-8")
    # 2. share cards follow their page
    for old, new in ia.OG_RENAMES.items():
        a, b = REPO / f"photos/og/{old}.jpg", REPO / f"photos/og/{new}.jpg"
        if a.exists() and not b.exists():
            report.append(f"og       {old}.jpg -> {new}.jpg")
            if WRITE:
                git_mv(f"photos/og/{old}.jpg", f"photos/og/{new}.jpg")
    # 3. legacy sources of rebuilt pages are removed once build_site.py has produced the new file
    for old in REBUILT:
        src = REPO / f"{old}.html"
        dst = REPO / PAGES[old]["file"]
        if src.exists() and dst.exists() and src.resolve() != dst.resolve():
            report.append(f"remove   {old}.html (rebuilt as {PAGES[old]['file']})")
            if WRITE:
                sh("git", "rm", "-q", f"{old}.html")
    # 4. config + text files
    if WRITE:
        pay_fixed = fix_pay_canonicals()
        if pay_fixed:
            report.append("pay      canonicals -> clean URL: " + ", ".join(pay_fixed))
        (REPO / "vercel.json").write_text(write_vercel(), encoding="utf-8")
        (REPO / "robots.txt").write_text(write_robots(), encoding="utf-8")
        (REPO / "llms.txt").write_text(write_llms(), encoding="utf-8")
        if all((REPO / PAGES[k]["file"]).exists() for k in PAGES if k not in ia.NOINDEX):
            (REPO / "sitemap.xml").write_text(write_sitemap(), encoding="utf-8")
            report.append("sitemap  written")
        else:
            report.append("sitemap  skipped (run build_site.py first, then re-run)")
        # theme CSS block
        css_path = REPO / "css/myc-theme.css"
        css = css_path.read_text(encoding="utf-8")
        block = (Path(__file__).parent / "ia_block.css").read_text(encoding="utf-8")
        block += "\n" + (Path(__file__).parent / "ds_block.css").read_text(encoding="utf-8")
        # conservative minify: drop comments and collapse whitespace (the readable source stays in ia_block.css)
        block = re.sub(r"/\*.*?\*/", "", block, flags=re.S)
        block = re.sub(r"\s+", " ", block).strip()
        block = re.sub(r"\s*([{};,>])\s*", r"\1", block)
        block = "/* Source: seo-tools/ia_block.css (minified on apply by ia_migrate.py) */\n" + block
        start, end = "/* === IA 2026-10-28 START === */", "/* === IA 2026-10-28 END === */"
        if start in css:
            css = css[:css.index(start)] + start + "\n" + block + "\n" + end + css[css.index(end) + len(end):]
        else:
            css = css.rstrip() + "\n\n" + start + "\n" + block + "\n" + end + "\n"
        css_path.write_text(css, encoding="utf-8")
        report.append("css      theme block applied")
        pages_css = (Path(__file__).parent / "ia_pages.css").read_text(encoding="utf-8")
        pages_min = re.sub(r"/\*.*?\*/", "", pages_css, flags=re.S)
        pages_min = re.sub(r"\s+", " ", pages_min).strip()
        pages_min = re.sub(r"\s*([{};,>])\s*", r"\1", pages_min)
        (REPO / "css/myc-pages.css").write_text("/* Source: seo-tools/ia_pages.css (minified on apply by ia_migrate.py) */\n" + pages_min + "\n", encoding="utf-8")
        report.append("css      myc-pages.css written")
    print("\n".join(report))
    print(f"{'WROTE' if WRITE else 'DRY RUN'}: {len(report)} actions")


if __name__ == "__main__":
    main()
