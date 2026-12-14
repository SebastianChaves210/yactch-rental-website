# -*- coding: utf-8 -*-
"""Information architecture registry for miamiyachtcollective.com (2026-10-28).

Single source of truth for:
  * the URL map (old flat .html file -> final clean URL + file on disk)
  * the fleet (name, length, price, photos, occasions, similar yachts)
  * site-wide facts used by the shared header/footer (phone, address, socials)
  * the per-page WhatsApp prefill text
  * link rewriting helpers (old hrefs -> final URLs, relative assets -> root-absolute)

Everything here is owner-confirmed fact or existing site copy. Nothing is invented;
anything unknown is left out and listed in OWNER-TODO.md.
"""
import json, re
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).parent
REPO = HERE.parent
SITE = "https://miamiyachtcollective.com"

# ---------------------------------------------------------------- business facts
PHONE_DISPLAY = "(787) 664-5040"
TEL = "tel:+17876645040"
WA_NUMBER = "17876645040"
PHONE_SCHEMA = "+1-787-664-5040"  # the only published number, E.164, used in Organization and LocalBusiness
# Public contact address. Published in the footer, schema, llms.txt and the legal drafts.
EMAIL_BRANDED = "info@miamiyachtcollective.com"
EMAIL = EMAIL_BRANDED
ADDRESS_LINE = "668 NW N River Dr"
ADDRESS_CITY = "Miami, FL 33136"
MAPS_URL = "https://maps.app.goo.gl/7bYMugMBFHaZruoW8"  # footer, reviews and departure links
MAPS_CID = "https://www.google.com/maps?cid=936319882929736271"  # Organization and LocalBusiness sameAs
INSTAGRAM = "https://www.instagram.com/miamiyachtcollective/"
LOGO = "/images/main-boat-logo-420.webp"
LOGO_PNG = "/images/main-boat-logo-transparent.png"
YEAR = "2026"

def wa_url(msg):
    return f"https://wa.me/{WA_NUMBER}?text={quote(msg, safe='')}"

# ---------------------------------------------------------------- fleet
# The $1,000 50' Flybridge is the entry boat and is listed first.
# The rest stay longest first.
FLEET = [
    dict(old="flybridge", slug="50-flybridge", name="50' Flybridge", short="Flybridge", length=50, price=1000,
         type="Flybridge yacht", crew=None, card=("photos/50-flybridge/flybridge50-01-800.webp", 800, 600), feature=None,
         blurb="A 50 foot flybridge yacht with a bedroom, a bathroom with a shower, and a licensed captain and mate.",
         occasions=["birthday-yacht-party-miami", "yacht-party-miami", "bachelorette-yacht-party-miami", "bachelor-party-yacht-miami", "private-sunset-cruise-miami", "sandbar-yacht-charter-miami"],
         similar=["isabella", "azimut", "anvera"],
         cabins="1 bedroom and 1 bathroom with a shower",
         amenities=["Flybridge under a hardtop", "Floating pool mat", "Bluetooth speakers", "75 inch TV",
                    "Decorations", "Salon with white leather seating", "Galley with a sink",
                    "1 bedroom", "1 bathroom with a shower", "Ice and water"],
         stop="Anchor in the bay and use the floating pool mat."),
    dict(old="empire", slug="85-empire", name="85' Empire II with Jacuzzi", short="Empire II", length=85, price=5000,
         type="Motor yacht", crew=None, card=("photos/empire-85/empire85-01-800.webp", 800, 450), feature="Jacuzzi on board",
         blurb="The headline yacht: 85 feet, a flybridge and a jacuzzi on board, captain and crew.",
         occasions=["corporate-yacht-charter-miami", "yacht-party-miami", "bachelorette-yacht-party-miami", "birthday-yacht-party-miami", "wedding-yacht-charter-miami", "private-sunset-cruise-miami", "party-boat-rental-miami", "star-island-boat-tour-miami", "haulover-sandbar-boat-party-miami", "sandbar-yacht-charter-miami", "new-years-eve-yacht-miami"],
         similar=["aicon", "azimut-lchaim", "anvera"],
         cabins="Master cabin with a double bed and guest cabins below deck",
         amenities=["Jacuzzi on board", "Flybridge lounge with a table and seating under a hardtop", "Flybridge helm",
                    "Bow sunpads", "Aft deck with a teak dining table",
                    "Salon with cream seating, wood finishes and large windows", "Galley with stainless appliances",
                    "Helm with a wood wheel", "Master cabin with a double bed", "Twin cabin with two single beds",
                    "Swim platform at the stern"],
         stop="Drop anchor in the bay and use the swim platform at the stern."),
    dict(old="aicon", slug="75-aicon", name="75' Aicon", short="Aicon", length=75, price=3500,
         type="Motor yacht", crew=2, card=("photos/aicon-75/aicon75-01-800.webp", 800, 441), feature=None,
         blurb="A 75 foot flybridge yacht with a teak salon and two cabins below deck.",
         occasions=["corporate-yacht-charter-miami", "wedding-yacht-charter-miami", "yacht-party-miami", "birthday-yacht-party-miami", "bachelorette-yacht-party-miami", "private-sunset-cruise-miami", "party-boat-rental-miami", "star-island-boat-tour-miami", "haulover-sandbar-boat-party-miami", "sandbar-yacht-charter-miami", "art-basel-yacht-charter-miami"],
         similar=["empire", "azimut-lchaim", "anvera"],
         cabins="Master cabin with a double bed and a twin cabin below deck",
         amenities=["Flybridge lounge with orange cushions", "Salon with white sofas and a TV", "Helm on the flybridge under a shade top",
                    "Teak floors and wood detailing through the salon", "Dining table beside the helm seats", "Galley with wood cabinets",
                    "Master cabin with a double bed", "Twin cabin with two single beds", "Teak swim platform at the stern"],
         stop="Drop anchor in the bay and step into the water from the teak swim platform at the stern."),
    dict(old="azimut-lchaim", slug="65-azimut-lchaim", name="65' Azimut L'chaim", short="L'chaim", length=65, price=3000,
         type="Motor yacht", crew=1, card=("photos/azimut-lchaim-65/1-800.webp", 800, 450), feature="Three decks",
         blurb="A full-size Italian motor yacht built for celebrations.",
         occasions=["birthday-yacht-party-miami", "yacht-party-miami", "bachelorette-yacht-party-miami", "corporate-yacht-charter-miami"],
         similar=["aicon", "anvera", "azimut"],
         cabins="Master cabin, VIP cabin, twin cabin and bathrooms with showers",
         amenities=["Flybridge with its own helm, a lounge with a table and a sunpad under the bimini", "Aft deck with a teak dining table in the shade",
                    "Wide bow sunpad", "Salon finished in tan leather and cherry wood", "Galley", "Master cabin", "VIP cabin", "Twin cabin",
                    "Bathrooms with showers", "Inflatable slide and water toys (available at an additional cost)"],
         stop="Anchor and swim; the inflatable slide and water toys can be added to the charter."),
    dict(old="anvera", slug="62-anvera", name="62' Anvera", short="Anvera", length=62, price=1700,
         type="Sport yacht", crew=1, card=("photos/anvera-62/anveras-8.jpg1-800.webp", 800, 600), feature="Fold-down terraces",
         blurb="The sport yacht of the fleet: low, sleek and fast.",
         occasions=["private-sunset-cruise-miami", "yacht-photoshoot-miami", "proposal-yacht-charter-miami", "miami-grand-prix-yacht-charter"],
         similar=["azimut-lchaim", "azimut", "isabella"],
         cabins=None,
         amenities=["One long open walkaround deck", "Three wide sun loungers at the stern", "Terraces that fold down to water level",
                    "Dining table and bench seating in the shade of the hardtop", "Speakers built into the seating", "Bow sunpad",
                    "Bright white cabin lounge below deck with a wraparound lounge and a sofa"],
         stop="Fold the terraces down at anchor and the deck opens out over the water."),
    dict(old="azimut", slug="55-azimut", name="55' Azimut", short="55' Azimut", length=55, price=1600,
         type="Motor yacht", crew=1, card=("photos/legacy/azimut-800.webp", 800, 552), feature=None,
         blurb="Italian lines at a mid-size price.",
         occasions=["bachelorette-yacht-party-miami", "birthday-yacht-party-miami", "private-sunset-cruise-miami", "star-island-boat-tour-miami"],
         similar=["anvera", "isabella", "azimut-lchaim"],
         cabins=None,
         amenities=["Flybridge shaded by a hardtop", "Aft deck with steps down to a full-width swim platform", "Clear bow deck forward"],
         stop="Anchor in the bay and use the full-width swim platform to get in."),
    dict(old="isabella", slug="50-isabella", name="50' Isabella", short="Isabella", length=50, price=1500,
         type="Motor yacht", crew=None, card=("photos/50-isabella/isabella50-01-800.webp", 800, 480), feature="Flybridge",
         blurb="A 50 foot flybridge yacht with a bow sunpad, a salon and a cabin below deck.",
         occasions=["birthday-yacht-party-miami", "bachelor-party-yacht-miami", "bachelorette-yacht-party-miami", "party-boat-rental-miami", "private-sunset-cruise-miami", "wedding-yacht-charter-miami", "star-island-boat-tour-miami", "haulover-sandbar-boat-party-miami", "sandbar-yacht-charter-miami"],
         similar=["flybridge", "azimut", "anvera", "azimut-lchaim"],
         cabins="One cabin with a double bed and a bathroom",
         amenities=["Flybridge lounge with blue and white seating and a table", "Flybridge helm under a bimini shade", "Counter with a sink on the flybridge",
                    "Aft deck with bench seating", "Swim platform with a ladder at the stern", "Bow sunpad",
                    "Salon with a cream sofa, an armchair and a TV", "Galley with wood cabinets and a microwave", "Cabin with a double bed", "Bathroom"],
         stop="Drop anchor in the bay and step into the water from the swim platform at the stern."),
    dict(old="axopar-brabus", slug="28-axopar-brabus", name="28' Axopar Brabus Edition", short="Axopar Brabus", length=28, price=1500,
         type="Sport boat", crew=1, card=("photos/axopar-brabus-28/1-800.webp", 800, 599), feature="Brabus edition",
         blurb="A fast, sharp-handling day boat finished by Brabus.",
         occasions=["sandbar-yacht-charter-miami", "proposal-yacht-charter-miami", "yacht-photoshoot-miami", "star-island-boat-tour-miami"],
         similar=["yamaha-255xd", "isabella", "azimut"],
         cabins=None,
         amenities=["Walkaround sport boat: bow to stern along either side", "Helm under a T-top", "Rows of diamond-stitched navy seats",
                    "Open aft deck for sun and water access", "Twin outboards: one of the fastest rides in the fleet"],
         stop="Get to the sandbar before everyone else; the open aft deck is the way in and out of the water."),
    dict(old="yamaha-255xd", slug="25-yamaha-255xd", name="25' Yamaha 255XD", short="Yamaha 255XD", length=25, price=1500,
         type="Jet boat", crew=1, card=("photos/yamaha-255xd-25/61eaa632-1da8-48db-9a3f-736a6d2333a0.jpg", 800, 600), feature="Jet boat",
         blurb="The smallest, quickest boat in the fleet, built for speed, spray and sandbar time.",
         occasions=["sandbar-yacht-charter-miami", "bachelor-party-yacht-miami", "family-yacht-charter-miami", "spring-break-yacht-miami"],
         similar=["axopar-brabus", "isabella", "azimut"],
         cabins=None,
         amenities=["Bow seating", "Helm and cockpit seating", "Jet propulsion: shallow-water agility for spots the big yachts pass by"],
         stop="Jet propulsion means your captain can tuck into shallow sandbar spots the big yachts pass by."),
]
FLEET_BY_OLD = {b["old"]: b for b in FLEET}

# The three offers published on occasion pages and in the /prices ItemList.
# The rest of the fleet stays on the yacht pages and in the visible prices table.
PUBLISHED_OFFERS = ("isabella", "aicon", "empire")


def published_offer_itemlist():
    """ItemList for the prices page. Flybridge is the entry offer, then the three all-in yachts."""
    offer_desc = {
        "flybridge": "4 hour private charter. Licensed captain and mate, fuel, ice and water included.",
        "isabella": "4 hour private charter. Captain, crew, fuel, taxes and fees, ice, towels, floaties and a Bluetooth sound system included.",
        "aicon": "4 hour private charter. Captain, crew, fuel, taxes and fees, ice, towels, floaties and a Bluetooth sound system included.",
        "empire": "4 hour private charter. Captain, crew, fuel, taxes and fees, ice, towels, floaties and a Bluetooth sound system included.",
    }
    items = []
    for i, old in enumerate(("flybridge",) + PUBLISHED_OFFERS, start=1):
        b = FLEET_BY_OLD[old]
        src = b["card"][0]
        url = SITE + "/yachts/" + b["slug"]
        items.append({
            "@type": "ListItem",
            "position": i,
            "item": {
                "@type": "Service",
                "name": b["name"],
                "url": url,
                "image": SITE + "/" + src,
                "provider": {"@id": SITE + "/#business"},
                "offers": {
                    "@type": "Offer",
                    "price": str(b["price"]),
                    "priceCurrency": "USD",
                    "url": url,
                    "description": offer_desc[old],
                },
            },
        })
    return {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "Miami yacht rental prices, four private charters",
        "itemListOrder": "https://schema.org/ItemListOrderAscending",
        "numberOfItems": 4,
        "itemListElement": items,
    }
FLEET_BY_SLUG = {b["slug"]: b for b in FLEET}

def price_str(b):
    return "${:,}".format(b["price"])

# ---------------------------------------------------------------- page registry
# key = old file name without .html. url = final clean URL. file = path on disk.
# section = hub it belongs to (for breadcrumbs, dropdowns, hub listings).
PAGES = {}

def _add(old, url, section, lang="en", crumb=None, label=None, group=None, new=False):
    file = "index.html" if url == "/" else url.lstrip("/") + ".html"
    PAGES[old] = dict(old=old, url=url, file=file, section=section, lang=lang,
                      crumb=crumb or label, label=label or crumb, group=group, new=new)

_add("index", "/", "home", label="Home")
# hubs
_add("yacht", "/yachts", "yachts", label="Yachts", crumb="Yachts")
PAGES["yacht"]["file"] = "yachts/index.html"
_add("services", "/experiences", "experiences", label="Experiences")
PAGES["services"]["file"] = "experiences/index.html"
_add("destinations", "/destinations", "destinations", label="Destinations", new=True)
PAGES["destinations"]["file"] = "destinations/index.html"
_add("events", "/events", "events", label="Miami Events", new=True)
PAGES["events"]["file"] = "events/index.html"
_add("guides", "/guides", "guides", label="Guides")
PAGES["guides"]["file"] = "guides/index.html"
_add("add-ons", "/add-ons", "root", label="Add-ons", new=True)
_add("faq", "/faq", "root", label="FAQ", new=True)
# Post-trip review page. noindex, not in the sitemap, no nav link.
# ia_migrate leaves the file alone (see LEAVE).
_add("review", "/review", "root", label="Review")
# yachts
for b in FLEET:
    _add(b["old"], "/yachts/" + b["slug"], "yachts", crumb=b["name"], label=b["name"])
# experiences (occasion pages) — keyword slugs kept, nested under /experiences
EXPERIENCES = [
    ("birthday-yacht-party-miami", "Birthday Parties", "celebrations"),
    ("bachelorette-yacht-party-miami", "Bachelorette Parties", "celebrations"),
    ("bachelor-party-yacht-miami", "Bachelor Parties", "celebrations"),
    ("quinceanera-yacht-party-miami", "Quinceañeras", "celebrations"),
    ("yacht-party-miami", "Private Yacht Parties", "celebrations"),
    ("party-boat-rental-miami", "Party Boat Rentals", "celebrations"),
    ("proposal-yacht-charter-miami", "Proposals & Anniversaries", "romance"),
    ("wedding-yacht-charter-miami", "Weddings on Board", "romance"),
    ("wedding-reception-yacht-miami", "Wedding Receptions", "romance"),
    ("private-sunset-cruise-miami", "Private Sunset Cruises", "romance"),
    ("corporate-yacht-charter-miami", "Corporate Charters", "groups"),
    ("family-yacht-charter-miami", "Family Charters", "groups"),
    ("yacht-photoshoot-miami", "Photo & Video Shoots", "days"),
    ("yacht-charter-before-cruise-miami", "Before or After Your Cruise", "days"),
]
for slug, label, group in EXPERIENCES:
    _add(slug, "/experiences/" + slug, "experiences", label=label, group=group)
# destinations
DESTINATIONS = [
    ("sandbar-yacht-charter-miami", "Sandbar Charters", "Sandbar"),
    ("haulover-sandbar-boat-party-miami", "Haulover Sandbar", "Haulover"),
    ("star-island-boat-tour-miami", "Star Island Boat Tours", "Star Island"),
    ("yacht-rental-miami-beach", "Miami Beach", "Miami Beach"),
    ("south-beach-yacht-rental", "South Beach", "South Beach"),
    ("yacht-rental-brickell", "Brickell & Downtown", "Brickell"),
]
for slug, label, short in DESTINATIONS:
    _add(slug, "/destinations/" + slug, "destinations", label=label, crumb=label)
    PAGES[slug]["short"] = short
# events
EVENTS = [
    ("art-basel-yacht-charter-miami", "Art Basel Week"),
    ("new-years-eve-yacht-miami", "New Year's Eve"),
    ("spring-break-yacht-miami", "Spring Break & Music Week"),
    ("miami-grand-prix-yacht-charter", "Grand Prix Weekend"),
]
for slug, label in EVENTS:
    _add(slug, "/events/" + slug, "events", label=label)
# guides
GUIDES = [
    ("boating-license-miami-boat-rental", "Do You Need a License to Rent a Boat in Miami?"),
    ("what-to-bring-yacht-charter-miami", "What to Bring on a Yacht Charter"),
    ("miami-sandbar-guide", "The Miami Sandbar Guide"),
    ("best-time-yacht-charter-miami", "The Best Time for a Yacht Charter in Miami"),
    ("cheap-yacht-rental-miami", "Cheap Yacht Rental in Miami"),
]
for slug, label in GUIDES:
    _add(slug, "/guides/" + slug, "guides", label=label)
# root pages
_add("miami-yacht-rental-prices", "/prices", "root", label="Prices")
_add("boat-rental-miami", "/boat-rental-miami", "root", label="Boat Rentals")
_add("gallery", "/gallery", "root", label="Gallery")
_add("about", "/about", "root", label="About")
_add("contact", "/contact", "root", label="Contact")
_add("booking", "/book", "root", label="Book")
_add("alquiler-de-yates-miami", "/alquiler-de-yates-miami", "root", lang="es", label="Alquiler de yates en Miami")
_add("fiesta-en-yate-miami", "/fiesta-en-yate-miami", "root", lang="es", label="Fiesta en yate en Miami")
_add("aluguel-de-iate-em-miami", "/aluguel-de-iate-em-miami", "root", lang="pt-BR", label="Aluguel de iate em Miami")
_add("privacy-policy", "/privacy-policy", "legal", label="Privacy Policy", new=True)
_add("terms", "/terms", "legal", label="Terms of Service", new=True)
_add("cancellation-policy", "/cancellation-policy", "legal", label="Cancellation Policy", new=True)
_add("404", "/404", "error", label="Not found")
PAGES["404"]["file"] = "404.html"

# pages that are noindex until the owner approves them (excluded from the sitemap)
NOINDEX = {"privacy-policy", "terms", "cancellation-policy", "add-ons", "404", "review"}

# language equivalents (true translations only)
TRANSLATIONS = {
    "index": {"en": "index", "es": "alquiler-de-yates-miami", "pt-BR": "aluguel-de-iate-em-miami"},
    "yacht-party-miami": {"en": "yacht-party-miami", "es": "fiesta-en-yate-miami"},
}
LANG_HOME = {"en": "index", "es": "alquiler-de-yates-miami", "pt-BR": "aluguel-de-iate-em-miami"}

def url_of(old):
    return PAGES[old]["url"]

def abs_url(old):
    return SITE + PAGES[old]["url"]

def lang_target(old, lang):
    """Where the language switcher points from page `old` for language `lang`."""
    for cluster in TRANSLATIONS.values():
        if old in cluster.values():
            return cluster.get(lang, LANG_HOME[lang])
    return LANG_HOME[lang]

# ---------------------------------------------------------------- full translations (rebuild 2026-12, phase 1.4)
# Spanish lives under /es/<same path>, Brazilian Portuguese under /pt/<same path>.
# I18N_PUBLISHED = False keeps every translated page hidden: noindex, out of the sitemap, no hreflang, and the
# EN / ES / PT switcher keeps its current targets. Flip it to True once the owner has approved the text
# (REBUILD-NOTES.md), then run build_site.py and ia_migrate.py --write.
I18N_PUBLISHED = False
LANG_PREFIX = {"en": "", "es": "/es", "pt-BR": "/pt"}
LANG_DIR = {"es": "es", "pt-BR": "pt"}
# pages that exist in every language: filled by seo-tools/i18n_pages.json (written by build_site.py i18n)
_I18N_FILE = HERE / "data" / "i18n_pages.json"
I18N_PAGES = set(json.loads(_I18N_FILE.read_text(encoding="utf-8"))) if _I18N_FILE.exists() else set()
I18N_CONTEXT = False  # True while build_site.py renders a /es or /pt page, so its links stay inside that language


def lang_url(old, lang="en"):
    """URL of page `old` in `lang`. Falls back to the English URL when no translation exists or it is unpublished."""
    if lang != "en" and old in I18N_PAGES and (I18N_PUBLISHED or I18N_CONTEXT):
        u = PAGES[old]["url"]
        return LANG_PREFIX[lang] + ("" if u == "/" else u)
    return PAGES[old]["url"]


def lang_abs(old, lang="en"):
    return SITE + lang_url(old, lang)


def switch_url(old, code):
    """Where the EN / ES / PT switcher points from page `old`: the same page in that language, never a landing page."""
    if (I18N_PUBLISHED or I18N_CONTEXT) and old in I18N_PAGES:
        if code == "en":
            return PAGES[old]["url"]
        u = PAGES[old]["url"]
        return LANG_PREFIX[code] + ("" if u == "/" else u)
    return PAGES[lang_target(old, code)]["url"]


def home_url(old, lang="en"):
    if lang == "en":
        return "/"
    if (I18N_PUBLISHED or I18N_CONTEXT) and "index" in I18N_PAGES:
        return LANG_PREFIX[lang]
    return PAGES[lang_target(old, lang)]["url"]


# ---------------------------------------------------------------- WhatsApp prefill per page (existing messages kept)
DEFAULT_WA = "Hi! I'd like to book a private yacht in Miami. My date:"
WA = {
    "index": DEFAULT_WA, "booking": DEFAULT_WA, "contact": DEFAULT_WA, "about": DEFAULT_WA, "gallery": DEFAULT_WA,
    "guides": DEFAULT_WA, "404": DEFAULT_WA, "faq": DEFAULT_WA,
    "add-ons": "Hi! I'd like to add something to a yacht charter in Miami. My date and what I have in mind:",
    "privacy-policy": DEFAULT_WA, "terms": DEFAULT_WA, "cancellation-policy": DEFAULT_WA,
    "yacht": "Hi! I'd like to book one of your yachts. My date:",
    "services": "Hi! I'd like to plan a yacht experience in Miami. My date:",
    "destinations": "Hi! I'd like to plan a yacht day in Miami. My date and where I'd like to go:",
    "events": "Hi! I'd like to book a yacht for an event week in Miami. My date:",
    "yacht-party-miami": "Hi! I'd like to book a private yacht party in Miami. My date and group size:",
    "birthday-yacht-party-miami": "Hi! I'm planning a birthday yacht party in Miami. My date and group size:",
    "bachelorette-yacht-party-miami": "Hi! I'm planning a bachelorette yacht party in Miami. My date and group size:",
    "bachelor-party-yacht-miami": "Hi! I'm planning a bachelor party yacht charter in Miami. My date and group size:",
    "private-sunset-cruise-miami": "Hi! I'd like to book a private sunset cruise in Miami. My date:",
    "miami-yacht-rental-prices": "Hi! I saw your prices page and I'd like a quote. My date:",
    "corporate-yacht-charter-miami": "Hi! I'd like to plan a corporate yacht charter in Miami. Date and group size:",
    "sandbar-yacht-charter-miami": "Hi! I'd like to book a sandbar yacht charter in Miami. My date:",
    "haulover-sandbar-boat-party-miami": "Hi! I'd like a Haulover sandbar boat party. My date:",
    "boat-rental-miami": "Hi! I'd like to rent a boat with captain in Miami. My date:",
    "party-boat-rental-miami": "Hi! I'd like to rent a party boat in Miami. My date and group size:",
    "proposal-yacht-charter-miami": "Hi! I'm planning a proposal or anniversary cruise in Miami. My date:",
    "wedding-reception-yacht-miami": "Hi! I'd like to plan a wedding reception on a yacht in Miami. Our date:",
    "yacht-rental-miami-beach": "Hi! I'm staying in Miami Beach and I'd like to rent a yacht. My date:",
    "yacht-rental-brickell": "Hi! I'm in Brickell/Downtown and I'd like to rent a yacht. My date:",
    "alquiler-de-yates-miami": "¡Hola! Quiero reservar un yate privado en Miami. Mi fecha:",
    "boating-license-miami-boat-rental": DEFAULT_WA, "what-to-bring-yacht-charter-miami": DEFAULT_WA,
    "miami-sandbar-guide": DEFAULT_WA, "best-time-yacht-charter-miami": DEFAULT_WA,
    "cheap-yacht-rental-miami": "Hi! I read your cheap yacht rental guide and want to check a date.",
}
for b in FLEET:
    WA[b["old"]] = f"Hi! I'm interested in the {b['name']}. My date:"
WA.update(json.loads((HERE / "wa_new_pages.json").read_text(encoding="utf-8")))
# B-53 (2026-12): every page's WhatsApp prefill names that page, so a lead shows where it came from.
WA.update({
    "index": "Hi! I'm on your home page and I'd like to book a private yacht in Miami. My date:",
    "guides": "Hi! I was reading your Journal and I'd like to check a date for a yacht in Miami. My date:",
    "faq": "Hi! I read your FAQ page and I have a question about a yacht charter in Miami.",
    "boating-license-miami-boat-rental": "Hi! I read your boating license guide and I'd like to rent a boat with a captain in Miami. My date:",
    "what-to-bring-yacht-charter-miami": "Hi! I read your what to bring guide and I'd like to book a yacht in Miami. My date:",
    "miami-sandbar-guide": "Hi! I read your Miami sandbar guide and I'd like a sandbar charter. My date:",
    "best-time-yacht-charter-miami": "Hi! I read your best time to charter guide and I'd like to check a date. My date:",
    "gallery": "Hi! I was looking at your gallery and I'd like to book a yacht in Miami. My date:",
    "about": "Hi! I read your About page and I'd like to book a private yacht in Miami. My date:",
    "contact": "Hi! I'm on your contact page and I'd like to book a private yacht in Miami. My date:",
    "booking": "Hi! I'm on your booking page and I'd like to book a private yacht in Miami. My date:",
    "privacy-policy": "Hi! I have a question about your privacy policy.",
    "terms": "Hi! I have a question about your terms of service.",
    "cancellation-policy": "Hi! I have a question about your cancellation policy.",
    "404": "Hi! I landed on a missing page on your site and I'd like to book a private yacht in Miami. My date:",
})
# Lead bot matches this sentence only on the 50' Flybridge page. Do not reuse it elsewhere.
WA["flybridge"] = "Hi! I'm interested in the 50' Flybridge for $1,000 (4 hours)."

def wa_for(old):
    return wa_url(WA.get(old, DEFAULT_WA))


# ---------------------------------------------------------------- meta descriptions (<=155 chars, applied sitewide 2026-10-28)
DESCRIPTIONS = {
    "index": "Best yacht deals in Miami: private 4 hour charters from $1,000 on the 50' Flybridge with captain and crew included. Leave from the Miami River.",
    "yacht": "The full Miami Yacht Collective fleet: 9 private yachts and boats, 25 to 85 ft, from $1,000 on the 50' Flybridge for 4 hours with captain and crew.",
    "services": "Private yacht experiences in Miami: parties, birthdays, sunset cruises, sandbar days and corporate events. Crew included, from $1,000 on the 50' Flybridge.",
    "about": 'A small, hand-picked yacht charter fleet departing the Miami River. Direct to the captain, no platforms, no booking fees. Call or WhatsApp to book.',
    "contact": 'Call or WhatsApp (787) 664-5040, open 24/7. Private yacht charters departing the Miami River, 10 minutes from Brickell. Most bookings confirmed in minutes.',
    "booking": 'Book a private yacht in Miami direct: pick the yacht, date and group size and we confirm by WhatsApp or phone, usually in under 10 minutes. Crew included.',
    "empire": 'Charter the 85 foot Empire II in Miami: a flybridge lounge, a bright salon, cabins below and a jacuzzi, captain and crew included. From $5,000 for 4 hours.',
    "aicon": 'Charter the 75 foot Aicon in Miami: a flybridge lounge, a teak salon and cabins below deck, captain and crew included. From $3,500 for 4 hours.',
    "azimut-lchaim": "Charter the 65-foot Azimut L'chaim in Miami for yacht parties, sunset cruises and private celebrations on Biscayne Bay. From $3,000 for 4 hours with crew.",
    "anvera": 'Charter the 62-foot Anvera in Miami: a sleek, high-performance Italian yacht for day charters, sunset cruises and private events. From $1,700 for 4 hours.',
    "azimut": 'Rent the 55-foot Azimut yacht in Miami. Sleek Italian design and powerful performance, captain and crew included. From $1,600 for 4 hours. Book today.',
    "flybridge": "Private 50' flybridge yacht in Miami for $1,000 for 4 hours. Captain, mate, fuel, ice and water included. Leaves from the Miami River. Text to book.",
    "isabella": 'Charter the 50 foot Isabella in Miami: a flybridge lounge, a bow sunpad, a salon and a cabin, captain and crew included. From $1,500 for 4 hours.',
    "axopar-brabus": "Charter the 28' Axopar Brabus Edition in Miami. Premium sport boat, captain and crew included, $1,500 for 4 hours. Book with Miami Yacht Collective.",
    "yamaha-255xd": 'Rent the 25-foot Yamaha 255XD jet boat in Miami: fast, agile, captain included, from $1,500 for 4 hours. Skyline runs, sandbar days and watersports.',
    "yacht-party-miami": "Rent the whole yacht for your Miami party, no ticketed crowds. 50' Flybridge $1,000, Isabella $1,500, Aicon $3,500, Empire II $5,000 for 4 hours.",
    "party-boat-rental-miami": "Skip the shared party boat. Book your own private yacht: 4 hours from $1,000 on the 50' Flybridge with captain, crew and fuel included.",
    "birthday-yacht-party-miami": "Birthday yacht party in Miami. 50' Flybridge $1,000, Isabella $1,500, Aicon $3,500, Empire II $5,000 for 4 hours. Captain included.",
    "bachelorette-yacht-party-miami": "A private yacht for the bride and her friends only, not a shared party boat. 50' Flybridge $1,000, Isabella $1,500, Aicon $3,500, Empire II $5,000.",
    "bachelor-party-yacht-miami": "Private bachelor party yacht charters in Miami, captain and crew included: a flybridge yacht, fast sport boats. From $1,000 on the 50' Flybridge.",
    "quinceanera-yacht-party-miami": "Celebrate a quinceañera on a private yacht in Miami. The whole boat is yours, captain and crew included. From $1,000 on the 50' Flybridge for 4 hours.",
    "proposal-yacht-charter-miami": "Pop the question or celebrate your anniversary on a private yacht in Miami. Captain and crew included, 4 hours from $1,000 on the 50' Flybridge.",
    "wedding-yacht-charter-miami": "Say I do on the water. Private wedding yacht charters in Miami with captain and crew. 4 hours from $1,000 on the 50' Flybridge. The 50' Isabella is $1,500.",
    "wedding-reception-yacht-miami": "Wedding reception on a yacht in Miami. 50' Flybridge $1,000, Isabella $1,500, Aicon $3,500, Empire II $5,000 for 4 hours.",
    "private-sunset-cruise-miami": "Private sunset yacht cruise in Miami. 50' Flybridge $1,000, Isabella $1,500, Aicon $3,500, Empire II $5,000 for 4 hours.",
    "corporate-yacht-charter-miami": "Impress clients or reward your team on a private yacht in Miami. Captain and crew included, 4 hours from $1,000 on the 50' Flybridge. Call or text.",
    "family-yacht-charter-miami": "Private family yacht charters in Miami: children welcome, children's life jackets on board, calm Biscayne Bay routes. From $1,000 on the 50' Flybridge.",
    "yacht-photoshoot-miami": 'Rent a private yacht in Miami for a photo shoot, video shoot or content day. Commercial shoots welcome; skyline and open-water backdrops. From $1,500.',
    "yacht-charter-before-cruise-miami": "Sailing from PortMiami? Spend the day before or after your cruise on a private yacht: board near downtown, from $1,000 on the 50' Flybridge.",
    "sandbar-yacht-charter-miami": "Private yacht to Nixon's Sandbar. 50' Flybridge $1,000, Isabella $1,500, Aicon $3,500, Empire II $5,000. Captain and crew included.",
    "haulover-sandbar-boat-party-miami": "Haulover sandbar boat party on a private yacht. 50' Flybridge $1,000, Isabella $1,500, Aicon $3,500, Empire II $5,000.",
    "star-island-boat-tour-miami": "Skip the crowded tour boat. See the Star Island celebrity homes from your own private yacht. 4 hours from $1,000 on the 50' Flybridge.",
    "yacht-rental-miami-beach": "Staying in Miami Beach? Your private yacht leaves from the Miami River with captain and crew included. 4 hours from $1,000 on the 50' Flybridge.",
    "south-beach-yacht-rental": "South Beach yacht rental on Biscayne Bay. 4 hours with captain: Flybridge $1,000, Isabella $1,500, Aicon $3,500, Empire II $5,000.",
    "yacht-rental-brickell": "Private yacht charters 10 minutes from Brickell: board on the Miami River and cruise past the skyline into Biscayne Bay. From $1,000 on the 50' Flybridge.",
    "art-basel-yacht-charter-miami": "Private yacht charters for Art Basel Miami Beach week, captain and crew included. From $1,000 on the 50' Flybridge for 4 hours.",
    "new-years-eve-yacht-miami": "Ring in 2027 on your own private yacht in Miami. Fireworks views on Dec 31, captain and crew included. Ask for the New Year's rate.",
    "spring-break-yacht-miami": "Your own private yacht for Miami Music Week and Ultra weekend, March 22 to 28, 2027. Captain and crew included. From $1,000 on the 50' Flybridge.",
    "miami-grand-prix-yacht-charter": "Private yacht charters for Miami Grand Prix weekend in early May: your own yacht with captain and crew on Biscayne Bay from $1,000 on the 50' Flybridge.",
    "miami-yacht-rental-prices": "Real 2026 prices for 4 hours: 50' Flybridge $1,000, 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000. Captain and crew included. Text to book.",
    "boat-rental-miami": "Rent a private boat in Miami with captain and crew included, so no boating license needed. 4 hours from $1,000 on the 50' Flybridge. Text to book.",
    "boating-license-miami-boat-rental": "No license needed with a captain: the 50' Flybridge is $1,000 for 4 hours. Driving a boat or jet ski yourself in Florida? See who needs the card.",
    "cheap-yacht-rental-miami": "Looking for a cheap yacht rental in Miami? See what $1,000 gets you for 4 hours, what to ask any operator and how to keep the price low. Text to book.",
    "what-to-bring-yacht-charter-miami": 'The packing list for a Miami yacht charter: what to wear, which sunscreen to use, what shoes work on deck and what to leave at the dock.',
    "miami-sandbar-guide": "Where to find Nixon's Sandbar, Haulover and Stiltsville by private yacht. Sandbar charters in Miami from $1,000 on the 50' Flybridge, captain included.",
    "best-time-yacht-charter-miami": 'When to book a yacht in Miami: dry season versus summer, weekdays versus weekends, how to time a sunset cruise. Month-by-month weather and sell-out dates.',
    "alquiler-de-yates-miami": "Precios reales por 4 horas: Flybridge 50' $1,000, Isabella 50' $1,500, Aicon 75' $3,500, Empire II 85' $5,000. Capitán y tripulación incluidos. WhatsApp.",
    "fiesta-en-yate-miami": 'Fiesta en yate privado en Miami: cumpleaños, despedidas, quinceañeras y celebraciones. El yate completo para su grupo, capitán incluido, desde $1,000.',
    "aluguel-de-iate-em-miami": 'Aluguel de iate e lancha em Miami com capitão e tripulação inclusos. 9 embarcações de 25 a 85 pés, passeios privativos de 4 horas, a partir de $1,000.',
}
OWNER_LENGTH = {
    # B-07 (2026-12-10): these two destination metas are the 160-character brief text.
    "yacht-rental-miami-beach",
    "south-beach-yacht-rental",
}
for _k, _v in DESCRIPTIONS.items():
    assert len(_v) <= 155 or _k in OWNER_LENGTH, (_k, len(_v))

# ---------------------------------------------------------------- link rewriting
OG_RENAMES = {  # old photos/og/<name>.jpg -> new name (keeps every card next to its page basename)
    "yacht": "yachts", "services": "experiences", "miami-yacht-rental-prices": "prices", "booking": "book",
}
for b in FLEET:
    OG_RENAMES[b["old"]] = b["slug"]

def og_card(old):
    return f"{SITE}/photos/og/{OG_RENAMES.get(old, old)}.jpg"

_HREF_RE = re.compile(r'(href|action)="([^"#?]*?)\.html(#[^"]*)?"')
_ABS_RE = re.compile(r'https://miamiyachtcollective\.com/([a-z0-9-]+)\.html(#[a-zA-Z0-9-]*)?')
_ASSET_RE = re.compile(r'(["\'(,])(css|js|images|photos|videos)/')
_ROOT_FILES = ("favicon.ico", "favicon-32x32.png", "favicon-16x16.png", "apple-touch-icon.png", "site.webmanifest", "icon-192.png", "icon-512.png")

def _map_old(name, frag):
    if name == "index":
        return "/"
    if name == "services" and frag == "#events":
        return "/events"
    if name in PAGES:
        return PAGES[name]["url"] + (frag or "")
    return None

def rewrite_links(s):
    """Old relative hrefs, old absolute URLs, relative asset paths and tel: links -> final form."""
    def href(m):
        attr, name, frag = m.group(1), m.group(2), m.group(3) or ""
        if "/" in name or name.startswith("http"):
            return m.group(0)
        new = _map_old(name, frag)
        if new is None:
            return m.group(0)
        if name == "services" and frag == "#events":
            return f'{attr}="{new}"'
        return f'{attr}="{new}"'
    s = _HREF_RE.sub(href, s)
    s = re.sub(r'href="index\.html"', 'href="/"', s)
    def absu(m):
        new = _map_old(m.group(1), m.group(2) or "")
        return (SITE + new) if new else m.group(0)
    s = _ABS_RE.sub(absu, s)
    s = s.replace("https://miamiyachtcollective.com/index.html", SITE + "/")
    s = _ASSET_RE.sub(lambda m: m.group(1) + "/" + m.group(2) + "/", s)
    for f in _ROOT_FILES:
        s = s.replace(f'href="{f}"', f'href="/{f}"')
    s = s.replace("tel:7876645040", "tel:+17876645040")
    # share cards that moved with their page
    for old, new in OG_RENAMES.items():
        s = s.replace(f"/photos/og/{old}.jpg", f"/photos/og/{new}.jpg")
    return s

def section_crumb(old):
    """Breadcrumb trail (list of (label, url)) for a page, hub included."""
    p = PAGES[old]
    trail = [("Home", "/")]
    hub = {"yachts": "yacht", "experiences": "services", "destinations": "destinations", "events": "events", "guides": "guides"}.get(p["section"])
    if hub and hub != old:
        trail.append((PAGES[hub]["label"], PAGES[hub]["url"]))
    if old != "index":
        trail.append((p["crumb"], p["url"]))
    return trail

# ---------------------------------------------------------------- hub children
def children(section):
    return [k for k, p in PAGES.items() if p["section"] == section and p["file"] != f"{section}/index.html"]

if __name__ == "__main__":
    for k, p in PAGES.items():
        print(f"{k:38} -> {p['url']:45} {p['file']}")
