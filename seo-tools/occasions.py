# -*- coding: utf-8 -*-
"""Occasion and destination pages that publish only the three offers.

The 50' Isabella ($1,500), the 75' Aicon ($3,500) and the 85' Empire II ($5,000).
Owner-confirmed 2026-12-03: those rates are 4 hours and include the captain,
crew, fuel, taxes and fees. Confirmed 2026-12-08: every listed rate is for a
4 hour private charter. Do not claim another length costs the same, and do not
publish a price for any other length. Jet skis
are $150 extra on regular dates. Owner-confirmed 2026-12-09 (OQ-21): all three include ice, towels, floaties and a Bluetooth sound system; guests bringing alcohol is confirmed
only on the 50' Isabella. All three board at 668 NW North River Dr.

build_site.py writes the files. generate_pages.py skips SLUGS so the legacy
landing generator cannot put the old copy back.
"""
from __future__ import annotations

import ia
import chrome

SLUGS = (
    "party-boat-rental-miami",
    "sandbar-yacht-charter-miami",
    "haulover-sandbar-boat-party-miami",
    "private-sunset-cruise-miami",
    "birthday-yacht-party-miami",
    "wedding-yacht-charter-miami",
    "wedding-reception-yacht-miami",
    "star-island-boat-tour-miami",
    "bachelorette-yacht-party-miami",
)

OFFERS = (
    ("flybridge", "50' Flybridge", 1000),
    ("isabella", "50' Isabella", 1500),
    ("aicon", "75' Aicon", 3500),
    ("empire", "85' Empire II", 5000),
)

DOCK = "668 NW North River Dr, Miami, FL 33136"

PRICE_P = (
    '<p class="myc-note">'
    'The <a href="/yachts/50-flybridge">50\' Flybridge</a> is $1,000 for 4 hours, '
    'with a licensed captain and mate, fuel, ice and water. '
    'The <a href="/yachts/50-isabella">50\' Isabella</a> is $1,500, '
    'the <a href="/yachts/75-aicon">75\' Aicon</a> is $3,500, and the '
    '<a href="/yachts/85-empire">85\' Empire II</a> is $5,000. '
    "Those three rates are for 4 hours and include the captain, crew, fuel, taxes and fees, ice, towels, floaties and a Bluetooth sound system. "
    'Want more than 4 hours? <a href="/contact">Contact us</a> and we will set it up. '
    'Jet skis are $150 extra on regular dates.</p>'
)

INCLUDED = """
<ul class="myc-check">
<li>Licensed captain and crew</li>
<li>Fuel, taxes and fees</li>
<li>Ice, towels, floaties and a Bluetooth sound system</li>
<li>4 hour private charter</li>
<li>Children's life jackets on board</li>
<li>The same price on regular dates and event weeks. New Year's Eve and New Year's Day are priced separately.</li>
<li>Booking in English and Spanish, 24 hours a day</li>
</ul>
<p>Guests may bring alcohol on the 50' Isabella. Ask about bringing drinks on the 75' Aicon and the 85' Empire II when you book. We will only confirm what is actually on that yacht.</p>
<p>These three yachts board at 668 NW North River Dr, Miami, FL 33136, on the Miami River. The dock is about 10 minutes from Brickell and about 15 minutes from Miami Beach. We do not pick up at another marina.</p>
""".strip()

GALLERY = {
    "party": [
        ("photos/50-isabella/isabella50-04-800.webp", "Flybridge lounge of the 50' Isabella, with blue and white seating"),
        ("photos/aicon-75/aicon75-05-800.webp", "Flybridge lounge of the 75' Aicon, with orange cushions and a table"),
        ("photos/empire-85/empire85-03-800.webp", "Outdoor dining table on the 85' Empire II facing the shoreline"),
        ("photos/50-isabella/isabella50-10-800.webp", "Swim platform and stern of the 50' Isabella"),
    ],
    "sandbar": [
        ("photos/50-isabella/isabella50-02-800.webp", "The 50' Isabella on Biscayne Bay, seen from above"),
        ("photos/aicon-75/aicon75-02-800.webp", "Aerial view of the 75' Aicon at anchor on the water"),
        ("photos/empire-85/empire85-04-800.webp", "Aerial view of the 85' Empire II on the water"),
        ("photos/50-isabella/isabella50-06-800.webp", "Stern of the 50' Isabella while cruising"),
    ],
    "haulover": [
        ("photos/50-isabella/isabella50-07-800.webp", "View over the bow of the 50' Isabella toward downtown Miami"),
        ("photos/aicon-75/aicon75-01-800.webp", "The 75' Aicon cruising with the Miami skyline behind"),
        ("photos/empire-85/empire85-02-800.webp", "The 85' Empire II running past the Miami skyline"),
        ("photos/50-isabella/isabella50-02-800.webp", "The 50' Isabella on Biscayne Bay, seen from above"),
    ],
    "sunset": [
        ("photos/aicon-75/aicon75-03-800.webp", "The 75' Aicon at sunset with the Miami skyline behind"),
        ("photos/empire-85/empire85-07-800.webp", "Bow sunpads of the 85' Empire II"),
        ("photos/50-isabella/isabella50-03-800.webp", "Bow of the 50' Isabella with the Miami skyline behind"),
        ("photos/empire-85/empire85-06-800.webp", "The 85' Empire II with the downtown Miami skyline"),
    ],
    "birthday": [
        ("photos/50-isabella/isabella50-01-800.webp", "Aerial view of the 50' Isabella with guests on the flybridge"),
        ("photos/aicon-75/aicon75-10-800.webp", "Dining table in the salon of the 75' Aicon"),
        ("photos/empire-85/empire85-08-800.webp", "Guests standing on the bow of the 85' Empire II"),
        ("photos/50-isabella/isabella50-05-800.webp", "Salon of the 50' Isabella, with a sofa and a TV"),
    ],
    "wedding": [
        ("photos/aicon-75/aicon75-10-800.webp", "Dining table in the salon of the 75' Aicon"),
        ("photos/empire-85/empire85-05-800.webp", "Salon of the 85' Empire II, with white seating"),
        ("photos/50-isabella/isabella50-03-800.webp", "Bow of the 50' Isabella with the Miami skyline behind"),
        ("photos/empire-85/empire85-09-800.webp", "Aft dining deck of the 85' Empire II"),
    ],
    "reception": [
        ("photos/empire-85/empire85-09-800.webp", "Aft dining deck of the 85' Empire II"),
        ("photos/empire-85/empire85-03-800.webp", "Outdoor dining table on the 85' Empire II facing the shoreline"),
        ("photos/aicon-75/aicon75-10-800.webp", "Dining table in the salon of the 75' Aicon"),
        ("photos/50-isabella/isabella50-04-800.webp", "Flybridge lounge of the 50' Isabella, with blue and white seating"),
    ],
    "star": [
        ("photos/50-isabella/isabella50-07-800.webp", "View over the bow of the 50' Isabella toward downtown Miami"),
        ("photos/aicon-75/aicon75-06-800.webp", "The 75' Aicon with the Miami skyline across the water"),
        ("photos/empire-85/empire85-06-800.webp", "The 85' Empire II with the downtown Miami skyline"),
        ("photos/50-isabella/isabella50-03-800.webp", "Bow of the 50' Isabella with the Miami skyline behind"),
    ],
    "bachelorette": [
        ("photos/50-isabella/isabella50-04-800.webp", "Flybridge lounge of the 50' Isabella, with blue and white seating"),
        ("photos/aicon-75/aicon75-09-800.webp", "Salon of the 75' Aicon, with white sofas"),
        ("photos/empire-85/empire85-14-800.webp", "Flybridge lounge of the 85' Empire II"),
        ("photos/empire-85/empire85-03-800.webp", "Outdoor dining table on the 85' Empire II facing the shoreline"),
    ],
}


def _forbid_dashes(text, where):
    banned = ("\u2014", "\u2013") + tuple("&" + name + ";" for name in ("mdash", "ndash", "#8212", "#8211"))
    for bad in banned:
        if bad in text:
            raise SystemExit(f"dash in {where}")


def _core_faq(cost_q, cost_a, extra):
    return [
        (cost_q, cost_a),
        (
            "What is included in the price?",
            "The captain, the crew, fuel, taxes and fees, ice, towels, floaties and a Bluetooth sound system. The published rate is for 4 hours. "
            "Jet skis are $150 extra on regular dates.",
        ),
        (
            "Can we bring drinks, and is there ice?",
            "Ice, towels, floaties and a Bluetooth sound system are included on the 50' Isabella, the 75' Aicon and the 85' Empire II. "
            "Guests may bring alcohol on the 50' Isabella. "
            "For the 75' Aicon and the 85' Empire II, ask about bringing drinks when you book. "
            "We will only tell you what is actually on that yacht.",
        ),
        (
            "Where do we leave from?",
            f"From {DOCK}, for the 50' Isabella, the 75' Aicon and the 85' Empire II. "
            "That is the Miami River dock, about 10 minutes from Brickell and about 15 minutes from Miami Beach. "
            "We do not pick up at another marina.",
        ),
    ] + extra


def _offers_ld(page_name, desc, image_path, service_type=None):
    offers = []
    for old, name, price in OFFERS:
        url = "https://miamiyachtcollective.com/yachts/" + ia.FLEET_BY_OLD[old]["slug"]
        if old == "flybridge":
            offer_desc = "Licensed captain and mate, fuel, ice and water included."
        else:
            offer_desc = "Captain, crew, fuel, taxes and fees, ice, towels, floaties and a Bluetooth sound system included."
        offers.append({
            "@type": "Offer",
            "name": f"{name}, 4 hour private charter",
            "price": str(price),
            "priceCurrency": "USD",
            "url": url,
            "description": offer_desc,
        })
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": page_name,
        "serviceType": service_type or page_name,
        "description": desc,
        "image": "https://miamiyachtcollective.com/" + image_path,
        "provider": {"@id": "https://miamiyachtcollective.com/#business"},
        "areaServed": {"@type": "City", "name": "Miami"},
        "availableChannel": {
            "@type": "ServiceChannel",
            "servicePhone": {"@type": "ContactPoint", "telephone": ia.PHONE_SCHEMA, "contactType": "reservations"},
        },
        "offers": {
            "@type": "AggregateOffer",
            "priceCurrency": "USD",
            "lowPrice": "1000",
            "highPrice": "5000",
            "offerCount": 4,
            "offers": offers,
        },
    }


def _gallery(key, dims):
    bits = []
    for src, alt in GALLERY[key]:
        w, h = dims(src)
        bits.append(
            f'<img src="/{src}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{chrome.esc(alt)}">'
        )
    return '<div class="myc-gallery">\n' + "\n".join(bits) + "\n</div>"


def _chips(pairs):
    items = "".join(f'<li><a href="{href}">{chrome.esc(label)}</a></li>' for href, label in pairs)
    return f"<h2>Keep planning</h2>\n<ul class=\"myc-chips\">{items}</ul>"


def _page(bs, spec):
    old = spec["old"]
    _forbid_dashes(spec["title"], old + " title")
    _forbid_dashes(spec["desc"], old + " desc")
    _forbid_dashes(spec["body"], old + " body")
    bs.check_lengths(spec["title"], spec["desc"])
    faq = spec["faq"]
    for q, a in faq:
        _forbid_dashes(q, old)
        _forbid_dashes(a, old)
    trail = ia.section_crumb(old)
    head = "\n".join([
        chrome.jsonld(_offers_ld(spec["service"], spec["desc"], spec["image"], spec.get("service_type"))),
        bs.breadcrumb_jsonld(trail),
        bs.faq_jsonld(faq),
        chrome.org_jsonld(),
    ])
    doc = chrome.shell(
        old,
        title=spec["title"],
        desc=spec["desc"],
        body=spec["body"],
        head_extra=head,
        og_alt=spec["og_alt"],
    )
    _forbid_dashes(spec["body"], old)
    bs.write(old, doc)


def _shell_body(bs, old, h1, lede, kicker, gallery_key, story, faq, chips, after_included="", after_price=""):
    gal = _gallery(gallery_key, bs.dims)
    # Only pages that pass after_included or after_price get extra markup.
    tail = "\n" + after_included if after_included else ""
    price_note = "\n" + after_price if after_price else ""
    return f"""
      {bs.hero(old, h1, lede, [("50' Flybridge", "$1,000"), ("50' Isabella", "$1,500"), ("75' Aicon", "$3,500"), ("85' Empire II", "$5,000")], "Check availability", kicker=kicker)}
      <section class="myc-section myc-on-light">
        <div class="myc-wrap">
          <div class="myc-prose">
            <h2>The three charters</h2>
            {PRICE_P}{price_note}
          </div>
          {chrome.cards(["isabella", "aicon", "empire"])}
        </div>
      </section>
      <section class="myc-section">
        <div class="myc-wrap myc-prose">
          {story}
          <h2>What you are looking at</h2>
          {gal}
          <h2>What the rate includes</h2>
          {INCLUDED}{tail}
        </div>
      </section>
      <section class="myc-section myc-section-ivory">
        <div class="myc-wrap myc-prose">
          {bs.faq_block(faq)}
          {_chips(chips)}
          <p>Start from the <a href="/">homepage</a>, or compare every rate on <a href="/prices">the prices page</a>.</p>
          {chrome.cta_band("Check a date", "Call or WhatsApp (787) 664-5040. We answer 24 hours a day, in English and Spanish.", old)}
        </div>
      </section>
"""


def build_all(only=None):
    import build_site as bs

    home = ("/", "Home")
    prices = ("/prices", "Prices")
    boats = [
        ("/yachts/50-isabella", "50' Isabella"),
        ("/yachts/75-aicon", "75' Aicon"),
        ("/yachts/85-empire", "85' Empire II"),
    ]
    pages = []

    pages.append(dict(
        old="party-boat-rental-miami",
        title="Miami Party Boat? Skip the Crowd, Rent a Private Yacht",
        desc="Skip the shared party boat. Book your own private yacht: 4 hours from $1,000 with captain, crew and fuel included. Planning NYE or a birthday? Text us.",
        service="Party boat rental in Miami",
        image=GALLERY["party"][0][0],
        og_alt="Flybridge of the 50' Isabella, a private party boat in Miami",
        h1="Party Boat Rental in Miami",
        kicker="Private boat, your group only",
        lede="A party boat in Miami should be your boat. These charters are private: your group, a captain and crew, and no strangers who bought a ticket. Pick the 50' Isabella, the 75' Aicon, or the 85' Empire II.",
        gallery="party",
        story="""
          <h2>Private, not a ticketed party boat</h2>
          <p>Ticketed party boats sell seats. You share the deck, the music and the schedule with whoever else bought a ticket that afternoon. A charter here is the opposite. The boat is yours for the hours you book, the guest list is yours, and the captain follows the plan you make when you book.</p>
          <p>Tell us the date, whether you want a swim stop, and whether the point is the skyline or the sandbar. The usual afternoon leaves the Miami River, runs into Biscayne Bay, and stops at Nixon's Sandbar when you want time in the water. Nixon's is the close sandbar, off Key Biscayne. If you want the north bay instead, book the <a href="/destinations/haulover-sandbar-boat-party-miami">Haulover sandbar boat party</a> as its own day.</p>
          <h2>How the afternoon goes</h2>
          <ol class="myc-timeline">
            <li><span class="t">Board</span><strong>Miami River dock</strong><p>Meet at 668 NW North River Dr. The first stretch runs under the bridges and past the Brickell towers.</p></li>
            <li><span class="t">Bay</span><strong>Skyline and the islands</strong><p>The river opens into Biscayne Bay. Star Island and the downtown skyline are the first views, and the pace is yours.</p></li>
            <li><span class="t">Water</span><strong>A swim stop, if you want one</strong><p>Nixon's Sandbar is the usual stop: shallow water off Key Biscayne, next to the boat. Say so when you book and the captain plans the tide.</p></li>
            <li><span class="t">Back</span><strong>The same dock</strong><p>The charter ends where it started.</p></li>
          </ol>
          <p>For a celebration with a cake and a route built around one person, see <a href="/experiences/birthday-yacht-party-miami">birthday yacht parties</a>. This page is the private boat itself. For the party written up on its own, see a <a href="/experiences/yacht-party-miami">yacht party in Miami</a>.</p>
        """,
        faq=_core_faq(
            "How much is a party boat rental in Miami?",
            "The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
            "The 50' Flybridge includes a licensed captain and mate, fuel, ice and water. The Isabella, Aicon and Empire II rates include the captain, crew, fuel, taxes and fees.",
            [("Is this a shared party boat?",
              "No. The charter is private. Your group is the only group on board, and the boat is not sold by the seat.")],
        ),
        after_price="""          <p>Want a private party boat for less? The <a href="/yachts/50-flybridge">50' Flybridge</a> is $1,000 for 4 hours. Read <a href="/guides/cheap-yacht-rental-miami">our guide to renting a yacht in Miami on a budget</a>.</p>""",
        chips=[home, prices, ("/experiences/yacht-party-miami", "Yacht parties"),
               ("/experiences/birthday-yacht-party-miami", "Birthdays"),
               ("/experiences/bachelorette-yacht-party-miami", "Bachelorette party boats"),
               ("/destinations/sandbar-yacht-charter-miami", "Nixon's sandbar"),
               ("/destinations/haulover-sandbar-boat-party-miami", "Haulover sandbar")] + boats,
    ))

    pages.append(dict(
        old="sandbar-yacht-charter-miami",
        title="Miami Sandbar Yacht Charter | From $1,000",
        desc="Sandbar yacht charter in Miami at Nixon's Sandbar, off Key Biscayne. 50' Flybridge $1,000, 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000, from the Miami River.",
        service="Miami sandbar yacht charter",
        image=GALLERY["sandbar"][0][0],
        og_alt="The 50' Isabella on Biscayne Bay, the boat for a Miami sandbar charter",
        h1="Miami Sandbar Yacht Charter",
        kicker="Nixon's Sandbar, from the river",
        lede="The sandbar day most charters make is Nixon's Sandbar, a shallow stretch off Key Biscayne. It is the closest sandbar to the Miami River dock, which is why it is the swim stop on a south-bay afternoon. You board at the river, not at the sandbar.",
        gallery="sandbar",
        story="""
          <h2>Nixon's is the close one</h2>
          <p>Nixon's Sandbar sits off Key Biscayne, in the south part of Biscayne Bay. The water is shallow enough to stand in beside the boat, with the skyline behind you. Stiltsville, the wooden houses on pilings at the southern tip of Key Biscayne, is the longer version of the same south-bay day. You see the houses from the water. Pairing both with a long swim is a farther trip, so tell the captain if you want both and take the 4 hours.</p>
          <p>Haulover Sandbar is the other end of the bay, just inside Haulover Inlet beside Haulover Park. It is a different day, not a second stop on a Nixon's charter. The <a href="/destinations/haulover-sandbar-boat-party-miami">Haulover sandbar boat party</a> page is that trip. The <a href="/guides/miami-sandbar-guide">Miami sandbar guide</a> compares Nixon's, Haulover and Stiltsville.</p>
          <h2>How a sandbar charter goes</h2>
          <ol class="myc-timeline">
            <li><span class="t">Board</span><strong>Miami River dock</strong><p>668 NW North River Dr. The ride down the river is the start of the day, not a transfer to a second pickup.</p></li>
            <li><span class="t">South</span><strong>Key Biscayne and the skyline</strong><p>The captain runs south into the bay. Nixon's is the stop on most of these charters because it is the closest sandbar to the dock.</p></li>
            <li><span class="t">Anchor</span><strong>Time in the water</strong><p>Lower water means more sand to stand on. The captain times the stop around the tide. Weekends are busy. Monday to Thursday is quieter.</p></li>
            <li><span class="t">Back</span><strong>The river dock</strong><p>The charter ends at the same dock. Ask how the tide that day fits the ride and the swim into the 4 hours.</p></li>
          </ol>
          <h2>Sandbar boat rental in Miami: what you are booking</h2>
          <p>Some boat rentals in Miami are self-drive: you take the wheel, and Florida's boating safety rules apply to you. The charters on this page work differently. Each one comes with a captain and crew, the charter is private, and the boat is yours for 4 hours. Everything starts at $1,000: the 50' Isabella is $1,500, the 75' Aicon is $3,500 and the 85' Empire II is $5,000. The price is for the whole boat, not per person.</p>
          <p>That also settles the license question. Florida requires anyone born on or after January 1, 1988 to complete an approved boating safety course and carry a Boating Safety Education ID Card to drive a boat with an engine of 10 horsepower or more. The rule applies to the person driving. On these charters the captain drives, so nobody in your group needs the card. Our guide to <a href="/guides/boating-license-miami-boat-rental">boating licenses for a Miami boat rental</a> covers the self-drive rules, visitors and jet skis.</p>
          <h2>Which boat for a sandbar day</h2>
          <p>All three charters run the same 4 hour day: down the Miami River, south into Biscayne Bay and, on most of these charters, an anchor stop at Nixon's Sandbar. The difference is the boat.</p>
          <ul>
<li><strong>50' Isabella, $1,500 for 4 hours:</strong> a 50 foot flybridge yacht with a bow sunpad, a salon and a cabin below deck.</li>
<li><strong>75' Aicon, $3,500 for 4 hours:</strong> a 75 foot flybridge yacht with a teak salon and two cabins below deck.</li>
<li><strong>85' Empire II, $5,000 for 4 hours:</strong> 85 feet, with a flybridge and a jacuzzi on board.</li>
          </ul>
          <p>Compare the three side by side on <a href="/prices">our Miami yacht rental prices</a>, or send us your date from the <a href="/book">booking page</a> and we will check which yacht is open that day.</p>
          <h2>Getting ready for the sandbar</h2>
          <p>The sandbar sits in open water in Biscayne Bay and can only be reached by boat, so anything you want for the afternoon comes with you. A swimsuit worn under your clothes, lotion sunscreen rather than spray, polarized sunglasses and a hat that fits tight cover most of it. Towels are provided on board the 50' Isabella, the 75' Aicon and the 85' Empire II, and guests may bring their own if they like. Wear soft-soled sandals to the dock, since most guests go barefoot on board. The full list is in <a href="/guides/what-to-bring-yacht-charter-miami">what to bring on a yacht charter in Miami</a>, and the season and sunset times by month are in <a href="/guides/best-time-yacht-charter-miami">the best time for a Miami yacht charter</a>.</p>
        """,
        faq=_core_faq(
            "How much is a sandbar yacht charter in Miami?",
            "The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
            "The 50' Flybridge includes a licensed captain and mate, fuel, ice and water. The Isabella, Aicon and Empire II rates include the captain, crew, fuel, taxes and fees.",
            [("Do you pick us up at the sandbar?",
              "No. Every charter boards at 668 NW North River Dr on the Miami River. The sandbar is a stop on the water, not a second dock."),
             ("Do I need a boating license for a sandbar boat rental?",
              "No. A captain drives the boat on every charter on this page, so nobody in your group needs a license or a Florida Boating Safety Education ID Card. Florida requires that card only for the person driving, if they were born on or after January 1, 1988 and the boat has an engine of 10 horsepower or more."),
             ("Is the price per person or for the whole boat?",
              "For the whole boat. The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500 and the 85' Empire II is $5,000, each for a 4 hour private charter. Splitting the cost across your group does not change the rate."),
             ("Can we visit Haulover Sandbar or Stiltsville on the same charter?",
              "Haulover Sandbar is at the other end of Biscayne Bay, so it is its own day rather than a second stop on a Nixon's charter. Stiltsville is the longer version of the south bay day. Tell the captain if you want Stiltsville and Nixon's together, and ask whether both fit in the 4 hours."),
             ("What should we bring for a day at the sandbar?",
              "A swimsuit under your clothes, lotion sunscreen rather than spray, polarized sunglasses and a hat that fits tight. Towels are provided on board the 50' Isabella, the 75' Aicon and the 85' Empire II, and guests may bring their own if they like. Wear soft-soled sandals to the dock, since most guests go barefoot on board. The sandbar can only be reached by boat, so anything you want for the afternoon comes with you.")],
        ),
        chips=[home, prices, ("/destinations/haulover-sandbar-boat-party-miami", "Haulover sandbar"),
               ("/guides/miami-sandbar-guide", "Sandbar guide"),
               ("/experiences/party-boat-rental-miami", "Party boats"),
               ("/experiences/birthday-yacht-party-miami", "Birthdays")] + boats,
    ))

    pages.append(dict(
        old="haulover-sandbar-boat-party-miami",
        title="Haulover Sandbar Boat Party Miami | $1,500",
        desc="Haulover sandbar boat party on a private yacht. Board at 668 NW North River Dr. 50' Flybridge $1,000, 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000.",
        service="Haulover sandbar boat party in Miami",
        image=GALLERY["haulover"][0][0],
        og_alt="Bow of the 50' Isabella, the boat for a Haulover sandbar day",
        h1="Haulover Sandbar Boat Party in Miami",
        kicker="North bay, from the river dock",
        lede="Haulover Sandbar is the north-bay gathering spot, just inside Haulover Inlet beside Haulover Park. A private charter can take your group there from the Miami River dock. It is its own day, not a stop you add to a Nixon's Sandbar afternoon, and we do not pick up at Haulover Park.",
        gallery="haulover",
        story="""
          <h2>What Haulover actually is</h2>
          <p>Haulover sits at the north end of Biscayne Bay, the opposite end from Nixon's Sandbar and Stiltsville. Boats come over from Sunny Isles, Aventura and North Miami. The sand is at its best around low tide. You are in the water beside your own boat, not on a beach concession.</p>
          <p>The ride starts at 668 NW North River Dr and runs north. Because Haulover is the far end of the bay from the dock, plan it as the day rather than as one stop among several. Your captain will say how the hours split between the ride and the time at anchor, and whether the tide that day puts sand under your feet. If the conditions are wrong for Haulover, the captain will say so before you leave the dock. The <a href="/guides/miami-sandbar-guide">sandbar guide</a> describes the spot. The <a href="/destinations/sandbar-yacht-charter-miami">Nixon's sandbar charter</a> is the closer swim if you would rather stay in the south bay.</p>
          <h2>How to plan the day</h2>
          <ol class="myc-timeline">
            <li><span class="t">Board</span><strong>Miami River, not Haulover Park</strong><p>Everyone meets at 668 NW North River Dr, Miami, FL 33136. There is no pickup at the inlet or the park.</p></li>
            <li><span class="t">North</span><strong>Up the bay</strong><p>The captain runs north toward Haulover Inlet. This is the whole trip, so it is not combined with Nixon's or Stiltsville.</p></li>
            <li><span class="t">Tide</span><strong>Time at the sandbar</strong><p>Low tide is when the sand shows. The 4 hour charter leaves time in the water after the ride north.</p></li>
            <li><span class="t">Back</span><strong>The same dock</strong><p>The charter ends on the Miami River, where it started.</p></li>
          </ol>
        """,
        faq=_core_faq(
            "How much is a Haulover sandbar boat party?",
            "The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
            "The 50' Flybridge includes a licensed captain and mate, fuel, ice and water. The Isabella, Aicon and Empire II rates include the captain, crew, fuel, taxes and fees. "
            "For Haulover, the 4 hour charter leaves time at the sandbar after the ride north.",
            [("Do you pick up at Haulover?",
              "No. The charter boards at 668 NW North River Dr, Miami, FL 33136, and Haulover is the place you cruise to. It is not a second pickup point.")],
        ),
        chips=[home, prices, ("/destinations/sandbar-yacht-charter-miami", "Nixon's sandbar"),
               ("/guides/miami-sandbar-guide", "Sandbar guide"),
               ("/experiences/party-boat-rental-miami", "Party boats"),
               ("/destinations/star-island-boat-tour-miami", "Star Island")] + boats,
    ))

    pages.append(dict(
        old="private-sunset-cruise-miami",
        title="Sunset Yacht Cruise Miami | Private from $1,000",
        desc="Private sunset yacht cruise in Miami, your group only. 50' Flybridge $1,000, 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000 for a 4 hour private charter.",
        service="Private sunset yacht cruise in Miami",
        image=GALLERY["sunset"][0][0],
        og_alt="The 75' Aicon at sunset with the Miami skyline",
        h1="Private Sunset Cruise in Miami",
        kicker="Your group, the golden hour",
        lede="A sunset yacht cruise in Miami is a private charter timed for the hour the light drops over the skyline and the islands. It is not a ticketed sunset tour.",
        gallery="sunset",
        story="""
          <h2>The hour, and the boat</h2>
          <p>The captain sets the departure so you are on the bay while the light is good. Summer sunsets are later. Winter sunsets are earlier. Tell us the date and we will name the boarding time. The route is the river, the downtown skyline, and the islands. Star Island is the natural loop if you want houses as well as light. The <a href="/destinations/star-island-boat-tour-miami">Star Island boat tour</a> is that same water, written up on its own.</p>
          <p>The 50' Isabella has an open flybridge and a bow for the view. The 75' Aicon has a salon to step into when the breeze picks up, and a flybridge for the sky. The 85' Empire II has bow sunpads, an aft deck and a jacuzzi on board. None of the three is a shared sunset boat.</p>
          <h2>How the evening goes</h2>
          <ol class="myc-timeline">
            <li><span class="t">Time</span><strong>Board for the light</strong><p>We set the clock from the sunset, not from a fixed afternoon template. Call with the date.</p></li>
            <li><span class="t">Out</span><strong>River to the bay</strong><p>From 668 NW North River Dr, under the bridges, and into the bay with the skyline in front of you.</p></li>
            <li><span class="t">Light</span><strong>Skyline and the islands</strong><p>The slow part of the charter. Star, Palm and Hibiscus if you want the houses. The captain is happy to point things out. It is not a scripted tour.</p></li>
            <li><span class="t">Back</span><strong>The dock after the light</strong><p>The 4 hour charter covers the sunset and leaves time for a swim before the light goes.</p></li>
          </ol>
          <p>Proposals and anniversaries use this same timing. See <a href="/experiences/proposal-yacht-charter-miami">proposal yacht charters</a> if that is the reason for the cruise. A wedding cruise timed for this light is on the <a href="/experiences/wedding-reception-yacht-miami">wedding reception page</a>, and vows on board are under <a href="/experiences/wedding-yacht-charter-miami">wedding yacht rentals in Miami</a>.</p>
        """,
        faq=_core_faq(
            "How much is a sunset yacht cruise in Miami?",
            "The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
            "The 50' Flybridge includes a licensed captain and mate, fuel, ice and water. The Isabella, Aicon and Empire II rates include the captain, crew, fuel, taxes and fees.",
            [("Is a sunset cruise a shared tour?",
              "No. The yacht is private. Your group is the only group on board, and there is no ticketed sunset departure.")],
        ),
        chips=[home, prices, ("/destinations/star-island-boat-tour-miami", "Star Island"),
               ("/experiences/proposal-yacht-charter-miami", "Proposals"),
               ("/experiences/birthday-yacht-party-miami", "Birthdays")] + boats,
    ))

    pages.append(dict(
        old="birthday-yacht-party-miami",
        title="Birthday Yacht Rental Miami | Private Party from $1,000",
        desc="Birthday yacht party in Miami on a private yacht with captain and crew. 50' Flybridge $1,000, 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000 for 4 hours.",
        service="Birthday yacht party in Miami",
        image=GALLERY["birthday"][0][0],
        og_alt="Aerial view of the 50' Isabella, a private birthday yacht in Miami",
        h1="Birthday Yacht Party in Miami",
        kicker="One boat, one guest list",
        lede="A birthday yacht party in Miami is a private charter with the day built around one person: the route, the swim, and whoever you invite. The boat is not shared with another party. You choose the 50' Isabella, the 75' Aicon, or the 85' Empire II.",
        gallery="birthday",
        story="""
          <h2>What the day is for</h2>
          <p>Most birthday charters want three things: a photo of the group with the skyline, time in the water, and a deck that is only theirs. The usual route leaves the Miami River, runs past downtown and Star Island, and stops at Nixon's Sandbar when you want to swim. Tell us if the birthday person cares more about the sunset than the sandbar and we will move the hours.</p>
          <p>Bring the playlist on a phone. Tell us what you want to bring when you book, including a cake, and we will say what fits on that yacht. We do not publish a catering menu. Ice, towels, floaties and a Bluetooth sound system are included on all three yachts. Guests may bring alcohol on the 50' Isabella. For the other two yachts, ask about bringing drinks, and we will answer for that boat only. A wedding reception on the same three yachts is a different plan: see <a href="/experiences/wedding-reception-yacht-miami">wedding receptions on a yacht</a>, or <a href="/experiences/wedding-yacht-charter-miami">wedding yacht rentals in Miami</a> if the vows are on board.</p>
          <h2>A birthday afternoon</h2>
          <ol class="myc-timeline">
            <li><span class="t">Board</span><strong>The river dock</strong><p>668 NW North River Dr. Come a few minutes early so the group is on board together.</p></li>
            <li><span class="t">Photos</span><strong>Skyline and Star Island</strong><p>The open bow and the flybridge are the spots. Commercial photo and video are allowed if you are bringing a photographer.</p></li>
            <li><span class="t">Swim</span><strong>Nixon's Sandbar</strong><p>The close sandbar off Key Biscayne. The captain times it around the tide. Children are welcome and children's life jackets are on board.</p></li>
            <li><span class="t">Back</span><strong>Same dock</strong><p>The charter ends on the river. If you wanted a party boat rather than a birthday plan, the <a href="/experiences/party-boat-rental-miami">party boat page</a> is the same three yachts.</p></li>
          </ol>
          <h2>Birthday yacht rental in Miami: how the 4 hours go</h2>
          <p>The charter leaves the Miami River, runs past downtown and Star Island, and stops at Nixon's Sandbar for a swim. If the birthday person prefers the sunset, the hours move to that light instead of the sandbar.</p>
        """,
        faq=_core_faq(
            "How much is a birthday yacht party in Miami?",
            "The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
            "The 50' Flybridge includes a licensed captain and mate, fuel, ice and water. The Isabella, Aicon and Empire II rates include the captain, crew, fuel, taxes and fees.",
            [("Can we bring a cake and decorations?",
              "Tell us what you want to bring when you book and we will say what fits on the yacht you choose. We do not set out a catering package."),
             ("Which yacht is best for a birthday party in Miami?",
              "For a birthday yacht party in Miami, Miami Yacht Collective offers three private 4-hour charters from the Miami River: "
              "the 50' Flybridge at $1,000, with a licensed captain and mate; the 50' Isabella at $1,500, where guests may bring alcohol; the 75' Aicon at $3,500, with a flybridge lounge and teak salon; "
              "and the 85' Empire II at $5,000, with a jacuzzi on board. Captain and crew are included.")],
        ),
        chips=[home, prices, ("/experiences/party-boat-rental-miami", "Party boats"),
               ("/experiences/bachelorette-yacht-party-miami", "Bachelorette parties"),
               ("/destinations/sandbar-yacht-charter-miami", "Sandbar"),
               ("/experiences/private-sunset-cruise-miami", "Sunset cruises")] + boats,
    ))

    pages.append(dict(
        old="wedding-yacht-charter-miami",
        title="Wedding Yacht Rental Miami [2026] | Private From $1,000",
        desc="Say I do on the water. Private wedding yacht charters in Miami with captain and crew. 4 hours from $1,000. The 50' Isabella is $1,500.",
        service="Wedding yacht rentals in Miami",
        service_type="Wedding yacht charter in Miami",
        image=GALLERY["wedding"][0][0],
        og_alt="Dining table in the salon of the 75' Aicon, used for weddings on board",
        h1="Wedding Yacht Rentals in Miami",
        kicker="Ceremony on board, if you want one",
        lede="Wedding yacht rentals in Miami can hold the ceremony, the cruise, or both. Ceremonies on board are welcome. You bring the officiant. The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500 and the 85' Empire II is $5,000 for 4 hours, with captain and crew included. The charter leaves from the Miami River dock.",
        gallery="wedding",
        story="""
          <h2>What fits in the hours</h2>
          <p>A 4 hour charter covers boarding, a short ceremony, and a cruise past the skyline and the islands. Vows in front of an officiant you hire are welcome on board. We do not supply the officiant, the license, or a planner. Tell us the order of the day when you book so the captain holds the boat steady for the part that needs it.</p>
          <p>The 50' Isabella is the smaller boat: flybridge, bow, and a salon, which suits an elopement or a handful of witnesses. The 75' Aicon has a teak salon with a dining table. The 85' Empire II has a salon, an aft dining deck, bow sunpads and a jacuzzi on board. Commercial photo and video are allowed, so a photographer you hire can work the whole charter.</p>
          <h2>The order of a wedding charter</h2>
          <ol class="myc-timeline">
            <li><span class="t">Board</span><strong>Everyone at one dock</strong><p>668 NW North River Dr, Miami, FL 33136. Share that address with guests. We do not pick up at a second marina.</p></li>
            <li><span class="t">Ceremony</span><strong>On board, once you are off the river</strong><p>The captain picks a stretch of water that holds still. You run the ceremony. We run the boat.</p></li>
            <li><span class="t">Cruise</span><strong>Skyline, islands, or a sunset</strong><p>The rest of the hours are the ride. Pair it with a <a href="/experiences/private-sunset-cruise-miami">sunset cruise</a> if the light is the point.</p></li>
            <li><span class="t">Back</span><strong>The river dock</strong><p>The charter ends where it started. Children are welcome and children's life jackets are on board if the wedding party includes them.</p></li>
          </ol>
          <h2>Ceremony on the water</h2>
          <p>The vows happen on the yacht once you are off the Miami River. You bring the officiant. We do not supply the officiant, the marriage license, or a planner. When you <a href="/book">book the charter</a>, tell us the order of the day so the captain holds the boat steady for the part that needs it. The captain picks a stretch of water that holds still. You run the ceremony. We run the boat.</p>
          <p>The deck you use is the one on the yacht you choose. The <a href="/yachts/50-isabella">50' Isabella</a> has a flybridge, a bow, and a salon. The <a href="/yachts/75-aicon">75' Aicon</a> has a teak salon with a dining table. The <a href="/yachts/85-empire">85' Empire II</a> has a salon, an aft dining deck, bow sunpads, and a jacuzzi on board. Commercial photo and video are allowed, so a photographer you hire can work the whole charter. See the <a href="/experiences/yacht-photoshoot-miami">yacht photoshoot rental</a> if the portraits are a big part of the plan, and a <a href="/experiences/private-sunset-cruise-miami">private sunset cruise</a> if you want the last hour in that light.</p>
          <h2>Elopements and vow renewals</h2>
          <p>Elopements and vow renewals are welcome on board, the same as any other ceremony. The rate does not change because the day is a wedding. The 50' Isabella is the flybridge yacht with a bow and a salon. The 75' Aicon and the 85' Empire II are the other two, at the 4 hour prices on the <a href="/prices">prices page</a>. You still bring the officiant if you want one present.</p>
          <p>If you are still planning the question, start with a <a href="/experiences/proposal-yacht-charter-miami">proposal yacht charter</a>. When the celebration is a cruise after vows said on land, that plan is the <a href="/experiences/wedding-reception-yacht-miami">wedding reception on a yacht</a>.</p>
          <h2>Wedding cruise after a ceremony on land</h2>
          <p>You can hold the ceremony on board, use the charter for the cruise after, or both. Couples who say the vows at a venue on land often use these hours for the ride: board at the river dock, cruise the skyline and the islands, and come back to the same dock. That day is written up on its own page, the <a href="/experiences/wedding-reception-yacht-miami">yacht wedding reception in Miami</a>, so the ceremony and the celebration stay easy to tell apart.</p>
          <p>There is no wedding package on top of the boat price. You charter the whole yacht with captain and crew at the flat 4 hour rate. The <a href="/add-ons">add-ons page</a> is where included items are listed, and where you ask about anything else. Jet skis are $150 extra on regular dates. Ice, towels, floaties and a Bluetooth sound system are included on all three yachts. Guests may bring alcohol on the 50' Isabella. For the 75' Aicon and the 85' Empire II, ask about bringing drinks when you book.</p>
        """,
        faq=_core_faq(
            "How much is a wedding yacht in Miami?",
            "The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
            "The 50' Flybridge includes a licensed captain and mate, fuel, ice and water. The Isabella, Aicon and Empire II rates include the captain, crew, fuel, taxes and fees.",
            [
                ("Can we hold the ceremony on the yacht?",
                 "Yes. Wedding ceremonies on board are welcome. You bring the officiant. Tell us the plan when you book so the captain can hold the boat for it."),
                ("Do you offer wedding yacht rentals for a ceremony and a cruise?",
                 "Yes. You can hold the ceremony on board, use the charter for the cruise after, or both. You bring the officiant. The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500 and the 85' Empire II is $5,000 for 4 hours, with captain and crew included."),
                ("Do you offer wedding packages?",
                 "No. We charter the whole yacht with captain and crew at the flat boat price for 4 hours. The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. The 50' Flybridge includes a licensed captain and mate, fuel, ice and water. The Isabella, Aicon and Empire II include fuel, taxes and fees. We do not bundle catering, an officiant, or a planner. See the <a href=\"/add-ons\">add-ons page</a> for what is included and how to ask about anything else."),
                ("Can we have our wedding reception on a yacht in Miami?",
                 "Yes. Use the charter for the cruise after a ceremony on land, or for the reception hours themselves. It is the same private charter and the same 4 hour price. The plan for that cruise is on the <a href=\"/experiences/wedding-reception-yacht-miami\">wedding reception page</a>."),
                ("Is a yacht wedding cruise different from a regular charter?",
                 "The boat, the dock, the captain and crew, and the price are the same as any other charter on these three yachts. What changes is the plan you tell us when you book: where the ceremony sits in the hours, whether a photographer is coming, and whether you want the last hour in sunset light. It is still one private charter."),
                ("How far ahead should we book a wedding charter?",
                 "Call or WhatsApp as soon as you have a date. We check live availability while you're on the line and can hold the yacht the same day. Weekends, sunset slots and event weeks fill first."),
            ],
        ),
        chips=[home, prices, ("/experiences/wedding-reception-yacht-miami", "Wedding receptions"),
               ("/experiences/private-sunset-cruise-miami", "Sunset cruises"),
               ("/experiences/proposal-yacht-charter-miami", "Proposals"),
               ("/experiences/yacht-photoshoot-miami", "Photo and video"),
               ("/add-ons", "Add-ons"), ("/book", "Book")] + boats,
    ))

    pages.append(dict(
        old="wedding-reception-yacht-miami",
        title="Wedding Reception on a Yacht Miami | From $1,000",
        desc="Wedding reception on a yacht in Miami after a ceremony on land. 50' Flybridge $1,000, 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000 for 4 hours.",
        service="Wedding reception on a yacht in Miami",
        image=GALLERY["reception"][0][0],
        og_alt="Outdoor dining table on the 85' Empire II facing the shoreline",
        h1="Wedding Reception on a Yacht in Miami",
        kicker="The celebration after the vows",
        lede="This page is the celebration, not the vows. A wedding reception on a yacht in Miami is a private charter after a ceremony on land, or a rehearsal dinner, a bridal outing, or a farewell cruise. The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000 for 4 hours, with captain and crew included.",
        gallery="reception",
        story="""          <h2>The celebration, not the vows</h2>
          <p>A wedding reception on a yacht in Miami is the time on the water after the ceremony, or a cruise you book because the vows are happening somewhere else. The yacht is private. A licensed captain and crew come with it. You board at 668 NW North River Dr on the Miami River, about 10 minutes from Brickell and about 15 minutes from Miami Beach, and the charter ends at that same dock. We do not pick up at a second marina, a hotel, or the place where the ceremony was held.</p>
          <p>If the vows themselves belong on the boat, with an officiant you bring, that plan lives on another page: <a href="/experiences/wedding-yacht-charter-miami">wedding yacht rentals in Miami</a>. This page starts later in the day. It is the reception cruise, the night before, or a bridal outing that is not the ceremony. The price is the yacht, not a bundle of vendors. The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000, each for 4 hours. The Isabella, Aicon and Empire II rates include the captain, the crew, fuel, taxes and fees. The 50' Flybridge includes a licensed captain and mate, fuel, ice and water.</p>
          <p>Couples use it in a few plain ways. Some finish a ceremony on land and come straight to the dock. Some keep the reception dinner at a venue and use the yacht for the hours around sunset. Some want only the boat: boarding, a ride through the bay, and a return to the river. Tell us which of those you mean when you call. The captain plans the hours around that, the same way any other private charter is planned.</p>

          <h2>Reception cruise after a ceremony on land</h2>
          <p>One way to run the day: the ceremony is at a church, a hotel, a garden, or a courthouse. Photos on land may come first, or they wait until everyone is on deck. Then you meet the yacht at the river. Send 668 NW North River Dr, Miami, FL 33136 with the invitation so arrivals land at one place. The boat leaves when everyone who is coming aboard is on it. There is no second stop at the venue.</p>
          <p>Off the river, the ride is Biscayne Bay. The downtown skyline, Star Island, Palm Island, and Hibiscus Island are the usual loop, with Fisher Island if you want it and the hours allow. Say whether you want a slow pass by the islands or more time simply standing on deck. The captain holds the boat steady when you want a still moment for a toast or a photograph. The rest of the charter is the cruise. Children are welcome, and children's life jackets are on board if the family includes them.</p>
          <p>The rate does not change because the day is a wedding. Regular dates and event weeks use the price on this page. New Year's Eve and New Year's Day are priced separately, and that is the only exception the site publishes. Read the three rates next to every other charter on the <a href="/prices">prices page</a> before you pick the yacht.</p>
          <p>Commercial photo and video are allowed, so the photographer from the ceremony can stay with you for the cruise. The captain will position the boat for the shot, the way a photoshoot charter works. If portraits are the heart of these hours, the <a href="/experiences/yacht-photoshoot-miami">yacht photoshoot page</a> describes the light and the backdrops. The reception cruise can include that work. It does not require a second booking.</p>

          <h2>How the 4 hours can be laid out</h2>
          <p>Four hours is the published length. What follows is one way to use the full 4 hours after a ceremony on land. It is a starting point. Tell the captain what matters and the order can move.</p>
          <ol class="myc-timeline">
            <li><span class="t">Hour 1</span><strong>Board and leave the river</strong><p>Meet at 668 NW North River Dr. The first stretch runs under the bridges and past the Brickell towers. It is a natural time for hellos and for the first photos with the city behind the boat. A short safety word from the crew happens here, then you are underway.</p></li>
            <li><span class="t">Hour 2</span><strong>Skyline and the islands</strong><p>The river opens into the bay. Star Island and the downtown skyline are the first wide views. The open bow and the flybridge are the places most photos happen. Ask for a slow pass if a particular stretch of water is the backdrop you want.</p></li>
            <li><span class="t">Hour 3</span><strong>Time on deck</strong><p>This is the reception hour: a toast, the playlist on a phone, and time that is not a timetable. The 75' Aicon has a teak salon with a dining table beside the helm seats. The 85' Empire II has an aft dining deck and a salon. The 50' Isabella has a flybridge, a bow, and a salon.</p></li>
            <li><span class="t">Hour 4</span><strong>Light, then the same dock</strong><p>Book the later departure and the last hour can sit in sunset over the skyline. The charter ends where it started, on the Miami River. A <a href="/experiences/private-sunset-cruise-miami">private sunset cruise</a> is the same timing if the light is the whole reason for the booking.</p></li>
          </ol>
          <p>If you would rather swim, say so when you book. Nixon's Sandbar, the shallow stretch off Key Biscayne, is the usual stop on a south-bay afternoon. A reception does not have to include it. The captain will say whether the tide that day leaves room for a stop and still gets you back on time.</p>

          <h2>A rehearsal dinner cruise</h2>
          <p>The night before the wedding can be this same charter. It is not a separate product and it is not a package with a different rate. You book the yacht, the date, and the length, and you say it is the dinner cruise so the captain knows you want time on deck rather than a swim. We do not set out a catering package, and we do not publish a catering menu. Tell us what you want to bring when you book and we will say what fits on the yacht you choose.</p>
          <p>That is as far as the published facts go on food. The <a href="/add-ons">add-ons page</a> lists what every charter already includes, the jacuzzi on the 85' Empire II, and jet skis at $150 extra on regular dates. It also asks you to call when you have something specific in mind. We answer for the yacht you chose, and we do not list extras the owner has not confirmed. Ice, towels, floaties and a Bluetooth sound system are included on all three yachts. Guests may bring alcohol on the 50' Isabella. Ask about bringing drinks on the 75' Aicon and the 85' Empire II. We will only confirm what is actually on that yacht.</p>
          <p>A rehearsal dinner cruise still leaves from the Miami River. Plan the drive from the hotel, or from wherever you are getting ready, to 668 NW North River Dr. The dock does not move to the restaurant. Service is in English and Spanish, 24 hours a day, so the question about what fits on board can happen on the same call as the date.</p>

          <h2>Bridal party and farewell cruises</h2>
          <p>Not every wedding hour on the water is the reception. A welcome cruise the day the families arrive, or a last ride before everyone flies home, is still a private charter of one of these yachts. The afternoon built around a swim and the flybridge is already written as a <a href="/experiences/bachelorette-yacht-party-miami">bachelorette yacht party</a>. Use that page when the sandbar is the point. Use this page when the outing is tied to the wedding: the welcome, the farewell, or the hours right after the vows.</p>
          <p>The boats do not change between those pages. The 50' Isabella is the flybridge yacht, open to the breeze, with a bow sunpad and a salon. The 75' Aicon adds shade in a salon with white sofas and the dining table. The 85' Empire II adds a jacuzzi on board, which is the only jacuzzi in the fleet, plus the aft dining deck. Jet skis are $150 extra on regular dates and they are never included in the rate. Ask when you book if you want one. Children's life jackets are on board, which is the fact that matters when younger cousins are on the cruise.</p>
          <p>A farewell cruise often wants the late light. The 4 hour charter covers the sunset and the islands before the light goes. You start and end at the river dock.</p>

          <h2>Sunset timing</h2>
          <p>Summer sunsets are later. Winter sunsets are earlier. Tell us the date and we will name a boarding time that puts you on the bay while the light is good. That is how a sunset charter is booked, and a reception cruise can use the same clock. The captain sets the departure from the sunset on that date, not from a fixed afternoon template.</p>
          <p>The slow part of the ride is the one you feel in the photos: the skyline in front of the bow, the islands off to the side, the city lighting up on the way home. Star, Palm, and Hibiscus sit on that loop if you want houses as well as light. The captain is happy to point things out. It is not a scripted tour, and there is no recorded commentary. You are on your own yacht with your own plan.</p>

          <h2>Which yacht, at the 4 hour price</h2>
          <p>Only three yachts are on this page. Read the boat before you choose: the <a href="/yachts/50-isabella">50' Isabella</a>, the <a href="/yachts/75-aicon">75' Aicon</a>, and the <a href="/yachts/85-empire">85' Empire II</a>.</p>
          <div class="myc-table-wrap"><table class="myc-table">
          <thead><tr><th>Yacht</th><th>4 hour price</th><th>What it gives a reception</th></tr></thead>
          <tbody>
          <tr><td><a href="/yachts/50-isabella">50' Isabella</a></td><td>$1,500</td><td>Flybridge, bow, and a salon. Guests may bring alcohol.</td></tr>
          <tr><td><a href="/yachts/75-aicon">75' Aicon</a></td><td>$3,500</td><td>Teak salon with a dining table beside the helm seats.</td></tr>
          <tr><td><a href="/yachts/85-empire">85' Empire II</a></td><td>$5,000</td><td>Salon, aft dining deck, bow sunpads, and a jacuzzi on board.</td></tr>
          </tbody>
          </table></div>
          <p>The Isabella is $1,500 for 4 hours: a flybridge, a bow for photos, and a salon if you want to step out of the breeze. The ceremony page points to that same boat for an elopement. The Aicon is $3,500, with the dining table in the teak salon, which is the reason to choose it when you want to sit down together. The Empire II is $5,000. It is the flagship: jacuzzi, salon, aft dining deck, bow sunpads. Captain and crew are included on all three. To hold a date, <a href="/book">book the yacht</a> or call or WhatsApp (787) 664-5040.</p>

          <h2>What we do not arrange for you</h2>
          <p>We charter the yacht. We do not supply an officiant, a marriage license, or a planner, and we do not set out a catering package. If the ceremony is on board and you are bringing an officiant, read <a href="/experiences/wedding-yacht-charter-miami">wedding yacht rentals in Miami</a> for how that hour is run. If you are only bringing a photographer, say so. Photo and video on board are welcome.</p>
          <p>Anything past the yacht itself is a question, not a menu. Decorations, a cake, a cooler, a longer conversation about the route: tell us when you book and we will say what fits on that yacht and what it costs, if it costs anything. The add-ons page is the honest list. We would rather answer on the phone than invent a wedding package that does not exist.</p>
          <p>Call or WhatsApp as soon as you have a date. We check live availability while you are on the line and can hold the yacht the same day. Weekends, sunset slots, and event weeks fill first. The same phone line books the ceremony page and this one, in English or Spanish.</p>
        """,
        faq=[
            ("How much is a wedding reception on a yacht in Miami?",
             "The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
             "The 50' Flybridge includes a licensed captain and mate, fuel, ice and water. The Isabella, Aicon and Empire II rates include the captain, crew, fuel, taxes and fees. "
             "The price does not change because the day is a wedding."),
            ("Can we have our wedding reception on a yacht in Miami?",
             "Yes. Book the yacht for the cruise after a ceremony on land, or for the reception hours themselves. "
             "It is a private charter with captain and crew, boarding at 668 NW North River Dr on the Miami River. "
             "We do not pick up at the venue."),
            ("Is a reception cruise different from a ceremony on board?",
             "The yacht, the dock, the captain and crew, and the price are the same. "
             "The ceremony page, wedding yacht rentals in Miami, is for vows on the boat with an officiant you bring. "
             "This page is for the celebration when the vows are on land, or for a rehearsal dinner cruise, a bridal outing, or a farewell cruise."),
            ("Can the charter be a rehearsal dinner or a farewell cruise?",
             "Yes. It is the same private charter, not a separate package. We do not set out a catering package. "
             "Tell us what you want to bring when you book and we will say what fits on the yacht you choose. "
             "You still board at 668 NW North River Dr."),
            ("How far ahead should we book a reception cruise?",
             "Call or WhatsApp as soon as you have a date. We check live availability while you're on the line and can hold the yacht the same day. "
             "Weekends, sunset slots and event weeks fill first."),
        ],
        chips=[home, prices, ("/experiences/wedding-yacht-charter-miami", "Wedding ceremonies"),
               ("/add-ons", "Add-ons"), ("/book", "Book"),
               ("/experiences/private-sunset-cruise-miami", "Sunset cruises")] + boats,
    ))

    pages.append(dict(
        old="star-island-boat-tour-miami",
        title="Star Island Boat Tour Miami | See Celebrity Homes [Private]",
        desc="Skip the crowded tour boat. See the Star Island celebrity homes from your own private yacht, captain and crew included. 4 hours from $1,000. Text us.",
        service="Star Island celebrity homes boat tour",
        image=GALLERY["star"][0][0],
        og_alt="View from the bow of the 50' Isabella on a Star Island boat tour",
        h1="Star Island Celebrity Homes Boat Tour",
        kicker="From the water, on your yacht",
        lede="The houses on Star Island, Palm Island and Hibiscus Island face the water, which is the only way to see them. This is a private charter, not a ticketed tour boat.",
        gallery="star",
        story="""
          <h2>A 4 hour private charter</h2>
          <p>Leave the Miami River, come out into the bay, and idle past Star, Palm and Hibiscus. Fisher Island and the downtown skyline sit on the same ride if you want them. The rate on the 50' Isabella, the 75' Aicon, and the 85' Empire II is for 4 hours, which also leaves time for a swim at Nixon's Sandbar.</p>
          <p>The lowest priced way to do the Star Island loop on a private yacht is the <a href="/yachts/50-flybridge">50' Flybridge</a>, $1,000 for 4 hours.</p>
          <p>Your captain knows the bay and the islands and is happy to point things out as you pass. It is not a scripted guided tour, and there is no recorded commentary. The homes are private. You see them from the channel. You do not go ashore, and the charter does not dock at Star Island.</p>
          <h2>The loop</h2>
          <ol class="myc-timeline">
            <li><span class="t">Board</span><strong>Miami River dock</strong><p>668 NW North River Dr, Miami, FL 33136. About 10 minutes from Brickell and about 15 from Miami Beach.</p></li>
            <li><span class="t">Islands</span><strong>Star, Palm and Hibiscus</strong><p>Waterfront houses behind the seawalls, seen from your own deck. The captain points homes out. Ask if you want a name. We do not publish a list of who lives where.</p></li>
            <li><span class="t">Optional</span><strong>Fisher Island and the skyline</strong><p>Worth taking the full 4 hours for. The shipping channel and South Beach sit across the water.</p></li>
            <li><span class="t">Back</span><strong>The same dock</strong><p>A sunset timing works well on this route. See <a href="/experiences/private-sunset-cruise-miami">private sunset cruises</a> if the light matters more than the houses.</p></li>
          </ol>
          <h2>The route of a Star Island boat tour</h2>
          <p>A Star Island boat tour with us starts at our Miami River dock at 668 NW North River Dr. From there the yacht heads down the Miami River, under the downtown bridges and out past Brickell Key, with the Brickell towers on both sides. At the mouth of the river, PortMiami and the cruise ships docked there come into view as the boat reaches Biscayne Bay.</p>
          <p>Out on the bay, the captain takes you past Palm Island and Hibiscus Island to Star Island, which sits just east of those two, north of the MacArthur Causeway. The boat moves slowly along the channels in front of the waterfront houses, so you can look from your own deck. If you would like Fisher Island too, the captain can add it. Then it is back up the river to the same dock. The captain picks the exact line for the day's conditions.</p>
          <h2>What you pass on the way</h2>
          <ul>
<li><strong>Star Island:</strong> A man-made island in Biscayne Bay, in the city of Miami Beach. It was built by dredging sand from the bay and completed in 1922, and it is a gated island, so the water is the way to see the houses on it.</li>
<li><strong>Palm Island and Hibiscus Island:</strong> Star Island's two neighbors to the west, just north of the MacArthur Causeway, lined with waterfront homes.</li>
<li><strong>Millionaire's Row:</strong> The nickname that Miami sightseeing cruises use for the run of island mansions around Star, Palm and Hibiscus Islands.</li>
<li><strong>PortMiami:</strong> The cruise and cargo port on an island in central Biscayne Bay, between downtown Miami and Miami Beach. Ships reach it through Government Cut, and the route out of the Miami River passes the port and its docked ships.</li>
<li><strong>Fisher Island:</strong> A private residential island east of PortMiami, on the south side of Government Cut. There is no road to it, so it is reached by ferry.</li>
<li><strong>The Miami skyline:</strong> The downtown and Brickell towers, seen from the river on the way out and from the bay.</li>
          </ul>
          <h2>Best time for a Star Island boat tour</h2>
          <p>Late afternoon into sunset is a good time for this route, because the low sun lights up the houses and the skyline. Sunset in Miami runs from about 5:30 pm in early December to about 8:15 pm in late June, so tell us your date and we will suggest a boarding time. For a sunset on this water, see our <a href="/experiences/private-sunset-cruise-miami">private sunset cruises</a>.</p>
          <p>By season, mid-October to mid-May is South Florida's dry season, with cooler, less humid days and less rain. From May 15 to October 15 is the wet season, when afternoon showers and thunderstorms are common, so a morning charter is the safer bet in those months. Your captain makes the call on conditions on the day. For a month by month guide, read <a href="/guides/best-time-yacht-charter-miami">the best time for a Miami yacht charter</a>.</p>
        """,
        faq=_core_faq(
            "How much is a Star Island celebrity homes boat tour?",
            "The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
            "The 50' Flybridge includes a licensed captain and mate, fuel, ice and water. The Isabella, Aicon and Empire II rates include the captain, crew, fuel, taxes and fees.",
            [("Is this a guided tour with commentary?",
              "It is a private charter, not a scripted tour. Your captain knows the bay and the islands and is happy to point things out along the way. There is no microphone script and no shared tour boat."),
             ("What will we see on a Star Island boat tour?",
              "The waterfront homes on Star Island, Palm Island and Hibiscus Island, seen from the channels in front of them. On the way out of the Miami River you pass Brickell Key and PortMiami with its cruise ships, and the captain can add Fisher Island if you want it. The downtown and Brickell skyline is in view from the river and the bay. You see everything from your own yacht, and the charter does not go ashore or dock at Star Island."),
             ("What is the best time for a Star Island boat tour?",
              "Late afternoon into sunset is a good time, because the low sun lights up the houses and the skyline. Sunset in Miami is about 5:30 pm in early December and about 8:15 pm in late June. Mid-October to mid-May is the dry season. In the wet season, May 15 to October 15, mornings are the safer bet because afternoon thunderstorms are common.")],
        ),
        chips=[home, prices, ("/experiences/private-sunset-cruise-miami", "Sunset cruises"),
               ("/destinations/sandbar-yacht-charter-miami", "Nixon's sandbar"),
               ("/destinations/haulover-sandbar-boat-party-miami", "Haulover sandbar")] + boats,
    ))

    pages.append(dict(
        old="bachelorette-yacht-party-miami",
        title="Bachelorette Party Boat Miami | No Strangers, From $1,000",
        desc="A private yacht for the bride and her friends only, not a shared party boat. 50' Flybridge $1,000, Isabella $1,500, Aicon $3,500, Empire II $5,000.",
        service="Bachelorette yacht party in Miami",
        image=GALLERY["bachelorette"][0][0],
        og_alt="Flybridge lounge of the 50' Isabella for a bachelorette yacht party",
        h1="Bachelorette Yacht Party in Miami",
        kicker="A private boat for the group",
        lede="A bachelorette yacht party in Miami is a private charter: the group you invite, a captain and crew, and the bay. It is not a shared party boat. The 50' Isabella, the 75' Aicon and the 85' Empire II are the three yachts on this page.",
        gallery="bachelorette",
        story="""
          <h2>The boat, not a bar crawl</h2>
          <p>The afternoon most groups ask for is simple. Board on the Miami River, run out past the skyline and Star Island, and stop to swim at Nixon's Sandbar if the tide is right. The music is whatever the group plays. Ice, towels, floaties and a Bluetooth sound system are included on all three yachts. Guests may bring alcohol on the 50' Isabella. Ask about bringing drinks on the 75' Aicon and the 85' Empire II when you book.</p>
          <p>The 50' Isabella is the flybridge boat, open to the breeze. The 75' Aicon adds a salon with white sofas if part of the group wants shade. The 85' Empire II adds a jacuzzi on board, a salon and an aft dining deck. Jet skis are $150 extra on regular dates, and they are never included. Ask when you book if you want one. A matching page for the other party is the <a href="/experiences/bachelor-party-yacht-miami">bachelor party yacht</a>. If the outing is the cruise after a ceremony on land, see <a href="/experiences/wedding-reception-yacht-miami">a wedding reception on a yacht</a>, or <a href="/experiences/wedding-yacht-charter-miami">wedding yacht rentals in Miami</a> if the vows are on board.</p>
          <h2>Bachelorette yacht rental or party boat?</h2>
          <p>People search for both, and for a Miami bachelorette they usually mean the same afternoon. With us, a bachelorette yacht rental is a private charter: one yacht, your group only, a licensed captain and crew, for 4 hours. It is a bachelorette party boat in the sense that matters, music, swimming and the skyline, but it is not a ticketed boat where you share the deck with strangers.</p>
          <p>You choose the yacht. The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500 and the 85' Empire II is $5,000, each for 4 hours, so everything starts at $1,000. Fuel, taxes and fees, ice, towels, floaties and a Bluetooth sound system are included on the 50' Isabella, the 75' Aicon and the 85' Empire II. Every rate is on <a href="/prices">our yacht rental prices page</a>.</p>
          <p>The route on this page runs down the Miami River, past the downtown skyline and <a href="/destinations/star-island-boat-tour-miami">the Star Island boat route</a>, with a swim stop at <a href="/destinations/sandbar-yacht-charter-miami">Nixon's Sandbar</a> if the tide is right.</p>
          <h2>The hours</h2>
          <ol class="myc-timeline">
            <li><span class="t">Board</span><strong>One dock for the whole group</strong><p>668 NW North River Dr, Miami, FL 33136. Send the address with the invitation.</p></li>
            <li><span class="t">Out</span><strong>Skyline and Star Island</strong><p>The open decks are the point. The captain is happy to pass the islands slowly.</p></li>
            <li><span class="t">Swim</span><strong>Nixon's, if you want it</strong><p>The close sandbar off Key Biscayne. Say so when you book. Haulover is a different day, on its <a href="/destinations/haulover-sandbar-boat-party-miami">own page</a>.</p></li>
            <li><span class="t">Length</span><strong>4 hour private charter</strong><p>The rate is for 4 hours, which leaves time for the swim.</p></li>
          </ol>
        """,
        faq=_core_faq(
            "How much is a bachelorette yacht party in Miami?",
            "The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
            "The 50' Flybridge includes a licensed captain and mate, fuel, ice and water. The Isabella, Aicon and Empire II rates include the captain, crew, fuel, taxes and fees. "
            "Jet skis are $150 extra on regular dates.",
            [("Is the boat private?",
              "Yes. Your group is the only group on board. Seats are not sold to other parties."),
             ("Is a bachelorette party boat the same as a yacht rental?",
              "With us, yes. A bachelorette party boat here is a private yacht charter for 4 hours: your group only, with a licensed captain and crew. Fuel, taxes and fees are included on the 50' Isabella, the 75' Aicon and the 85' Empire II. It is not a shared party boat. The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500 and the 85' Empire II is $5,000."),
             ("Can we do a sunset bachelorette cruise?",
              "Yes. Ask for a start time that runs into sunset when you book. It is the same 4 hour private charter at the same rates: $1,000 on the 50' Flybridge, $1,500 on the 50' Isabella, $3,500 on the 75' Aicon or $5,000 on the 85' Empire II. Our <a href=\"/experiences/private-sunset-cruise-miami\">private sunset cruise in Miami</a> page shows how that evening runs."),
             ("What should the bride and guests bring?",
              "Swimsuits, lotion sunscreen, sunglasses and a light layer for the ride back after dark. Ice, towels, floaties and a Bluetooth sound system are already on board all three yachts. Guests may bring alcohol on the 50' Isabella. For the 75' Aicon and the 85' Empire II, ask about bringing drinks when you book. The full list is in our guide to <a href=\"/guides/what-to-bring-yacht-charter-miami\">what to bring on a yacht charter</a>.")],
        ),
        after_price="""          <p>Looking for the lowest price? The <a href="/yachts/50-flybridge">50' Flybridge</a> is $1,000 for 4 hours.</p>""",
        after_included="""          <h2>How to book a bachelorette party boat in Miami</h2>
          <ol>
            <li>Pick a date, and a second choice if you have one.</li>
            <li>Pick the yacht: the 50' Flybridge ($1,000), the 50' Isabella ($1,500), the 75' Aicon ($3,500) or the 85' Empire II with a jacuzzi on board ($5,000). All three are 4 hour private charters.</li>
            <li>Send us the date and the yacht on WhatsApp, or use <a href="/book">the booking page</a>. We reply with availability for that date.</li>
            <li>Send the dock address with the invitation, and share <a href="/guides/what-to-bring-yacht-charter-miami">what to bring on a yacht charter</a> with the group.</li>
          </ol>""",
        chips=[home, prices, ("/experiences/bachelor-party-yacht-miami", "Bachelor parties"),
               ("/experiences/party-boat-rental-miami", "Party boats"),
               ("/experiences/birthday-yacht-party-miami", "Birthdays"),
               ("/experiences/private-sunset-cruise-miami", "Sunset cruises")] + boats,
    ))

    for spec in pages:
        if only and spec["old"] not in only:
            continue
        spec["body"] = _shell_body(
            bs, spec["old"], spec["h1"], spec["lede"], spec["kicker"],
            spec["gallery"], spec["story"], spec["faq"], spec["chips"],
            spec.get("after_included", ""),
            spec.get("after_price", ""),
        )
        _page(bs, spec)
