# -*- coding: utf-8 -*-
"""Occasion and destination pages that publish only the three offers.

The 50' Isabella ($1,500), the 75' Aicon ($3,500) and the 85' Empire II ($5,000).
Owner-confirmed 2026-12-03: those rates are 4 hours and include the captain,
crew, fuel, taxes and fees. A 2 hour or 3 hour trip is the same price. Jet skis
are $150 extra on regular dates. Ice and guests bringing alcohol are confirmed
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
    "star-island-boat-tour-miami",
    "bachelorette-yacht-party-miami",
)

OFFERS = (
    ("isabella", "50' Isabella", 1500),
    ("aicon", "75' Aicon", 3500),
    ("empire", "85' Empire II", 5000),
)

DOCK = "668 NW North River Dr, Miami, FL 33136"

PRICE_P = (
    '<p class="myc-note">Three private charters, and only these three on this page. '
    'The <a href="/yachts/50-isabella">50\' Isabella</a> is $1,500, '
    'the <a href="/yachts/75-aicon">75\' Aicon</a> is $3,500, and the '
    '<a href="/yachts/85-empire">85\' Empire II</a> is $5,000. '
    "Each rate is for 4 hours and includes the captain, crew, fuel, taxes and fees. "
    "A 2 hour or 3 hour trip is the same price. "
    "Jet skis are $150 extra on regular dates.</p>"
)

INCLUDED = """
<ul class="myc-check">
<li>Licensed captain and crew</li>
<li>Fuel, taxes and fees</li>
<li>4 hours, or 2 hours or 3 hours at the same price</li>
<li>Children's life jackets on board</li>
<li>The same price on regular dates and event weeks. New Year's Eve and New Year's Day are priced separately.</li>
<li>Booking in English and Spanish, 24 hours a day</li>
</ul>
<p>On the 50' Isabella there is ice on board and guests may bring alcohol. Ask about ice and drinks on the 75' Aicon and the 85' Empire II when you book. We will only confirm what is actually on that yacht.</p>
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
    for bad in ("\u2014", "\u2013", "&mdash;", "&ndash;"):
        if bad in text:
            raise SystemExit(f"dash in {where}")


def _core_faq(cost_q, cost_a, extra):
    return [
        (cost_q, cost_a),
        (
            "What is included in the price?",
            "The captain, the crew, fuel, taxes and fees. The published rate is for 4 hours. "
            "A 2 hour or 3 hour trip is the same price. Jet skis are $150 extra on regular dates.",
        ),
        (
            "Can we bring drinks, and is there ice?",
            "On the 50' Isabella there is ice on board and guests may bring alcohol. "
            "For the 75' Aicon and the 85' Empire II, ask when you book. "
            "We will only tell you what is actually on that yacht.",
        ),
        (
            "Where do we leave from?",
            f"From {DOCK}, for the 50' Isabella, the 75' Aicon and the 85' Empire II. "
            "That is the Miami River dock, about 10 minutes from Brickell and about 15 minutes from Miami Beach. "
            "We do not pick up at another marina.",
        ),
    ] + extra


def _offers_ld(page_name, desc, image_path):
    offers = []
    for old, name, price in OFFERS:
        url = "https://miamiyachtcollective.com/yachts/" + ia.FLEET_BY_OLD[old]["slug"]
        offers.append({
            "@type": "Offer",
            "name": f"{name}, 4 hour private charter",
            "price": str(price),
            "priceCurrency": "USD",
            "url": url,
            "description": "Captain, crew, fuel, taxes and fees included. A 2 hour or 3 hour trip is the same price.",
        })
    return {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": page_name,
        "serviceType": page_name,
        "description": desc,
        "image": "https://miamiyachtcollective.com/" + image_path,
        "provider": {"@id": "https://miamiyachtcollective.com/#business"},
        "areaServed": {"@type": "City", "name": "Miami"},
        "servicePhone": ia.PHONE_SCHEMA,
        "offers": {
            "@type": "AggregateOffer",
            "priceCurrency": "USD",
            "lowPrice": "1500",
            "highPrice": "5000",
            "offerCount": 3,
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
        chrome.jsonld(_offers_ld(spec["service"], spec["desc"], spec["image"])),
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


def _shell_body(bs, old, h1, lede, kicker, gallery_key, story, faq, chips):
    gal = _gallery(gallery_key, bs.dims)
    return f"""
      {bs.hero(old, h1, lede, [("50' Isabella", "$1,500"), ("75' Aicon", "$3,500"), ("85' Empire II", "$5,000"), ("2 or 3 hours", "Same price")], "Check availability", kicker=kicker)}
      <section class="myc-section myc-on-light">
        <div class="myc-wrap">
          <div class="myc-prose">
            <h2>The three charters</h2>
            {PRICE_P}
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
          {INCLUDED}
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


def build_all():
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
        title="Party Boat Rental Miami | Private from $1,500",
        desc="Private party boat rental in Miami for your group only. 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000. Captain, crew and fuel included.",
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
            <li><span class="t">Back</span><strong>The same dock</strong><p>The charter ends where it started. A 2 hour or 3 hour trip is the same price as 4 hours if you want a shorter day.</p></li>
          </ol>
          <p>For a celebration with a cake and a route built around one person, see <a href="/experiences/birthday-yacht-party-miami">birthday yacht parties</a>. This page is the private boat itself.</p>
        """,
        faq=_core_faq(
            "How much is a party boat rental in Miami?",
            "The 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
            "Each rate is for 4 hours and includes the captain, crew, fuel, taxes and fees. "
            "A 2 hour or 3 hour trip is the same price.",
            [("Is this a shared party boat?",
              "No. The charter is private. Your group is the only group on board, and the boat is not sold by the seat.")],
        ),
        chips=[home, prices, ("/experiences/yacht-party-miami", "Yacht parties"),
               ("/experiences/birthday-yacht-party-miami", "Birthdays"),
               ("/experiences/bachelorette-yacht-party-miami", "Bachelorette parties"),
               ("/destinations/sandbar-yacht-charter-miami", "Nixon's sandbar"),
               ("/destinations/haulover-sandbar-boat-party-miami", "Haulover sandbar")] + boats,
    ))

    pages.append(dict(
        old="sandbar-yacht-charter-miami",
        title="Miami Sandbar Yacht Charter | From $1,500",
        desc="Sandbar yacht charter in Miami at Nixon's Sandbar, off Key Biscayne. 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000, from the Miami River.",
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
            <li><span class="t">Back</span><strong>The river dock</strong><p>The charter ends at the same dock. A 2 hour or 3 hour trip is the same price, and it still has to fit the ride and the swim, so ask which length works for the tide that day.</p></li>
          </ol>
        """,
        faq=_core_faq(
            "How much is a sandbar yacht charter in Miami?",
            "The 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
            "Each rate is for 4 hours and includes the captain, crew, fuel, taxes and fees. "
            "A 2 hour or 3 hour trip is the same price. Ask which length still leaves time at the sandbar.",
            [("Do you pick us up at the sandbar?",
              "No. Every charter boards at 668 NW North River Dr on the Miami River. The sandbar is a stop on the water, not a second dock.")],
        ),
        chips=[home, prices, ("/destinations/haulover-sandbar-boat-party-miami", "Haulover sandbar"),
               ("/guides/miami-sandbar-guide", "Sandbar guide"),
               ("/experiences/party-boat-rental-miami", "Party boats"),
               ("/experiences/birthday-yacht-party-miami", "Birthdays")] + boats,
    ))

    pages.append(dict(
        old="haulover-sandbar-boat-party-miami",
        title="Haulover Sandbar Boat Party Miami | $1,500",
        desc="Haulover sandbar boat party on a private yacht. Board at 668 NW North River Dr. 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000.",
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
            <li><span class="t">Tide</span><strong>Time at the sandbar</strong><p>Low tide is when the sand shows. Ask for the 4 hour charter so the ride still leaves time in the water. A 2 hour or 3 hour trip is the same price, and the captain will say if that length still works.</p></li>
            <li><span class="t">Back</span><strong>The same dock</strong><p>The charter ends on the Miami River, where it started.</p></li>
          </ol>
        """,
        faq=_core_faq(
            "How much is a Haulover sandbar boat party?",
            "The 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
            "Each rate is for 4 hours and includes the captain, crew, fuel, taxes and fees. "
            "A 2 hour or 3 hour trip is the same price. For Haulover, ask for 4 hours so the ride north still leaves time at the sandbar.",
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
        title="Sunset Yacht Cruise Miami | Private from $1,500",
        desc="Private sunset yacht cruise in Miami, your group only. 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000. A 2 or 3 hour trip is the same price.",
        service="Private sunset yacht cruise in Miami",
        image=GALLERY["sunset"][0][0],
        og_alt="The 75' Aicon at sunset with the Miami skyline",
        h1="Private Sunset Cruise in Miami",
        kicker="Your group, the golden hour",
        lede="A sunset yacht cruise in Miami is a private charter timed for the hour the light drops over the skyline and the islands. It is not a ticketed sunset tour. If you only want that window, a 2 hour or 3 hour trip is the same price as the 4 hour charter.",
        gallery="sunset",
        story="""
          <h2>The hour, and the boat</h2>
          <p>The captain sets the departure so you are on the bay while the light is good. Summer sunsets are later. Winter sunsets are earlier. Tell us the date and we will name the boarding time. The route is the river, the downtown skyline, and the islands. Star Island is the natural loop if you want houses as well as light. The <a href="/destinations/star-island-boat-tour-miami">Star Island boat tour</a> is that same water, written up on its own.</p>
          <p>The 50' Isabella has an open flybridge and a bow for the view. The 75' Aicon has a salon to step into when the breeze picks up, and a flybridge for the sky. The 85' Empire II has bow sunpads, an aft deck and a jacuzzi on board. None of the three is a shared sunset boat.</p>
          <h2>A shorter evening is the same price</h2>
          <ol class="myc-timeline">
            <li><span class="t">Time</span><strong>Board for the light</strong><p>We set the clock from the sunset, not from a fixed afternoon template. Call with the date.</p></li>
            <li><span class="t">Out</span><strong>River to the bay</strong><p>From 668 NW North River Dr, under the bridges, and into the bay with the skyline in front of you.</p></li>
            <li><span class="t">Light</span><strong>Skyline and the islands</strong><p>The slow part of the charter. Star, Palm and Hibiscus if you want the houses. The captain is happy to point things out. It is not a scripted tour.</p></li>
            <li><span class="t">Back</span><strong>The dock after the light</strong><p>A 2 hour or 3 hour trip covers the sunset itself. Take 4 hours if you want a swim before the light goes.</p></li>
          </ol>
          <p>Proposals and anniversaries use this same timing. See <a href="/experiences/proposal-yacht-charter-miami">proposal yacht charters</a> if that is the reason for the cruise.</p>
        """,
        faq=_core_faq(
            "How much is a sunset yacht cruise in Miami?",
            "The 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
            "Each rate is for 4 hours and includes the captain, crew, fuel, taxes and fees. "
            "A 2 hour or 3 hour sunset trip is the same price.",
            [("Is a sunset cruise a shared tour?",
              "No. The yacht is private. Your group is the only group on board, and there is no ticketed sunset departure.")],
        ),
        chips=[home, prices, ("/destinations/star-island-boat-tour-miami", "Star Island"),
               ("/experiences/proposal-yacht-charter-miami", "Proposals"),
               ("/experiences/birthday-yacht-party-miami", "Birthdays")] + boats,
    ))

    pages.append(dict(
        old="birthday-yacht-party-miami",
        title="Birthday Yacht Party Miami | Private from $1,500",
        desc="Birthday yacht party in Miami on a private yacht with captain and crew. 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000 for 4 hours.",
        service="Birthday yacht party in Miami",
        image=GALLERY["birthday"][0][0],
        og_alt="Aerial view of the 50' Isabella, a private birthday yacht in Miami",
        h1="Birthday Yacht Party in Miami",
        kicker="One boat, one guest list",
        lede="A birthday yacht party in Miami is a private charter with the day built around one person: the route, the swim, and whoever you invite. The boat is not shared with another party. You choose the 50' Isabella, the 75' Aicon, or the 85' Empire II.",
        gallery="birthday",
        story="""
          <h2>What the day is for</h2>
          <p>Most birthday charters want three things: a photo of the group with the skyline, time in the water, and a deck that is only theirs. The usual route leaves the Miami River, runs past downtown and Star Island, and stops at Nixon's Sandbar when you want to swim. Tell us if the birthday person cares more about the sunset than the sandbar and we will move the hours. A 2 hour or 3 hour trip is the same price as 4 hours.</p>
          <p>Bring the playlist on a phone. Tell us what you want to bring when you book, including a cake, and we will say what fits on that yacht. We do not publish a catering menu. On the 50' Isabella there is ice on board and guests may bring alcohol. For the other two yachts, ask, and we will answer for that boat only.</p>
          <h2>A birthday afternoon</h2>
          <ol class="myc-timeline">
            <li><span class="t">Board</span><strong>The river dock</strong><p>668 NW North River Dr. Come a few minutes early so the group is on board together.</p></li>
            <li><span class="t">Photos</span><strong>Skyline and Star Island</strong><p>The open bow and the flybridge are the spots. Commercial photo and video are allowed if you are bringing a photographer.</p></li>
            <li><span class="t">Swim</span><strong>Nixon's Sandbar</strong><p>The close sandbar off Key Biscayne. The captain times it around the tide. Children are welcome and children's life jackets are on board.</p></li>
            <li><span class="t">Back</span><strong>Same dock</strong><p>The charter ends on the river. If you wanted a party boat rather than a birthday plan, the <a href="/experiences/party-boat-rental-miami">party boat page</a> is the same three yachts.</p></li>
          </ol>
        """,
        faq=_core_faq(
            "How much is a birthday yacht party in Miami?",
            "The 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
            "Each rate is for 4 hours and includes the captain, crew, fuel, taxes and fees. "
            "A 2 hour or 3 hour trip is the same price.",
            [("Can we bring a cake and decorations?",
              "Tell us what you want to bring when you book and we will say what fits on the yacht you choose. We do not set out a catering package.")],
        ),
        chips=[home, prices, ("/experiences/party-boat-rental-miami", "Party boats"),
               ("/experiences/bachelorette-yacht-party-miami", "Bachelorette parties"),
               ("/destinations/sandbar-yacht-charter-miami", "Sandbar"),
               ("/experiences/private-sunset-cruise-miami", "Sunset cruises")] + boats,
    ))

    pages.append(dict(
        old="wedding-yacht-charter-miami",
        title="Wedding Yacht Miami | Private Charter from $1,500",
        desc="Wedding yacht charter in Miami. Ceremonies on board are welcome. 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000, captain and crew included.",
        service="Wedding yacht charter in Miami",
        image=GALLERY["wedding"][0][0],
        og_alt="Dining table in the salon of the 75' Aicon, used for weddings on board",
        h1="Wedding Yacht Charter in Miami",
        kicker="Ceremony on board, if you want one",
        lede="A wedding yacht in Miami can hold the ceremony, the cruise, or both. Ceremonies on board are welcome. You bring the officiant. The charter is private, on the 50' Isabella, the 75' Aicon, or the 85' Empire II, and it leaves from the Miami River dock.",
        gallery="wedding",
        story="""
          <h2>What fits in the hours</h2>
          <p>A 4 hour charter covers boarding, a short ceremony, and a cruise past the skyline and the islands. A 2 hour or 3 hour trip is the same price if you want the ceremony and a shorter loop. Vows in front of an officiant you hire are welcome on board. We do not supply the officiant, the license, or a planner. Tell us the order of the day when you book so the captain holds the boat steady for the part that needs it.</p>
          <p>The 50' Isabella is the smaller boat: flybridge, bow, and a salon, which suits an elopement or a handful of witnesses. The 75' Aicon has a teak salon with a dining table. The 85' Empire II has a salon, an aft dining deck, bow sunpads and a jacuzzi on board. Commercial photo and video are allowed, so a photographer you hire can work the whole charter.</p>
          <h2>The order of a wedding charter</h2>
          <ol class="myc-timeline">
            <li><span class="t">Board</span><strong>Everyone at one dock</strong><p>668 NW North River Dr, Miami, FL 33136. Share that address with guests. We do not pick up at a second marina.</p></li>
            <li><span class="t">Ceremony</span><strong>On board, once you are off the river</strong><p>The captain picks a stretch of water that holds still. You run the ceremony. We run the boat.</p></li>
            <li><span class="t">Cruise</span><strong>Skyline, islands, or a sunset</strong><p>The rest of the hours are the ride. Pair it with a <a href="/experiences/private-sunset-cruise-miami">sunset cruise</a> if the light is the point.</p></li>
            <li><span class="t">Back</span><strong>The river dock</strong><p>The charter ends where it started. Children are welcome and children's life jackets are on board if the wedding party includes them.</p></li>
          </ol>
        """,
        faq=_core_faq(
            "How much is a wedding yacht in Miami?",
            "The 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
            "Each rate is for 4 hours and includes the captain, crew, fuel, taxes and fees. "
            "A 2 hour or 3 hour trip is the same price.",
            [("Can we hold the ceremony on the yacht?",
              "Yes. Wedding ceremonies on board are welcome. You bring the officiant. Tell us the plan when you book so the captain can hold the boat for it.")],
        ),
        chips=[home, prices, ("/experiences/private-sunset-cruise-miami", "Sunset cruises"),
               ("/experiences/proposal-yacht-charter-miami", "Proposals"),
               ("/experiences/yacht-photoshoot-miami", "Photo and video")] + boats,
    ))

    pages.append(dict(
        old="star-island-boat-tour-miami",
        title="Star Island Celebrity Homes Boat Tour | Miami",
        desc="Private Star Island boat tour of the celebrity homes. 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000. A 2 or 3 hour loop is the same price.",
        service="Star Island celebrity homes boat tour",
        image=GALLERY["star"][0][0],
        og_alt="View from the bow of the 50' Isabella on a Star Island boat tour",
        h1="Star Island Celebrity Homes Boat Tour",
        kicker="From the water, on your yacht",
        lede="The houses on Star Island, Palm Island and Hibiscus Island face the water, which is the only way to see them. This is a private charter, not a ticketed tour boat. A 2 hour or 3 hour celebrity homes loop is available, and it is the same price as the 4 hour charter on that yacht.",
        gallery="star",
        story="""
          <h2>Two or three hours, same price</h2>
          <p>The island loop does not need a full afternoon. Leave the Miami River, come out into the bay, and idle past Star, Palm and Hibiscus. Fisher Island and the downtown skyline sit on the same ride if you want them. A 2 hour or 3 hour trip covers that loop. The price is the same as 4 hours on the 50' Isabella, the 75' Aicon, or the 85' Empire II, so the shorter trip is a matter of time, not a discount. Take 4 hours if you also want a swim at Nixon's Sandbar.</p>
          <p>Your captain knows the bay and the islands and is happy to point things out as you pass. It is not a scripted guided tour, and there is no recorded commentary. The homes are private. You see them from the channel. You do not go ashore, and the charter does not dock at Star Island.</p>
          <h2>The loop</h2>
          <ol class="myc-timeline">
            <li><span class="t">Board</span><strong>Miami River dock</strong><p>668 NW North River Dr, Miami, FL 33136. About 10 minutes from Brickell and about 15 from Miami Beach.</p></li>
            <li><span class="t">Islands</span><strong>Star, Palm and Hibiscus</strong><p>Waterfront houses behind the seawalls, seen from your own deck. The captain points homes out. Ask if you want a name. We do not publish a list of who lives where.</p></li>
            <li><span class="t">Optional</span><strong>Fisher Island and the skyline</strong><p>Worth it on the longer charter. The shipping channel and South Beach sit across the water.</p></li>
            <li><span class="t">Back</span><strong>The same dock</strong><p>A sunset timing works well on this route. See <a href="/experiences/private-sunset-cruise-miami">private sunset cruises</a> if the light matters more than the houses.</p></li>
          </ol>
        """,
        faq=_core_faq(
            "How much is a Star Island celebrity homes boat tour?",
            "The 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
            "Each rate is for 4 hours and includes the captain, crew, fuel, taxes and fees. "
            "A 2 hour or 3 hour celebrity homes loop is the same price.",
            [("Is this a guided tour with commentary?",
              "It is a private charter, not a scripted tour. Your captain knows the bay and the islands and is happy to point things out along the way. There is no microphone script and no shared tour boat.")],
        ),
        chips=[home, prices, ("/experiences/private-sunset-cruise-miami", "Sunset cruises"),
               ("/destinations/sandbar-yacht-charter-miami", "Nixon's sandbar"),
               ("/destinations/haulover-sandbar-boat-party-miami", "Haulover sandbar")] + boats,
    ))

    pages.append(dict(
        old="bachelorette-yacht-party-miami",
        title="Bachelorette Yacht Party Miami | From $1,500",
        desc="Bachelorette yacht party in Miami on a private yacht. 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000. Jet skis are $150 extra.",
        service="Bachelorette yacht party in Miami",
        image=GALLERY["bachelorette"][0][0],
        og_alt="Flybridge lounge of the 50' Isabella for a bachelorette yacht party",
        h1="Bachelorette Yacht Party in Miami",
        kicker="A private boat for the group",
        lede="A bachelorette yacht party in Miami is a private charter: the group you invite, a captain and crew, and the bay. It is not a shared party boat. The 50' Isabella, the 75' Aicon and the 85' Empire II are the three yachts on this page.",
        gallery="bachelorette",
        story="""
          <h2>The boat, not a bar crawl</h2>
          <p>The afternoon most groups ask for is simple. Board on the Miami River, run out past the skyline and Star Island, and stop to swim at Nixon's Sandbar if the tide is right. The music is whatever the group plays. On the 50' Isabella there is ice on board and guests may bring alcohol. Ask about the 75' Aicon and the 85' Empire II when you book.</p>
          <p>The 50' Isabella is the flybridge boat, open to the breeze. The 75' Aicon adds a salon with white sofas if part of the group wants shade. The 85' Empire II adds a jacuzzi on board, a salon and an aft dining deck. Jet skis are $150 extra on regular dates, and they are never included. Ask when you book if you want one. A matching page for the other party is the <a href="/experiences/bachelor-party-yacht-miami">bachelor party yacht</a>.</p>
          <h2>The hours</h2>
          <ol class="myc-timeline">
            <li><span class="t">Board</span><strong>One dock for the whole group</strong><p>668 NW North River Dr, Miami, FL 33136. Send the address with the invitation.</p></li>
            <li><span class="t">Out</span><strong>Skyline and Star Island</strong><p>The open decks are the point. The captain is happy to pass the islands slowly.</p></li>
            <li><span class="t">Swim</span><strong>Nixon's, if you want it</strong><p>The close sandbar off Key Biscayne. Say so when you book. Haulover is a different day, on its <a href="/destinations/haulover-sandbar-boat-party-miami">own page</a>.</p></li>
            <li><span class="t">Length</span><strong>2, 3 or 4 hours, one price</strong><p>A 2 hour or 3 hour trip is the same price as the 4 hour charter. Take 4 hours if the swim is part of the plan.</p></li>
          </ol>
        """,
        faq=_core_faq(
            "How much is a bachelorette yacht party in Miami?",
            "The 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. "
            "Each rate is for 4 hours and includes the captain, crew, fuel, taxes and fees. "
            "A 2 hour or 3 hour trip is the same price. Jet skis are $150 extra on regular dates.",
            [("Is the boat private?",
              "Yes. Your group is the only group on board. Seats are not sold to other parties.")],
        ),
        chips=[home, prices, ("/experiences/bachelor-party-yacht-miami", "Bachelor parties"),
               ("/experiences/party-boat-rental-miami", "Party boats"),
               ("/experiences/birthday-yacht-party-miami", "Birthdays"),
               ("/experiences/private-sunset-cruise-miami", "Sunset cruises")] + boats,
    ))

    for spec in pages:
        spec["body"] = _shell_body(
            bs, spec["old"], spec["h1"], spec["lede"], spec["kicker"],
            spec["gallery"], spec["story"], spec["faq"], spec["chips"],
        )
        _page(bs, spec)
