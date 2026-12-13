# -*- coding: utf-8 -*-
"""Content spec for the Oct 2026 tourist landing pages. Facts: owner-confirmed only.

The occasion slugs in seo-tools/occasions.py are rebuilt by build_site.py.
generate_pages.py skips them so this spec cannot put the old copy back.
"""

SITE = "https://miamiyachtcollective.com/"

BOATS = {
    "flybridge":     ("50' Flybridge", "$1,000 / 4 hours"),
    "empire":        ("85' Empire II with Jacuzzi", "$5,000 / 4 hours"),
    "aicon":      ("75' Aicon", "$3,500 / 4 hours"),
    "azimut-lchaim": ("65' Azimut L'chaim", "$3,000 / 4 hours"),
    "anvera":        ("62' Anvera", "$1,700 / 4 hours"),
    "azimut":        ("55' Azimut", "$1,600 / 4 hours"),
    "isabella":      ("50' Isabella", "$1,500 / 4 hours"),
    "axopar-brabus": ("28' Axopar Brabus", "$1,500 / 4 hours"),
    "yamaha-255xd":  ("25' Yamaha 255XD", "$1,500 / 4 hours"),
}
BOATS_ES = {
    "flybridge":     ("Flybridge de 50'", "$1,000 / 4 horas"),
    "empire":        ("Empire II de 85' con jacuzzi", "$5,000 / 4 horas"),
    "aicon":      ("Aicon de 75'", "$3,500 / 4 horas"),
    "azimut-lchaim": ("Azimut L'chaim de 65'", "$3,000 / 4 horas"),
    "anvera":        ("Anvera de 62'", "$1,700 / 4 horas"),
    "azimut":        ("Azimut de 55'", "$1,600 / 4 horas"),
    "isabella":      ("Isabella de 50'", "$1,500 / 4 horas"),
    "axopar-brabus": ("Axopar Brabus de 28'", "$1,500 / 4 horas"),
    "yamaha-255xd":  ("Yamaha 255XD de 25'", "$1,500 / 4 horas"),
}
BOATS_PT = {
    "flybridge":     ("Flybridge de 50 pés", "$1,000 / 4 horas"),
    "empire":        ("Empire II de 85 pés com jacuzzi", "$5,000 / 4 horas"),
    "aicon":      ("Aicon de 75 pés", "$3,500 / 4 horas"),
    "azimut-lchaim": ("Azimut L'chaim de 65 pés", "$3,000 / 4 horas"),
    "anvera":        ("Anvera de 62 pés", "$1,700 / 4 horas"),
    "azimut":        ("Azimut de 55 pés", "$1,600 / 4 horas"),
    "isabella":      ("Isabella de 50 pés", "$1,500 / 4 horas"),
    "axopar-brabus": ("Axopar Brabus de 28 pés", "$1,500 / 4 horas"),
    "yamaha-255xd":  ("Yamaha 255XD de 25 pés", "$1,500 / 4 horas"),
}

# ---- photo catalog (existing -800 webp copies) ----
P = {
    "isabella_aerial": ("photos/50-isabella/isabella50-01-800.webp", "Aerial view of the 50' Isabella with guests on the flybridge"),
    "isabella_bay": ("photos/50-isabella/isabella50-02-800.webp", "50' Isabella on Biscayne Bay seen from above"),
    "isabella_bow": ("photos/50-isabella/isabella50-03-800.webp", "Bow sunpad of the 50' Isabella facing the Miami skyline"),
    "isabella_fly": ("photos/50-isabella/isabella50-04-800.webp", "Shaded flybridge seating on the 50' Isabella with Miami skyline views"),
    "isabella_aft": ("photos/50-isabella/isabella50-10-800.webp", "Aft deck seating on the 50' Isabella"),
    "lchaim_fisher": ("photos/azimut-lchaim-65/4-800.webp", "Azimut L'chaim cruising past Fisher Island"),
    "lchaim_bow": ("photos/azimut-lchaim-65/2-800.webp", "Guests on the bow of the Azimut L'chaim off Fisher Island"),
    "lchaim_crew": ("photos/azimut-lchaim-65/32-800.webp", "Crew serving drinks to guests on the Azimut L'chaim"),
    "lchaim_aft": ("photos/azimut-lchaim-65/60_AZI_WEB-6-800.webp", "Aft deck table with the Brickell skyline behind the Azimut L'chaim"),
    "lchaim_dining": ("photos/azimut-lchaim-65/60_AZI_WEB-8-800.webp", "Aft deck dining area of the Azimut L'chaim in downtown Miami"),
    "lchaim_sunpad": ("photos/azimut-lchaim-65/60_AZI_WEB-13-800.webp", "Bow sunpad of the Azimut L'chaim facing downtown Miami"),
    "lchaim_swim": ("photos/azimut-lchaim-65/62_Azimut_Priceless_WEB-57-800.webp", "Guests on the swim platform of the Azimut L'chaim"),
    "lchaim_fly": ("photos/azimut-lchaim-65/60_AZI_WEB-16-800.webp", "Flybridge seating and table on the Azimut L'chaim"),
    "lchaim_run": ("photos/azimut-lchaim-65/1-800.webp", "65-foot Azimut L'chaim cruising off Miami"),
    "empire_hero": ("photos/empire-85/empire85-01-800.webp", "85' Empire II motor yacht at rest on the water in Miami"),
    "empire_run": ("photos/empire-85/empire85-02-800.webp", "85' Empire II running on the bay with the Miami skyline behind"),
    "empire_deck": ("photos/empire-85/empire85-03-800.webp", "Outdoor dining table on the 85' Empire II facing the shoreline"),
    "empire_salon": ("photos/empire-85/empire85-05-800.webp", "Salon of the 85' Empire II with cream seating and wood finishes"),
    "aicon_bay": ("photos/aicon-75/aicon75-01-800.webp", "75' Aicon motor yacht on Biscayne Bay with the Miami skyline behind"),
    "aicon_fly": ("photos/aicon-75/aicon75-05-800.webp", "Flybridge lounge with orange cushions on the 75' Aicon"),
    "aicon_table": ("photos/aicon-75/aicon75-10-800.webp", "Dining table in the salon of the 75' Aicon beside the helm seats"),
    "anvera_skyline": ("photos/anvera-62/anveras-9-800.webp", "Aerial view of the 62-foot Anvera with the Miami skyline behind"),
    "anvera_brickell": ("photos/anvera-62/anveras-41-800.webp", "Anvera 62 running through downtown Miami near Brickell"),
    "anvera_loungers": ("photos/anvera-62/anveras-12-800.webp", "Aft sun loungers on the 62-foot Anvera yacht"),
    "axopar_speed": ("photos/axopar-brabus-28/photo-feb-17-2026-3-18-28-pm-1-800.webp", "Axopar 28 Brabus running at speed off Miami"),
    "axopar_bay": ("photos/axopar-brabus-28/1-800.webp", "28-foot Axopar Brabus Edition sport boat on Biscayne Bay"),
    "axopar_seats": ("photos/axopar-brabus-28/photo-feb-17-2026-3-18-28-pm-5-800.webp", "Rear bench seating on the Axopar 28 Brabus boat"),
    "yamaha_helm": ("photos/yamaha-255xd-25/easyfowey-9-800.webp", "Helm and cockpit of the Yamaha 255XD on Biscayne Bay"),
    "yamaha_4": ("photos/yamaha-255xd-25/easyfowey-4-800.webp", "25-foot Yamaha 255XD jet boat in Miami"),
}

STEPS_EN = """<div class="myc-steps">
  <div class="myc-step"><div class="num">Step 1</div><h3>Call or WhatsApp</h3><p>Tell us your date, group size and the occasion. We answer 24/7 and check live availability while you&rsquo;re on the line.</p></div>
  <div class="myc-step"><div class="num">Step 2</div><h3>We match the yacht</h3><p>We recommend the right boat from our 8-vessel fleet for your group and budget: no platforms, no broker markup.</p></div>
  <div class="myc-step"><div class="num">Step 3</div><h3>Step aboard</h3><p>Meet us at our Miami River dock, about 10 minutes from Brickell and 15 from Miami Beach, and your captain takes it from there.</p></div>
</div>"""
STEPS_ES = """<div class="myc-steps">
  <div class="myc-step"><div class="num">Paso 1</div><h3>Llame o escriba por WhatsApp</h3><p>Díganos la fecha, cuántos son y la ocasión. Atendemos 24/7 en español y revisamos la disponibilidad real mientras hablamos.</p></div>
  <div class="myc-step"><div class="num">Paso 2</div><h3>Elegimos el yate</h3><p>Le recomendamos el barco ideal de nuestra flota de 8 embarcaciones según su grupo y presupuesto: sin plataformas ni comisiones de intermediarios.</p></div>
  <div class="myc-step"><div class="num">Paso 3</div><h3>Suba a bordo</h3><p>Nos vemos en nuestro muelle del río Miami, a unos 10 minutos de Brickell y 15 de Miami Beach, y su capitán se encarga del resto.</p></div>
</div>"""
STEPS_PT = """<div class="myc-steps">
  <div class="myc-step"><div class="num">Passo 1</div><h3>Ligue ou mande WhatsApp</h3><p>Diga a data, quantas pessoas e a ocasião. Atendemos 24 horas, em inglês e espanhol, e conferimos a disponibilidade na hora.</p></div>
  <div class="myc-step"><div class="num">Passo 2</div><h3>Escolhemos o iate</h3><p>Indicamos o barco certo da nossa frota de 9 embarcações para o seu grupo e orçamento: sem plataformas nem comissão de intermediários.</p></div>
  <div class="myc-step"><div class="num">Passo 3</div><h3>Embarque</h3><p>Encontro no nosso píer no Miami River, cerca de 10 minutos de Brickell e 15 de Miami Beach, e o capitão cuida do resto.</p></div>
</div>"""

PAGES = []

# ---------------------------------------------------------------- 1. Star Island
PAGES.append(dict(
    slug="star-island-boat-tour-miami",
    lang="en",
    title="Private Star Island Boat Tour Miami | From $1,000",
    desc="See the Star Island celebrity homes from your own private yacht. Captain and crew included, leaving from the Miami River. Isabella $1,500 for 4 hours.",
    h1="Private Star Island Boat Tour in Miami",
    crumb="Star Island Boat Tour",
    lede="See the celebrity mansions of Star Island, Palm Island and Hibiscus Island from your own private yacht: no ticket line, no crowd, no shared deck. Captain and crew included, from $1,000 for 4 hours.",
    facts=[("Starting at", "$1,000 / 4 hrs"), ("Route", "Star Island, Fisher Island &amp; the skyline"), ("Booking", "Call or WhatsApp, 24/7")],
    og=P["lchaim_fisher"][0],
    wa="Hi! I'd like to book a private Star Island boat tour in Miami. My date:",
    body=f"""
<h2>The celebrity homes tour, without the tour boat</h2>
<p>Every visitor to Miami hears about Star Island: the gated island of waterfront mansions between downtown and South Beach where the famous have lived for a century. The usual way to see it is a ticketed sightseeing boat with a hundred strangers and a microphone. The better way is a private yacht. Your group, your captain, your pace, and the islands that tour companies sell as Millionaire's Row right off the rail.</p>
<p>Our charters leave from the Miami River, which puts you on Biscayne Bay within minutes. From there the route runs past Star Island, Palm Island and Hibiscus Island, along the Venetian Islands, down past Fisher Island and back along the downtown and Brickell skyline. You can slow down where you want, stop for a swim, and make it a sunset cruise if the timing works.</p>

<h2>What you cruise past</h2>
<ul>
<li><strong>Star Island:</strong> The famous one. A single loop road of waterfront estates behind a guarded gate, best seen exactly the way we see it: from the water.</li>
<li><strong>Palm and Hibiscus Islands:</strong> Star Island's quieter neighbors on the MacArthur Causeway, lined with the same scale of homes.</li>
<li><strong>The Venetian Islands:</strong> A chain of residential islands strung along the Venetian Causeway between Miami and Miami Beach.</li>
<li><strong>Fisher Island:</strong> The private island at the mouth of Government Cut, reachable only by boat or ferry.</li>
<li><strong>The skyline:</strong> Downtown Miami and Brickell from the bay, which is the view every photo of Miami is trying to get.</li>
</ul>

<h2>How to plan it</h2>
{STEPS_EN}

<h2>A private Star Island cruise, hour by hour</h2>
<ul>
<li><strong>Hour 1:</strong> Board on the Miami River and cruise downriver past the Brickell towers into Biscayne Bay.</li>
<li><strong>Hour 2:</strong> Loop Star Island, Palm Island and Hibiscus Island, then run the Venetian Islands with South Beach ahead of you.</li>
<li><strong>Hour 3:</strong> Down past Fisher Island and Government Cut. Drop anchor for a swim if the group wants it.</li>
<li><strong>Hour 4:</strong> The slow ride home along the skyline. Book the late slot and this is your sunset.</li>
</ul>
<p>Want the water stop to be the main event instead? Pair the islands with a <a href="sandbar-yacht-charter-miami.html">sandbar day</a> at Nixon's Sandbar.</p>

<h2>On the water off Star Island</h2>
{{GALLERY}}

<h2>Boats for a Star Island tour</h2>
{{TABLE}}
<p>Browse the <a href="yacht.html">full 8-yacht fleet</a> or compare every rate on the <a href="miami-yacht-rental-prices.html">price guide</a>. Staying on the beach side? See <a href="south-beach-yacht-rental.html">yacht rental from South Beach</a>.</p>
""",
    gallery=["lchaim_fisher", "lchaim_bow", "anvera_brickell", "isabella_bow"],
    table=[("isabella", "Flybridge views and a swim platform"), ("axopar-brabus", "Fast sport boat for a couple or small group"), ("azimut-lchaim", "Three decks for a group that wants the full cruise"), ("empire", "The 85-foot Empire II with a jacuzzi on board")],
    faq=[
        ("How much does a private Star Island boat tour cost?", "From $1,000 for 4 hours on the 50' Flybridge, with a licensed captain and crew included. The 50' Isabella is $1,500 for 4 hours, and the fleet runs up to the 85' Empire II at $5,000."),
        ("Can you see the celebrity homes from the boat?", "Yes. The homes on Star, Palm and Hibiscus Islands face the water, so a boat is the only way to see them up close. Your captain runs the loop at a slow pace so you can take it in."),
        ("How long is the tour?", "Every charter is 4 hours. The Star Island loop takes a fraction of that, so the rest of the time is yours: cruise the skyline, swim off the boat, or time the return for sunset."),
        ("Where does the boat leave from?", "Our dock on the Miami River at 668 NW N River Dr, about 10 minutes from Brickell and 15 from Miami Beach. Star Island is a short cruise from the river mouth."),
        ("Is this a guided tour with commentary?", "It is a private charter, not a scripted tour. Your captain knows the bay and the islands and is happy to point things out along the way."),
    ],
    cta=("See Star Island from your own yacht", "Afternoon and sunset slots fill first. Call or WhatsApp and we'll hold the boat for your date today."),
    related=[("private-sunset-cruise-miami.html", "Private sunset cruise"), ("sandbar-yacht-charter-miami.html", "Sandbar charter"), ("yacht-charter-before-cruise-miami.html", "Before or after your cruise"), ("south-beach-yacht-rental.html", "South Beach yacht rental")],
    service=("Private Star Island Boat Tour", "Private yacht charter past the celebrity homes of Star Island, Palm Island, Hibiscus Island and Fisher Island in Miami. Licensed captain and crew included. From $1,000 for 4 hours.", "1000"),
))

# ---------------------------------------------------------------- 2. South Beach
PAGES.append(dict(
    slug="south-beach-yacht-rental",
    lang="en",
    title="South Beach Yacht Rental | Private Charter From $1,000",
    desc="South Beach yacht rental on Biscayne Bay, past Star Island and Fisher Island. 4 hours with captain: 50' Flybridge $1,000, 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000.",
    h1="South Beach Yacht Rental",
    crumb="South Beach",
    lede="A South Beach yacht rental for guests staying around Ocean Drive, Collins Avenue and Lincoln Road: your own yacht with a captain, boarding on the Miami River and cruising Biscayne Bay past Star Island and Fisher Island, back in time for dinner. Everything starts at $1,000 for 4 hours.",
    facts=[("Starting at", "$1,000 / 4 hrs"), ("From South Beach", "About 15 minutes to the dock"), ("Booking", "Call or WhatsApp, 24/7")],
    og=P["isabella_aerial"][0],
    wa="Hi! I'm staying in South Beach and I'd like to rent a yacht. My date:",
    body=f"""
<h2>The boat day from South Beach</h2>
<p>South Beach is where most Miami trips are based, and a yacht is the best half-day you can add to one. Our charters board on the Miami River, about 15 minutes from Ocean Drive by car or rideshare across the MacArthur Causeway. Within minutes of leaving the dock you are on Biscayne Bay with the skyline behind you and the islands ahead.</p>
<p>Every charter is private: your group only, with a licensed captain and crew included in the price. Pick the boat, pick the date, and tell us whether you want a swim stop at the sandbar, a loop of the celebrity islands, or a sunset run along the skyline.</p>

<h2>Getting to the dock from South Beach</h2>
<ul>
<li><strong>Address:</strong> 668 NW N River Dr, Miami, FL 33136, on the Miami River.</li>
<li><strong>From Ocean Drive, Collins Avenue or Lincoln Road:</strong> About 15 minutes by car via the MacArthur Causeway, which runs right past Star Island on the way.</li>
<li><strong>Rideshare:</strong> Straightforward to the address above; we will confirm the exact meeting point when you book.</li>
</ul>
<p>Staying farther up the island in Mid-Beach or North Beach? Our <a href="yacht-rental-miami-beach.html">yacht rental in Miami Beach</a> page covers the rest of the city, and <a href="yacht-rental-brickell.html">Brickell and Downtown</a> covers the mainland side of the bay.</p>

<h2>How to plan it</h2>
{STEPS_EN}

<h2>Where a South Beach charter goes</h2>
<ul>
<li><strong>Star Island, Palm and Hibiscus Islands:</strong> The celebrity-home islands you drove past on the causeway, seen from the water on a <a href="star-island-boat-tour-miami.html">private Star Island tour</a>.</li>
<li><strong>Fisher Island and Government Cut:</strong> The private island and the shipping channel at the southern tip of South Beach.</li>
<li><strong>Nixon's Sandbar:</strong> Shallow, clear water off Key Biscayne for the swim stop.</li>
<li><strong>The skyline:</strong> Downtown and Brickell from Biscayne Bay, best at sunset.</li>
</ul>

<h2>South Beach from the water</h2>
<p>From the sand, South Beach faces the ocean. From a yacht you see the other side of the neighborhood. Charters run on Biscayne Bay, which is sheltered from the open ocean by Miami Beach and Key Biscayne, so the view is the bay side of South Beach: the MacArthur Causeway you crossed on the way to the dock, the islands along it and the towers at the southern end of the island.</p>
<p>At that southern tip, Government Cut is the channel ships use to reach PortMiami, and Fisher Island sits on its south side with no road to it. It is the part of South Beach you cannot see from Ocean Drive. Tell us when you book if you want Fisher Island included, the same way it can be added to the <a href="star-island-boat-tour-miami.html">Star Island boat tour</a>. The captain picks the exact line for the day's conditions.</p>

<h2>Fitting a charter into a South Beach day</h2>
<p>A 4 hour charter fits between a morning on the beach and dinner on Ocean Drive. For the best light on the skyline, start in the late afternoon so the last hour on the water runs into sunset, which in Miami is about 5:30 pm in early December and about 8:15 pm in late June. Our guide to the <a href="best-time-yacht-charter-miami.html">best time for a yacht charter in Miami</a> covers seasons and weather, and the <a href="what-to-bring-yacht-charter-miami.html">what to bring list</a> covers the rest. If a swim matters more than the skyline, the <a href="sandbar-yacht-charter-miami.html">Nixon's Sandbar charter</a> anchors off Key Biscayne.</p>

<h2>On the water</h2>
{{GALLERY}}

<h2>The three charters for a South Beach day</h2>
<p>Everything starts at $1,000. The <a href="isabella.html">50' Isabella</a> is $1,500, the <a href="aicon.html">75' Aicon</a> is $3,500 and the <a href="empire.html">85' Empire II</a> is $5,000. On all three, the rate includes a licensed captain, fuel, taxes and fees, ice, towels, floaties and a Bluetooth sound system, and the price is for the whole boat, not per person. Pick a date and <a href="booking.html">book your charter</a>.</p>

<h2>Boats popular with South Beach guests</h2>
{{TABLE}}
<p>Browse the <a href="yacht.html">full 8-yacht fleet</a> or compare every rate on the <a href="miami-yacht-rental-prices.html">price guide</a>.</p>
""",
    gallery=["isabella_aerial", "lchaim_fisher", "axopar_speed", "empire_hero"],
    table=[("isabella", "Flybridge yacht with a bow sunpad"), ("anvera", "Open-deck Italian yacht, loungers at the stern"), ("axopar-brabus", "Sport boat for a couple or small group"), ("azimut-lchaim", "Three decks and a bow sunpad"), ("empire", "The 85-foot Empire II with a jacuzzi on board")],
    faq=[
        ("Do you pick up in South Beach?", "Charters board at our Miami River dock, about 15 minutes from South Beach by car. We confirm the meeting point with you when you book."),
        ("How much does a yacht rental near South Beach cost?", "Everything starts at $1,000. The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500 and the 85' Empire II is $5,000, each for a 4 hour private charter with a licensed captain and crew included."),
        ("Can we do a sunset cruise?", "Yes. Tell us when you book and we schedule the 4 hours so the last hour runs along the skyline at sunset. See the private sunset cruise page for the route."),
        ("Do we need a license or experience?", "No. Every charter comes with a licensed captain and crew."),
        ("What is included in a South Beach yacht rental?", "On the 50' Isabella, the 75' Aicon and the 85' Empire II, the rate includes a licensed captain, fuel, taxes and fees, ice, towels, floaties and a Bluetooth sound system. The price is for the whole boat for 4 hours, not per person."),
        ("Can we see South Beach from the yacht?", "Yes, from the bay side. Charters run on Biscayne Bay, so you see South Beach from the west: the MacArthur Causeway and its islands, the southern tip of the island and, if you ask when you book, Fisher Island across Government Cut. The captain picks the exact line for the day's conditions."),
    ],
    cta=("Book your South Beach boat day", "Weekend and sunset slots go first. Call or WhatsApp and we'll hold the boat for your date today."),
    related=[("star-island-boat-tour-miami.html", "Star Island boat tour"), ("yacht-rental-miami-beach.html", "Miami Beach yacht rental"), ("private-sunset-cruise-miami.html", "Private sunset cruise"), ("yacht-party-miami.html", "Yacht parties")],
    service=("South Beach Yacht Rental", "Private yacht and boat charters for South Beach visitors, boarding on the Miami River about 15 minutes away. Licensed captain and crew included. From $1,000 for 4 hours.", "1000"),
))

# ---------------------------------------------------------------- 3. Art Basel
PAGES.append(dict(
    slug="art-basel-yacht-charter-miami",
    lang="en",
    title="Art Basel Yacht Charter Miami | Private From $1,000",
    desc="Private yacht charters for Art Basel Miami Beach week, captain and crew included. From $1,000 for 4 hours. Book by call, WhatsApp or text.",
    h1="Art Basel Yacht Charter in Miami",
    crumb="Art Basel",
    lede="Art Basel Miami Beach runs December 4 to 6, 2026. Get off the convention floor and onto the water: private yachts with captain and crew, at our regular prices, from $1,000 for 4 hours.",
    facts=[("Dates", "Dec 4 to 6, 2026 (previews Dec 2 to 3)"), ("Starting at", "$1,000 / 4 hrs"), ("Booking", "Call or WhatsApp, 24/7")],
    og=P["empire_hero"][0],
    wa="Hi! I'd like to book a yacht during Art Basel week in Miami. My date:",
    body=f"""
<h2>Basel week on the water</h2>
<p>For one week in December the whole art world is in Miami Beach, and the best seat in the city is on a boat. A private yacht gives your group a few hours away from the fair crowds, with the skyline, the islands and the sunset as the backdrop. Collectors use it to host clients, galleries use it to entertain, and groups of friends use it to turn an afternoon off into the best day of the trip.</p>
<p>We do not add an event surcharge. Art Basel week is priced like any other week: every charter is 4 hours with a licensed captain and crew included, from $1,000 on the 50' Flybridge ($1,500 on the 25' Yamaha 255XD and the 50' Isabella) to $5,000 on the 85' Empire II with its jacuzzi.</p>

<h2>Art Basel Miami Beach 2026 dates</h2>
<ul>
<li><strong>VIP preview days:</strong> December 2 and 3, 2026.</li>
<li><strong>Public days:</strong> December 4 to 6, 2026, at the Miami Beach Convention Center.</li>
<li><strong>Our dock:</strong> 668 NW N River Dr on the Miami River, about 15 minutes from the Convention Center by car.</li>
</ul>
<p>Boats book out around the fair, so the earlier you call, the more of the fleet is open on your date.</p>

<h2>How to plan it</h2>
{STEPS_EN}

<h2>Three ways to do Basel on a yacht</h2>
<ul>
<li><strong>Client hospitality:</strong> A <a href="corporate-yacht-charter-miami.html">corporate charter</a> on the 65' Azimut L'chaim, 75' Aicon or 85' Empire II: the aft deck for conversation, the flybridge for the view, and a dock 15 minutes from the fair.</li>
<li><strong>The sunset escape:</strong> A late-afternoon slot so the last hour runs the <a href="private-sunset-cruise-miami.html">skyline at sunset</a> before the night's events.</li>
<li><strong>The daytime reset:</strong> Star Island, Fisher Island and a swim at Nixon's Sandbar on the 50' Isabella or 62' Anvera, back in time for the evening openings.</li>
</ul>

<h2>On the water in December</h2>
{{GALLERY}}

<h2>Yachts for Art Basel week</h2>
{{TABLE}}
<p>Browse the <a href="yacht.html">full 8-yacht fleet</a> or compare every rate on the <a href="miami-yacht-rental-prices.html">price guide</a>.</p>
""",
    gallery=["empire_hero", "aicon_table", "lchaim_aft", "anvera_skyline"],
    table=[("empire", "The 85' Empire II with a jacuzzi, for hosting"), ("aicon", "Flybridge lounge and a salon dining table"), ("azimut-lchaim", "Three decks for a larger group"), ("anvera", "Sleek open-deck Italian design"), ("isabella", "Flybridge yacht with a bow sunpad")],
    faq=[
        ("Are prices higher during Art Basel?", "No. Art Basel week uses our regular prices, from $1,000 for 4 hours with captain and crew included. New Year's Eve and New Year's Day are priced separately."),
        ("How far is the dock from the Miami Beach Convention Center?", "About 15 minutes by car. Our dock is at 668 NW N River Dr on the Miami River."),
        ("Can we host clients on board?", "Yes. The 65' Azimut L'chaim, 75' Aicon and 85' Empire II all have a flybridge with a view and a table to gather around, and the crew looks after your guests."),
        ("When should we book for Basel week?", "As early as you can. The fair draws a crowd that books boats, and the first weekend of December fills first."),
    ],
    cta=("Lock in your Basel week slot", "December 4 to 6 fills early. Call or WhatsApp and we'll hold the yacht for your date today."),
    related=[("corporate-yacht-charter-miami.html", "Corporate charters"), ("private-sunset-cruise-miami.html", "Private sunset cruise"), ("new-years-eve-yacht-miami.html", "New Year's Eve on a yacht"), ("empire.html", "85' Empire II with Jacuzzi")],
    service=("Art Basel Yacht Charter Miami", "Private yacht charters during Art Basel Miami Beach, December 2026. Licensed captain and crew included, regular prices from $1,000 for 4 hours.", "1000"),
))

# ---------------------------------------------------------------- 4. New Year's Eve
PAGES.append(dict(
    slug="new-years-eve-yacht-miami",
    lang="en",
    title="NYE Yacht Charter Miami 2026 | Private, From $8,000",
    desc="Ring in 2027 on your own private yacht in Miami. Fireworks views on Dec 31, captain and crew included. 75' Aicon $8,000, 85' Empire II $12,000.",
    h1="New Year's Eve Yacht Party in Miami",
    crumb="New Year's Eve",
    lede="Skip the ticketed party boats. Spend December 31, 2026 on a private yacht with your own group, a licensed captain and crew, and a view of Miami's public fireworks from the water, launched at midnight from Bayfront Park downtown and the Miami Beach oceanfront. The 75' Aicon is $8,000 and the 85' Empire II is $12,000, with jet skis included. Whether a charter can be on the water at midnight depends on the slot, so tell us your plan when you call.",
    facts=[("Date", "December 31, 2026"), ("New Year's prices", "$8,000 to $12,000"), ("Booking", "Call or WhatsApp, 24/7")],
    og=P["empire_hero"][0],
    wa="Hi! I'd like to book a private yacht for New Year's Eve in Miami. Group size:",
    body=f"""
<h2>Your own boat, your own countdown</h2>
<p>New Year's Eve in Miami means ticketed cruises that sell hundreds of seats and sell out early. A private charter is the opposite: one yacht, your group, your music, and a crew whose only job that night is you. The skyline, the causeway lights and the bay are the same view the big boats sell by the seat, and you get the deck to yourselves.</p>
<p>New Year's Eve and New Year's Day are priced separately from the rest of the year, because demand is the highest of the year. The 75' Aicon is $8,000 and the 85' Empire II with Jacuzzi is $12,000, with a licensed captain and crew and jet skis included. For the 50' Isabella, ask us for the New Year's rate. Every other date of the year is on the <a href="miami-yacht-rental-prices.html">regular price list</a>.</p>

<h2>Two ways to spend the night</h2>
<ul>
<li><strong>The early cruise:</strong> Board in the late afternoon, catch the last sunset of the year over the skyline, and be back at the dock in time for dinner and the city's midnight parties.</li>
<li><strong>The night cruise:</strong> A later slot so the city is lit while you are on the water. Tell us when you book and we schedule the 4 hours around the time that matters to you.</li>
</ul>
<p>Miami's public New Year's fireworks are shot from the downtown waterfront at Bayfront Park and from the Miami Beach oceanfront. If seeing them from the water matters to your plan, say so when you call and we will talk through the timing honestly before you book.</p>

<h2>How to plan it</h2>
{STEPS_EN}

<h2>Why it works</h2>
<ul>
<li><strong>Private:</strong> No shared deck, no strangers in your photos, no line to board.</li>
<li><strong>Crewed:</strong> A licensed captain and crew on every boat, so nobody in your group is the designated skipper.</li>
<li><strong>Flexible:</strong> Pick the boat, the slot and the route. Star Island, Fisher Island and the skyline are all a short cruise from the dock.</li>
<li><strong>Clear pricing:</strong> One price per yacht, with jet skis included on the 75' Aicon and the 85' Empire II.</li>
</ul>

<h2>Nights on the bay</h2>
{{GALLERY}}

<h2>Yachts for New Year's Eve</h2>
{{TABLE}}
<p>Browse the <a href="yacht.html">full 8-yacht fleet</a> or compare every rate on the <a href="miami-yacht-rental-prices.html">price guide</a>. Planning a full <a href="yacht-party-miami.html">yacht party</a>? That page covers the music, the route and the boats.</p>
""",
    gallery=["isabella_bay", "empire_salon", "aicon_table", "empire_hero"],
    table=[("isabella", "Flybridge yacht for a smaller group"), ("aicon", "Flybridge lounge and salon dining"), ("empire", "Jacuzzi on board, with a flybridge lounge and a full salon")],
    faq=[
        ("How much does a New Year's Eve yacht rental cost?", "New Year's Eve and New Year's Day are priced separately from regular dates: $8,000 for the 75' Aicon and $12,000 for the 85' Empire II, with jet skis included. Ask us for the 50' Isabella rate."),
        ("Can we see the fireworks from the boat?", "Miami's public fireworks are launched from Bayfront Park downtown and from the Miami Beach oceanfront at midnight. Whether a charter can be on the water at that time depends on the slot, so tell us your plan when you call and we will be straight with you about what is possible."),
        ("How long is a New Year's Eve charter?", "Every charter is 4 hours. You choose whether that window is the afternoon sunset run or a night cruise."),
        ("When should we book?", "Early. New Year's Eve is one of the first dates of the year to fill, and the bigger yachts go first."),
        ("Is a New Year's Eve yacht in Miami a private charter or a party boat?", "It is a private charter: one yacht, your group only, no shared deck and no ticketed party-boat seats. A licensed captain and crew are included."),
        ("Are children welcome on a New Year's Eve charter?", "Children are welcome, and children's life jackets are on board."),
        ("Is a New Year's Eve yacht party in Miami a private charter?", "Yes. The yacht is just for your group. It is not a ticketed cruise. The 75' Aicon is $8,000 and the 85' Empire II is $12,000 for 4 hours, with captain, crew and jet skis included."),
        ("Do you have a New Year's price on the 50' Isabella?", "Ask us for the New Year's rate on the Isabella. The published NYE prices are the 75' Aicon at $8,000 and the 85' Empire II at $12,000."),
    ],
    cta=("Book the yacht for December 31", "The last night of the year fills first. Call or WhatsApp and we'll hold the boat for your group today."),
    related=[("yacht-party-miami.html", "Private yacht parties"), ("private-sunset-cruise-miami.html", "Private sunset cruise"), ("art-basel-yacht-charter-miami.html", "Art Basel week"), ("miami-yacht-rental-prices.html", "Rental prices")],
    service=("New Year's Eve Yacht Party Miami", "Private New Year's Eve yacht charters in Miami with licensed captain and crew included. The 75' Aicon is $8,000 and the 85' Empire II is $12,000, jet skis included.", "8000"),
))

# ---------------------------------------------------------------- 5. Spring Break / Miami Music Week
PAGES.append(dict(
    slug="spring-break-yacht-miami",
    lang="en",
    title="Spring Break Yacht Charter Miami 2027 | From $1,000",
    desc="Your own private yacht for Miami Music Week and Ultra weekend, March 22 to 28, 2027. Captain and crew included. From $1,000 for 4 hours. Call or text.",
    h1="Spring Break Yacht Party in Miami",
    crumb="Spring Break",
    lede="March in Miami is spring break, Miami Music Week and Ultra all at once. Get your group its own yacht instead of a ticket on a party boat: captain and crew included, from $1,000 for 4 hours.",
    facts=[("Peak dates", "Miami Music Week Mar 22 to 28, 2027"), ("Starting at", "$1,000 / 4 hrs"), ("Booking", "Call or WhatsApp, 24/7")],
    og=P["isabella_bay"][0],
    wa="Hi! I'd like to book a spring break yacht party in Miami. My date and group size:",
    body=f"""
<h2>Your spring break boat, not a ticket</h2>
<p>Every March the party boats in Miami sell tickets by the hundred. A private charter is a different day: one yacht, your group, your playlist on the speakers, a swim stop at the sandbar and a licensed captain and crew who handle everything else. You split the cost of the boat across the group rather than paying per head, and nobody you did not invite is on board.</p>
<p>Same price as any other week. Every charter is 4 hours with captain and crew included, from $1,000 on the 50' Flybridge ($1,500 on the 25' Yamaha 255XD and the 50' Isabella) to $5,000 on the 85' Empire II.</p>

<h2>The March calendar</h2>
<ul>
<li><strong>Spring break:</strong> College weeks run through March, with the first half the busiest on the water.</li>
<li><strong>Miami Music Week:</strong> March 22 to 28, 2027, the week of pool parties and club nights that surrounds Ultra.</li>
<li><strong>Ultra Music Festival:</strong> March 26 to 28, 2027, at Bayfront Park on the downtown waterfront. A daytime charter before the festival gates open is the classic move.</li>
</ul>
<p>Weekend boats in March book out early. Call as soon as your dates are set.</p>

<h2>How to plan it</h2>
{STEPS_EN}

<h2>A spring break charter, hour by hour</h2>
<ul>
<li><strong>Hour 1:</strong> Board on the Miami River and cruise out past the Brickell skyline into Biscayne Bay.</li>
<li><strong>Hour 2:</strong> Star Island and Fisher Island on the way south.</li>
<li><strong>Hour 3:</strong> Anchor at Nixon's Sandbar. Swim, float, music up.</li>
<li><strong>Hour 4:</strong> The ride home with the skyline ahead, back at the dock in time for the night.</li>
</ul>

<h2>Spring break on our boats</h2>
{{GALLERY}}

<h2>Boats for a spring break group</h2>
{{TABLE}}
<p>Browse the <a href="yacht.html">full 8-yacht fleet</a>, compare every rate on the <a href="miami-yacht-rental-prices.html">price guide</a>, or see the <a href="party-boat-rental-miami.html">party boat</a> and <a href="yacht-party-miami.html">yacht party</a> pages.</p>
""",
    gallery=["isabella_bay", "lchaim_swim", "axopar_speed", "anvera_loungers"],
    table=[("isabella", "Flybridge and swim platform for the sandbar stop"), ("azimut-lchaim", "Three decks for the biggest group"), ("anvera", "Open deck built for sun and music"), ("yamaha-255xd", "Fast jet boat for a small crew")],
    faq=[
        ("How much is a spring break yacht in Miami?", "From $1,000 for 4 hours with captain and crew included, split however your group likes. The 50' Isabella is $1,500 and the 65' Azimut L'chaim is $3,000 for 4 hours."),
        ("Do you raise prices for Ultra or Music Week?", "No. Spring break, Miami Music Week and Ultra use our regular prices. New Year's Eve and New Year's Day are priced separately."),
        ("Can we bring our own music?", "Yes. Bring your playlist. Every charter is private, so the speakers are yours for the 4 hours."),
        ("Can we swim?", "Yes. Nixon's Sandbar off Key Biscayne is the swim stop on most March charters, and the captain picks the spot for the day's wind and tide."),
        ("Do we need a license?", "No. A licensed captain and crew run every charter."),
    ],
    cta=("Get your group's boat for March", "Spring break weekends go first. Call or WhatsApp and we'll hold the yacht for your date today."),
    related=[("yacht-party-miami.html", "Yacht parties"), ("party-boat-rental-miami.html", "Party boat rental"), ("sandbar-yacht-charter-miami.html", "Sandbar charter"), ("bachelor-party-yacht-miami.html", "Bachelor parties")],
    service=("Spring Break Yacht Party Miami", "Private spring break and Miami Music Week yacht charters in Miami with licensed captain and crew included. From $1,000 for 4 hours.", "1000"),
))

# ---------------------------------------------------------------- 6. Miami Grand Prix
PAGES.append(dict(
    slug="miami-grand-prix-yacht-charter",
    lang="en",
    title="Miami Grand Prix Yacht Charter | F1 Weekend from $1,000",
    desc="Private yacht charters for Formula 1 Miami Grand Prix weekend in early May. Skip the superyacht broker: your own yacht with captain and crew, at regular prices from $1,000 for 4 hours, on Biscayne Bay.",
    h1="Miami Grand Prix Yacht Charter",
    crumb="Miami Grand Prix",
    lede="F1 weekend brings the world to Miami. Before or after the race, give your group the water: a private yacht with captain and crew, regular prices, from $1,000 for 4 hours.",
    facts=[("Race weekend", "Early May 2027"), ("Starting at", "$1,000 / 4 hrs"), ("Booking", "Call or WhatsApp, 24/7")],
    og=P["anvera_skyline"][0],
    wa="Hi! I'd like to book a yacht for Miami Grand Prix weekend. My date:",
    body=f"""
<h2>Race weekend, off the track</h2>
<p>The Miami Grand Prix runs at the Miami International Autodrome in Miami Gardens, and the city around it turns into a week of parties, brand events and visitors who have come a long way. Search for a yacht that week and you will find brokers offering superyachts by the week at six figures. We do the day version: a private yacht for 4 hours with a licensed captain and crew, at the same prices as any other weekend.</p>
<p>Our dock is on the Miami River in the middle of the city, 10 minutes from Brickell and 15 from Miami Beach, so a charter fits between the practice sessions, the race and the evening events.</p>

<h2>The race weekend plan</h2>
<ul>
<li><strong>Friday or Saturday afternoon:</strong> A skyline cruise, a loop past Star Island and Fisher Island, and a swim at Nixon's Sandbar before the evening parties.</li>
<li><strong>Sunday morning:</strong> The quiet option before the race. Board early, cruise the bay while the city sleeps in, and be back with time to get to Miami Gardens.</li>
<li><strong>Monday:</strong> The day most visitors have free and nobody plans. Book it before you arrive.</li>
</ul>
<p>The 2027 race is scheduled for early May. Check the official Formula 1 calendar for the exact dates, then call us for the boat.</p>

<h2>How to plan it</h2>
{STEPS_EN}

<h2>For clients and teams</h2>
<p>Hosting during Grand Prix week? The 65' Azimut L'chaim, 75' Aicon and 85' Empire II all have a dining table, a flybridge with the view and a crew to look after your guests. See the <a href="corporate-yacht-charter-miami.html">corporate charter page</a> for how we run client days.</p>

<h2>Fast boats, big boats</h2>
{{GALLERY}}

<h2>Yachts for Grand Prix weekend</h2>
{{TABLE}}
<p>Browse the <a href="yacht.html">full 8-yacht fleet</a> or compare every rate on the <a href="miami-yacht-rental-prices.html">price guide</a>.</p>
""",
    gallery=["anvera_skyline", "axopar_speed", "empire_deck", "aicon_bay"],
    table=[("empire", "The 85' Empire II with a jacuzzi, for hosting"), ("anvera", "The fastest-looking yacht in the fleet"), ("axopar-brabus", "Brabus-edition sport boat, twin outboards"), ("aicon", "Flybridge lounge and salon dining"), ("azimut-lchaim", "Three decks for a bigger group")],
    faq=[
        ("Do prices go up for Grand Prix weekend?", "No. Grand Prix weekend uses our regular prices, from $1,000 for 4 hours with captain and crew included. New Year's Eve and New Year's Day are priced separately."),
        ("Can we charter by the hour or for a full day?", "Every charter is 4 hours. Book two slots on different days if you want the water twice over the weekend."),
        ("How far is the dock from the circuit?", "The Autodrome is in Miami Gardens, north of the city. Our dock is on the Miami River downtown, so plan a charter for a different part of the day than the race sessions."),
        ("Can we host clients on board?", "Yes. The larger yachts have an aft deck table, a salon and a flybridge, and the crew takes care of your guests."),
    ],
    cta=("Book the boat for race weekend", "F1 week fills early across the city. Call or WhatsApp and we'll hold the yacht for your date today."),
    related=[("corporate-yacht-charter-miami.html", "Corporate charters"), ("star-island-boat-tour-miami.html", "Star Island boat tour"), ("art-basel-yacht-charter-miami.html", "Art Basel week"), ("anvera.html", "62' Anvera")],
    service=("Miami Grand Prix Yacht Charter", "Private yacht charters for Formula 1 Miami Grand Prix weekend with licensed captain and crew included. Regular prices from $1,000 for 4 hours.", "1000"),
))

# ---------------------------------------------------------------- 7. Before or after your cruise
PAGES.append(dict(
    slug="yacht-charter-before-cruise-miami",
    lang="en",
    title="Yacht Charter Before or After Your Cruise | PortMiami",
    desc="Sailing from PortMiami? Spend the day before or after your cruise on a private yacht. Board minutes from downtown, cruise Star Island and the skyline with captain and crew, from $1,000 for 4 hours.",
    h1="A Private Yacht Day Before or After Your Cruise",
    crumb="Before Your Cruise",
    lede="Flying in a day early or staying a day after your cruise? Four hours on a private yacht turns the layover into the best part of the trip. Captain and crew included, from $1,000.",
    facts=[("Starting at", "$1,000 / 4 hrs"), ("Dock", "Miami River, minutes from downtown"), ("Booking", "Call or WhatsApp, 24/7")],
    og=P["anvera_brickell"][0],
    wa="Hi! I'm in Miami before/after a cruise and I'd like to book a yacht. My date:",
    body=f"""
<h2>The day the cruise itinerary leaves empty</h2>
<p>Most cruise lines tell you to arrive in Miami the day before you sail, and plenty of ships dock back early on the last morning. That leaves a day in Miami that most people spend in a hotel lobby. A private charter is the better answer: board a yacht a short ride from PortMiami, cruise the skyline and the celebrity islands, swim at the sandbar and be back on land with the whole evening ahead of you.</p>
<p>Every charter is 4 hours with a licensed captain and crew included, from $1,000. You bring the group; we bring the boat and the bay.</p>

<h2>Where the yacht day fits</h2>
<ul>
<li><strong>The day before you sail:</strong> Land in the morning, drop the bags at the hotel, and spend the afternoon on the water. A sunset slot ends the day on the skyline.</li>
<li><strong>Debarkation day:</strong> Ships typically clear passengers in the morning. A late-morning or midday charter uses the hours before an evening flight.</li>
<li><strong>Cruise ship in the photos:</strong> PortMiami sits at the mouth of the Miami River on Government Cut, so the route out of the river passes the port and the ships docked there.</li>
</ul>
<p>Luggage: our dock is a working marina, not a storage facility, so plan to leave bags at your hotel or with the cruise line before you come to the boat.</p>

<h2>How to plan it</h2>
{STEPS_EN}

<h2>Four hours, hour by hour</h2>
<ul>
<li><strong>Hour 1:</strong> Board on the Miami River and cruise downriver past the Brickell skyline toward the port and Biscayne Bay.</li>
<li><strong>Hour 2:</strong> Star Island, Palm Island and Hibiscus Island, then Fisher Island at the mouth of Government Cut.</li>
<li><strong>Hour 3:</strong> Anchor at Nixon's Sandbar for a swim, or keep cruising if the group would rather stay dry.</li>
<li><strong>Hour 4:</strong> Back along the skyline to the dock.</li>
</ul>

<h2>The Miami you see from the water</h2>
{{GALLERY}}

<h2>Boats for a cruise-day charter</h2>
{{TABLE}}
<p>Browse the <a href="yacht.html">full 8-yacht fleet</a>, compare every rate on the <a href="miami-yacht-rental-prices.html">price guide</a>, or read <a href="what-to-bring-yacht-charter-miami.html">what to bring on a charter</a>.</p>
""",
    gallery=["anvera_brickell", "lchaim_fisher", "isabella_bay", "yamaha_helm"],
    table=[("isabella", "Flybridge yacht with a swim platform for the swim stop"), ("axopar-brabus", "Fast sport boat for a couple"), ("anvera", "Open-deck Italian yacht with loungers"), ("azimut-lchaim", "Three decks for a bigger group")],
    faq=[
        ("How far is your dock from PortMiami?", "Our dock is at 668 NW N River Dr on the Miami River, in the middle of the city and a short ride from the port and the downtown hotels. We confirm the meeting point when you book."),
        ("Can we fit a charter in before boarding the ship?", "Every charter is 4 hours. Tell us your ship's boarding window when you call and we will tell you honestly whether a morning slot works for your date."),
        ("Can you store our luggage?", "No. Leave bags with your hotel or the cruise line before coming to the dock."),
        ("Do we need any boating experience?", "No. A licensed captain and crew are included on every charter."),
    ],
    cta=("Book the day around your cruise", "Pre-cruise afternoons book up with the ship schedules. Call or WhatsApp and we'll hold the boat for your date today."),
    related=[("star-island-boat-tour-miami.html", "Star Island boat tour"), ("yacht-rental-brickell.html", "Brickell and Downtown"), ("family-yacht-charter-miami.html", "Family charters"), ("sandbar-yacht-charter-miami.html", "Sandbar charter")],
    service=("Pre-Cruise and Post-Cruise Yacht Charter Miami", "Private 4-hour yacht charters for cruise passengers with a day in Miami before or after sailing from PortMiami. Licensed captain and crew included. From $1,000.", "1000"),
))

# ---------------------------------------------------------------- 8. Photoshoot
PAGES.append(dict(
    slug="yacht-photoshoot-miami",
    lang="en",
    title="Yacht Photoshoot Miami | Rent a Yacht for Photo &amp; Video",
    desc="Rent a private yacht in Miami for a photoshoot, video shoot or content day. Commercial shoots welcome. Skyline, Star Island and open-water backdrops, captain and crew included, from $1,000 for 4 hours.",
    h1="Yacht Photoshoot &amp; Video Shoot Rental in Miami",
    crumb="Photoshoots",
    lede="Book a private yacht as your set. Brand shoots, music videos, content days and personal sessions are all welcome, with a captain who positions the boat for the shot. From $1,000 for 4 hours.",
    facts=[("Starting at", "$1,000 / 4 hrs"), ("Shoots", "Commercial photo &amp; video welcome"), ("Booking", "Call or WhatsApp, 24/7")],
    og=P["lchaim_sunpad"][0],
    wa="Hi! I'd like to rent a yacht for a photo/video shoot in Miami. My date:",
    body=f"""
<h2>A set that moves</h2>
<p>Miami's best backdrops are on the water: the Brickell skyline at golden hour, the mansions of Star Island, the open bay with nothing behind the subject but blue. A private yacht puts all of them in one 4-hour session, with a licensed captain who holds the boat where the light is and a crew who stays out of frame.</p>
<p>Commercial shoots are welcome. We host brand campaigns, music videos, fashion lookbooks, creator content days, engagement and family sessions, and everything in between. Tell us the shot list when you book and we will recommend the boat that fits it. Wedding portraits use the same captain and the same light. A ceremony on board is covered under <a href="wedding-yacht-charter-miami.html">wedding yacht rentals in Miami</a>, and the cruise after vows on land is the <a href="wedding-reception-yacht-miami.html">wedding reception on a yacht</a>.</p>

<h2>Boats as sets</h2>
<ul>
<li><strong>85' Empire II:</strong> A jacuzzi on board, a cream-and-wood salon, an aft dining table and a master cabin below. Flagship presence.</li>
<li><strong>65' Azimut L'chaim:</strong> Three levels to shoot on: a flybridge with a sunpad, a teak aft deck with a dining table and a wide bow sunpad facing downtown.</li>
<li><strong>62' Anvera:</strong> One long open deck with fold-down terraces at the stern and sun loungers. Clean modern lines for product and fashion.</li>
<li><strong>50' Isabella:</strong> A flybridge lounge with blue and white seating and a bow sunpad with the skyline behind it.</li>
<li><strong>28' Axopar Brabus:</strong> A navy diamond-stitched sport boat that photographs fast even standing still.</li>
</ul>

<h2>How to plan it</h2>
{STEPS_EN}

<h2>Light and locations</h2>
<ul>
<li><strong>Golden hour:</strong> Book the late slot so the last hour is the skyline at sunset. See the <a href="best-time-yacht-charter-miami.html">best time guide</a> for how the light runs through the year.</li>
<li><strong>Star Island and Fisher Island:</strong> Mansions and palms in the background, a short cruise from the dock.</li>
<li><strong>Open bay and sandbar:</strong> Turquoise water at Nixon's Sandbar for swimwear and in-water shots.</li>
<li><strong>Brickell from the river:</strong> The first minutes out of the dock run straight past the towers.</li>
</ul>

<h2>Frames from our decks</h2>
{{GALLERY}}

<h2>Yachts for a shoot</h2>
{{TABLE}}
<p>Browse the <a href="yacht.html">full 8-yacht fleet</a> or compare every rate on the <a href="miami-yacht-rental-prices.html">price guide</a>.</p>
""",
    gallery=["lchaim_sunpad", "isabella_bow", "anvera_loungers", "empire_salon"],
    table=[("empire", "Jacuzzi, salon and master cabin on the 85' Empire II"), ("azimut-lchaim", "Three decks, bow sunpad facing downtown"), ("anvera", "Modern open deck and fold-down terraces"), ("isabella", "Flybridge and bow sunpad with the skyline behind"), ("axopar-brabus", "Brabus sport boat for action shots")],
    faq=[
        ("Can we do a commercial photo or video shoot on board?", "Yes. Commercial photo and video shoots are welcome, including brand campaigns, music videos and creator content. Tell us the plan when you book."),
        ("How much does a yacht rental for a photoshoot cost?", "The same as any charter: from $1,000 for 4 hours with captain and crew included, up to $5,000 for the 85' Empire II."),
        ("Can the captain position the boat for specific shots?", "Yes. Share the shot list and the captain will hold the boat for the skyline, the islands or open water as the light allows."),
        ("Is 4 hours enough for a shoot?", "Every charter is 4 hours, which covers two or three locations and a golden-hour finish. Book two charters on separate days for a bigger production."),
    ],
    cta=("Book your yacht as a set", "Golden-hour slots go first. Call or WhatsApp with your shoot date and we'll hold the boat today."),
    related=[("private-sunset-cruise-miami.html", "Private sunset cruise"), ("proposal-yacht-charter-miami.html", "Proposals and anniversaries"), ("empire.html", "85' Empire II with Jacuzzi"), ("azimut-lchaim.html", "65' Azimut L'chaim")],
    service=("Yacht Photoshoot and Video Shoot Rental Miami", "Private yacht rental in Miami for commercial and personal photo and video shoots. Licensed captain and crew included. From $1,000 for 4 hours.", "1000"),
))

# ---------------------------------------------------------------- 9. Family
PAGES.append(dict(
    slug="family-yacht-charter-miami",
    lang="en",
    title="Family Yacht Charter Miami | Kids Welcome, from $1,000",
    desc="Private family yacht charters in Miami with children welcome and children's life jackets on board. Captain and crew included, calm Biscayne Bay routes, a sandbar swim stop, from $1,000 for 4 hours.",
    h1="Family Yacht Charter in Miami",
    crumb="Family Charters",
    lede="A private boat day the whole family can do: children welcome, children's life jackets on board, a licensed captain and crew, and calm bay water with a swim stop. From $1,000 for 4 hours.",
    facts=[("Starting at", "$1,000 / 4 hrs"), ("Kids", "Welcome, life jackets on board"), ("Booking", "Call or WhatsApp, 24/7")],
    og=P["isabella_bay"][0],
    wa="Hi! I'd like to book a family yacht charter in Miami. Our date and ages of the kids:",
    body=f"""
<h2>The Miami day for the whole family</h2>
<p>A private charter is the family-friendly way to see Miami from the water. There are no crowds and no shared deck, the route stays on the sheltered water of Biscayne Bay, and the day runs at the pace of the youngest person on board. Children are welcome on every boat and we carry children's life jackets, so you do not need to bring your own.</p>
<p>A licensed captain and crew run every charter, which means the adults are guests too. The captain handles the boat and the stops; you handle the sunscreen.</p>

<h2>What a family charter looks like</h2>
<ul>
<li><strong>Calm water:</strong> Biscayne Bay is protected from the open Atlantic by Miami Beach and Key Biscayne, so the ride is smooth.</li>
<li><strong>A swim stop:</strong> Nixon's Sandbar is shallow and clear, the kind of water kids can stand in beside the boat.</li>
<li><strong>Things to see:</strong> The skyline, the mansions of Star Island, the cruise ships at PortMiami and the houses on stilts at Stiltsville on a longer route.</li>
<li><strong>Shade and a place to rest:</strong> The flybridge yachts have shaded seating, and the 50' Isabella, 65' Azimut L'chaim and 85' Empire II have a cabin and bathroom below deck.</li>
</ul>

<h2>How to plan it</h2>
{STEPS_EN}

<h2>Timing the day</h2>
<ul>
<li><strong>Morning slots</strong> are calmest on the water and best for younger children.</li>
<li><strong>Afternoon slots</strong> suit teenagers who want the sandbar stop. Jet skis are $150 extra.</li>
<li><strong>Late slots</strong> end with the skyline at sunset.</li>
</ul>
<p>Not sure what to pack? The <a href="what-to-bring-yacht-charter-miami.html">what to bring guide</a> covers sunscreen, shoes and the rest.</p>

<h2>Families on our boats</h2>
{{GALLERY}}

<h2>Boats for a family day</h2>
{{TABLE}}
<p>Browse the <a href="yacht.html">full 8-yacht fleet</a> or compare every rate on the <a href="miami-yacht-rental-prices.html">price guide</a>.</p>
""",
    gallery=["isabella_bay", "isabella_fly", "lchaim_swim", "yamaha_4"],
    table=[("isabella", "Shaded flybridge, a cabin and a bathroom"), ("azimut-lchaim", "Three decks, cabins and bathrooms for a big family"), ("yamaha-255xd", "Jet boat for a small family that wants speed"), ("empire", "Salon, cabins and a jacuzzi on board")],
    faq=[
        ("Are children allowed on the charter?", "Yes. Children are welcome on every boat in the fleet."),
        ("Do you have life jackets for kids?", "Yes. Children's life jackets are on board. Tell us the ages of the children when you book so the crew has the right ones ready."),
        ("Is the water rough?", "Charters run on Biscayne Bay, which is sheltered from the open ocean by Miami Beach and Key Biscayne. The captain picks the route for the day's conditions."),
        ("Is there a bathroom on board?", "The 50' Isabella, 65' Azimut L'chaim and 85' Empire II have a bathroom below deck. Ask when you book and we will match the boat to your group."),
        ("How much does a family charter cost?", "From $1,000 for 4 hours with captain and crew included, for the whole boat rather than per person."),
    ],
    cta=("Plan the family's boat day", "Tell us the date and the ages of the kids. Call or WhatsApp and we'll match the boat and hold it today."),
    related=[("sandbar-yacht-charter-miami.html", "Sandbar charter"), ("yacht-charter-before-cruise-miami.html", "Before or after your cruise"), ("birthday-yacht-party-miami.html", "Birthday parties"), ("what-to-bring-yacht-charter-miami.html", "What to bring")],
    service=("Family Yacht Charter Miami", "Private family yacht charters in Miami with children welcome and children's life jackets on board. Licensed captain and crew included. From $1,000 for 4 hours.", "1000"),
))

# ---------------------------------------------------------------- 10. Wedding
PAGES.append(dict(
    slug="wedding-yacht-charter-miami",
    lang="en",
    title="Wedding Yacht Rental Miami | Private Charter From $1,000",
    desc="Private wedding yacht charters in Miami with captain and crew included. 50' Flybridge $1,000, 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000 for 4 hours.",
    h1="Wedding Yacht Rentals in Miami",
    crumb="Weddings",
    lede="Wedding yacht rentals in Miami can hold the ceremony, the cruise, or both. Ceremonies on board are welcome. You bring the officiant. The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500 and the 85' Empire II is $5,000 for 4 hours, with captain and crew included. The charter leaves from the Miami River dock.",
    facts=[("50' Isabella", "$1,500"), ("75' Aicon", "$3,500"), ("85' Empire II", "$5,000")],
    og=P["aicon_table"][0],
    wa="Hi! I'd like to plan a wedding ceremony on a yacht in Miami. Our date:",
    body=f"""
<h2>What fits in the hours</h2>
<p>A 4 hour charter covers boarding, a short ceremony, and a cruise past the skyline and the islands. Vows in front of an officiant you hire are welcome on board. We do not supply the officiant, the license, or a planner. Tell us the order of the day when you book so the captain holds the boat steady for the part that needs it.</p>
<p>The 50' Isabella is the smaller boat: flybridge, bow, and a salon, which suits an elopement or a handful of witnesses. The 75' Aicon has a teak salon with a dining table. The 85' Empire II has a salon, an aft dining deck, bow sunpads and a jacuzzi on board. Commercial photo and video are allowed, so a photographer you hire can work the whole charter.</p>

<h2>The order of a wedding charter</h2>
<ul>
<li><strong>Board:</strong> 668 NW North River Dr, Miami, FL 33136. Share that address with guests. We do not pick up at a second marina.</li>
<li><strong>Ceremony:</strong> On board, once you are off the river. The captain picks a stretch of water that holds still. You run the ceremony. We run the boat.</li>
<li><strong>Cruise:</strong> Skyline, islands, or a sunset. Pair it with a <a href="private-sunset-cruise-miami.html">sunset cruise</a> if the light is the point.</li>
<li><strong>Back:</strong> The charter ends where it started. Children are welcome and children's life jackets are on board if the wedding party includes them.</li>
</ul>

<h2>Ceremony on the water</h2>
<p>The vows happen on the yacht once you are off the Miami River. You bring the officiant. We do not supply the officiant, the marriage license, or a planner. When you <a href="booking.html">book the charter</a>, tell us the order of the day so the captain holds the boat steady for the part that needs it. The captain picks a stretch of water that holds still. You run the ceremony. We run the boat.</p>
<p>The deck you use is the one on the yacht you choose. The <a href="isabella.html">50' Isabella</a> has a flybridge, a bow, and a salon. The <a href="aicon.html">75' Aicon</a> has a teak salon with a dining table. The <a href="empire.html">85' Empire II</a> has a salon, an aft dining deck, bow sunpads, and a jacuzzi on board. Commercial photo and video are allowed, so a photographer you hire can work the whole charter. See the <a href="yacht-photoshoot-miami.html">yacht photoshoot rental</a> if the portraits are a big part of the plan, and a <a href="private-sunset-cruise-miami.html">private sunset cruise</a> if you want the last hour in that light.</p>

<h2>Elopements and vow renewals</h2>
<p>Elopements and vow renewals are welcome on board, the same as any other ceremony. The rate does not change because the day is a wedding. The 50' Isabella is the flybridge yacht with a bow and a salon. The 75' Aicon and the 85' Empire II are the other two, at the 4 hour prices on the <a href="miami-yacht-rental-prices.html">prices page</a>. You still bring the officiant if you want one present.</p>
<p>If you are still planning the question, start with a <a href="proposal-yacht-charter-miami.html">proposal yacht charter</a>. When the celebration is a cruise after vows said on land, that plan is the <a href="wedding-reception-yacht-miami.html">wedding reception on a yacht</a>.</p>

<h2>Wedding cruise after a ceremony on land</h2>
<p>You can hold the ceremony on board, use the charter for the cruise after, or both. Couples who say the vows at a venue on land often use these hours for the ride: board at the river dock, cruise the skyline and the islands, and come back to the same dock. That day is written up on its own page, the <a href="wedding-reception-yacht-miami.html">yacht wedding reception in Miami</a>, so the ceremony and the celebration stay easy to tell apart.</p>
<p>There is no wedding package on top of the boat price. You charter the whole yacht with captain and crew at the flat 4 hour rate. The <a href="add-ons.html">add-ons page</a> is where included items are listed, and where you ask about anything else. Jet skis are $150 extra on regular dates. Ice, towels, floaties and a Bluetooth sound system are included on all three yachts. Guests may bring alcohol on the 50' Isabella. For the 75' Aicon and the 85' Empire II, ask about bringing drinks when you book.</p>

<h2>Decks for a ceremony</h2>
{{GALLERY}}

<h2>Yachts for a wedding</h2>
{{TABLE}}
<p>Browse the <a href="yacht.html">full 8-yacht fleet</a> or compare every rate on the <a href="miami-yacht-rental-prices.html">price guide</a>.</p>
""",
    gallery=["aicon_table", "empire_salon", "isabella_bow", "empire_deck"],
    table=[("isabella", "Flybridge, bow, and a salon"), ("aicon", "Teak salon with a dining table"), ("empire", "Salon, aft dining deck, bow sunpads, and a jacuzzi")],
    faq=[
        ("How much is a wedding yacht in Miami?", "The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. The 50' Flybridge includes a licensed captain and mate, fuel, ice and water. The Isabella, Aicon and Empire II rates include the captain, crew, fuel, taxes and fees."),
        ("What is included in the price?", "The captain, the crew, fuel, taxes and fees, ice, towels, floaties and a Bluetooth sound system. The published rate is for 4 hours. Jet skis are $150 extra on regular dates."),
        ("Can we bring drinks, and is there ice?", "Ice, towels, floaties and a Bluetooth sound system are included on the 50' Isabella, the 75' Aicon and the 85' Empire II. Guests may bring alcohol on the 50' Isabella. For the 75' Aicon and the 85' Empire II, ask about bringing drinks when you book. We will only tell you what is actually on that yacht."),
        ("Where do we leave from?", "From 668 NW North River Dr, Miami, FL 33136, for the 50' Isabella, the 75' Aicon and the 85' Empire II. That is the Miami River dock, about 10 minutes from Brickell and about 15 minutes from Miami Beach. We do not pick up at another marina."),
        ("Can we hold the ceremony on the yacht?", "Yes. Wedding ceremonies on board are welcome. You bring the officiant. Tell us the plan when you book so the captain can hold the boat for it."),
        ("Do you offer wedding yacht rentals for a ceremony and a cruise?", "Yes. You can hold the ceremony on board, use the charter for the cruise after, or both. You bring the officiant. The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500 and the 85' Empire II is $5,000 for 4 hours, with captain and crew included."),
        ("Do you offer wedding packages?", "No. We charter the whole yacht with captain and crew at the flat boat price for 4 hours. The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. The 50' Flybridge includes a licensed captain and mate, fuel, ice and water. The Isabella, Aicon and Empire II include fuel, taxes and fees. We do not bundle catering, an officiant, or a planner. See the add-ons page for what is included and how to ask about anything else."),
        ("Can we have our wedding reception on a yacht in Miami?", "Yes. Use the charter for the cruise after a ceremony on land, or for the reception hours themselves. It is the same private charter and the same 4 hour price. The plan for that cruise is on the wedding reception page."),
        ("Is a yacht wedding cruise different from a regular charter?", "The boat, the dock, the captain and crew, and the price are the same as any other charter on these three yachts. What changes is the plan you tell us when you book: where the ceremony sits in the hours, whether a photographer is coming, and whether you want the last hour in sunset light. It is still one private charter."),
        ("How far ahead should we book a wedding charter?", "Call or WhatsApp as soon as you have a date. We check live availability while you're on the line and can hold the yacht the same day. Weekends, sunset slots and event weeks fill first."),
    ],
    cta=("Check a date", "Call or WhatsApp (787) 664-5040. We answer 24 hours a day, in English and Spanish."),
    related=[("wedding-reception-yacht-miami.html", "Wedding receptions"), ("proposal-yacht-charter-miami.html", "Proposals and anniversaries"), ("yacht-photoshoot-miami.html", "Photoshoots on board"), ("private-sunset-cruise-miami.html", "Private sunset cruise")],
    service=("Wedding Yacht Rentals Miami", "Wedding yacht rentals in Miami, private charter. Ceremonies on board welcome. 50' Flybridge $1,000, 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000 for 4 hours.", "1000"),
))


# ---------------------------------------------------------------- 10b. Wedding reception
# Rendered by seo-tools/occasions.py (generate_pages.py skips OCCASION_SLUGS).
PAGES.append(dict(
    slug="wedding-reception-yacht-miami",
    lang="en",
    title="Wedding Reception on a Yacht Miami | From $1,000",
    desc="Wedding reception on a yacht in Miami after a ceremony on land. 50' Flybridge $1,000, 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000 for 4 hours.",
    h1="Wedding Reception on a Yacht in Miami",
    crumb="Wedding Receptions",
    lede="This page is the celebration, not the vows. A wedding reception on a yacht in Miami is a private charter after a ceremony on land, or a rehearsal dinner, a bridal outing, or a farewell cruise. The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000 for 4 hours, with captain and crew included.",
    facts=[("50' Isabella", "$1,500"), ("75' Aicon", "$3,500"), ("85' Empire II", "$5,000")],
    og=P["empire_deck"][0],
    wa="Hi! I'd like to plan a wedding reception on a yacht in Miami. Our date:",
    body="""<h2>The celebration, not the vows</h2>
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

<h2>What you are looking at</h2>
{GALLERY}
""",
    gallery=["empire_deck", "aicon_table", "isabella_fly", "isabella_bow"],
    table=[("isabella", "Flybridge, bow, and a salon. Guests may bring alcohol."), ("aicon", "Teak salon with a dining table beside the helm seats."), ("empire", "Salon, aft dining deck, bow sunpads, and a jacuzzi on board.")],
    faq=[
        ("How much is a wedding reception on a yacht in Miami?", "The 50' Flybridge is $1,000, the 50' Isabella is $1,500, the 75' Aicon is $3,500, and the 85' Empire II is $5,000. The 50' Flybridge includes a licensed captain and mate, fuel, ice and water. The Isabella, Aicon and Empire II rates include the captain, crew, fuel, taxes and fees. The price does not change because the day is a wedding."),
        ("Can we have our wedding reception on a yacht in Miami?", "Yes. Book the yacht for the cruise after a ceremony on land, or for the reception hours themselves. It is a private charter with captain and crew, boarding at 668 NW North River Dr on the Miami River. We do not pick up at the venue."),
        ("Is a reception cruise different from a ceremony on board?", "The yacht, the dock, the captain and crew, and the price are the same. The ceremony page, wedding yacht rentals in Miami, is for vows on the boat with an officiant you bring. This page is for the celebration when the vows are on land, or for a rehearsal dinner cruise, a bridal outing, or a farewell cruise."),
        ("Can the charter be a rehearsal dinner or a farewell cruise?", "Yes. It is the same private charter, not a separate package. We do not set out a catering package. Tell us what you want to bring when you book and we will say what fits on the yacht you choose. You still board at 668 NW North River Dr."),
        ("How far ahead should we book a reception cruise?", "Call or WhatsApp as soon as you have a date. We check live availability while you're on the line and can hold the yacht the same day. Weekends, sunset slots and event weeks fill first."),
    ],
    cta=("Check a date", "Call or WhatsApp (787) 664-5040. We answer 24 hours a day, in English and Spanish."),
    related=[("wedding-yacht-charter-miami.html", "Wedding ceremonies"), ("miami-yacht-rental-prices.html", "Prices"), ("private-sunset-cruise-miami.html", "Sunset cruises"), ("isabella.html", "50' Isabella")],
    service=("Wedding reception on a yacht in Miami", "Wedding reception on a yacht in Miami after a ceremony on land. 50' Flybridge $1,000, 50' Isabella $1,500, 75' Aicon $3,500, 85' Empire II $5,000 for 4 hours.", "1000"),
))

# ---------------------------------------------------------------- 11. Quinceañera
PAGES.append(dict(
    slug="quinceanera-yacht-party-miami",
    lang="en",
    title="Quinceañera Yacht Party Miami | Private From $1,000",
    desc="Celebrate a quinceañera on a private yacht in Miami. The whole boat is yours, captain and crew included. From $1,000 for 4 hours. Call or WhatsApp.",
    h1="Quinceañera Yacht Party in Miami",
    crumb="Quinceañera",
    lede="A quince on the water: the whole yacht for the family, the skyline and the bay for the photos, and a captain and crew who handle the boat. We speak Spanish and English. From $1,000 for 4 hours.",
    facts=[("Starting at", "$1,000 / 4 hrs"), ("Team", "Spanish &amp; English"), ("Booking", "Call or WhatsApp, 24/7")],
    og=P["lchaim_bow"][0],
    wa="Hi! I'd like to plan a quinceañera yacht party in Miami. Our date:",
    body=f"""
<h2>La fiesta de quince, en yate</h2>
<p>Miami families have been celebrating quinceañeras on the water for years, and it is easy to see why: the dress on the bow, the skyline behind the photos, the whole family on one deck and nobody else on board. A private charter gives you the boat for 4 hours with a licensed captain and crew, and a team that plans it with you in Spanish or English.</p>
<p>The same goes for a sweet sixteen or any milestone birthday. From $1,000 for the whole boat, up to the 85' Empire II with its jacuzzi at $5,000.</p>

<h2>How the day runs</h2>
<ul>
<li><strong>Boarding and photos:</strong> Family meets at our Miami River dock. The first minutes out run past the Brickell towers, the first photo stop.</li>
<li><strong>The cruise:</strong> Star Island and Fisher Island, then open Biscayne Bay with the skyline across the water.</li>
<li><strong>The party:</strong> Your music on the speakers, cake on the aft deck table and a swim stop at the sandbar if the group wants one.</li>
<li><strong>The sunset:</strong> Book the late slot and the last hour is golden light on the skyline for the final photos.</li>
</ul>
<p>Bringing a photographer or videographer? Photo and video on board are welcome. See the <a href="yacht-photoshoot-miami.html">photoshoot page</a> for the best light.</p>

<h2>How to plan it</h2>
{STEPS_EN}

<h2>Picking the yacht for a quince</h2>
<ul>
<li><strong>65' Azimut L'chaim:</strong> Three decks, an aft deck dining table in the shade and a wide bow sunpad for the dress photos.</li>
<li><strong>75' Aicon:</strong> A flybridge lounge with orange cushions, a teak salon and cabins below deck for the family.</li>
<li><strong>85' Empire II:</strong> The flagship yacht: a jacuzzi on board, an aft dining table and a salon for the toast.</li>
<li><strong>50' Isabella:</strong> A flybridge lounge with wraparound seating and a bow sunpad for photos.</li>
</ul>

<h2>Celebrations on deck</h2>
{{GALLERY}}

<h2>Yachts for a quinceañera</h2>
{{TABLE}}
<p>Browse the <a href="yacht.html">full 8-yacht fleet</a>, compare every rate on the <a href="miami-yacht-rental-prices.html">price guide</a>, or read the <a href="birthday-yacht-party-miami.html">birthday yacht party page</a>. Prefiere español? Vea <a href="fiesta-en-yate-miami.html">fiestas en yate en Miami</a>.</p>
""",
    gallery=["lchaim_bow", "aicon_fly", "lchaim_dining", "empire_deck"],
    table=[("azimut-lchaim", "Three decks and a bow for the photos"), ("aicon", "Flybridge lounge and teak salon"), ("empire", "Jacuzzi, salon and dining table"), ("isabella", "Flybridge yacht with a bow sunpad")],
    faq=[
        ("How much does a quinceañera yacht party cost in Miami?", "From $1,000 for 4 hours for the whole boat with captain and crew included. The 65' Azimut L'chaim is $3,000, the 75' Aicon is $3,500 and the 85' Empire II is $5,000 for 4 hours."),
        ("Do you speak Spanish?", "Yes. Our team books and runs charters in Spanish and English. Call or WhatsApp in either language."),
        ("Can we bring a photographer and decorations for the photos?", "Photo and video on board are welcome and the captain positions the boat for the shots. Tell us what you plan to bring when you book and we will confirm what works on the boat you choose."),
        ("Can we play our own music?", "Yes. The charter is private, so the speakers are yours for the 4 hours."),
        ("Are younger cousins and children welcome?", "Yes. Children are welcome and children's life jackets are on board."),
    ],
    cta=("Plan the quince on the water", "Saturday sunset slots go first. Call or WhatsApp, in Spanish or English, and we'll hold the yacht for your date today."),
    related=[("fiesta-en-yate-miami.html", "Fiestas en yate (español)"), ("birthday-yacht-party-miami.html", "Birthday parties"), ("family-yacht-charter-miami.html", "Family charters"), ("yacht-photoshoot-miami.html", "Photoshoots on board")],
    service=("Quinceañera Yacht Party Miami", "Private quinceañera and sweet sixteen yacht parties in Miami with licensed captain and crew included. Spanish-speaking team. From $1,000 for 4 hours.", "1000"),
))

# ---------------------------------------------------------------- 12. Fiesta en yate (ES)
PAGES.append(dict(
    slug="fiesta-en-yate-miami",
    lang="es",
    title="Fiesta en Yate en Miami | Desde $1,000 con Capitán",
    desc="Fiesta en yate privado en Miami: cumpleaños, despedidas de soltera y soltero, quinceañeras y celebraciones. El yate completo para su grupo, capitán y tripulación incluidos, atención en español, desde $1,000 por 4 horas.",
    h1="Fiesta en Yate en Miami",
    crumb="Fiesta en yate",
    lede="El yate completo para su grupo: cumpleaños, despedidas de soltera y soltero, quinceañeras o cualquier celebración. Capitán y tripulación incluidos, atención en español, desde $1,000 por 4 horas.",
    facts=[("Desde", "$1,000 / 4 horas"), ("Equipo", "Atención en español"), ("Reservas", "Llamada o WhatsApp, 24/7")],
    og=P["lchaim_crew"][0],
    wa="¡Hola! Quiero organizar una fiesta en yate en Miami. Mi fecha:",
    body=f"""
<h2>Su fiesta, su yate, su gente</h2>
<p>Una fiesta en yate en Miami no tiene que ser un barco con boletos y cien desconocidos. Con nosotros el yate es suyo: su grupo, su música en los altavoces, su ruta por la bahía de Biscayne y un capitán y tripulación con licencia que se ocupan del barco. Usted celebra; nosotros navegamos.</p>
<p>Reservamos y atendemos en español. Todos los paseos son de 4 horas con capitán y tripulación incluidos, desde $1,000 en el 50' Flybridge ($1,500 en el Yamaha 255XD de 25' y el Isabella de 50') hasta $5,000 en el Empire II de 85' con jacuzzi.</p>

<h2>Celebraciones que organizamos</h2>
<ul>
<li><strong>Cumpleaños:</strong> Pastel en la mesa de popa, el skyline de fondo y una parada para nadar en el sandbar.</li>
<li><strong>Despedidas de soltera y de soltero:</strong> El Isabella de 50', con flybridge y solárium en la proa, es el favorito de los grupos.</li>
<li><strong>Quinceañeras:</strong> El vestido en la proa, la familia en cubierta y la ciudad detrás de las fotos. <a href="quinceanera-yacht-party-miami.html">Más sobre quinceañeras en yate</a>.</li>
<li><strong>Aniversarios y propuestas:</strong> Un paseo al atardecer por el skyline, solo ustedes dos y la tripulación.</li>
<li><strong>Eventos de empresa:</strong> Clientes y equipos en los yates grandes, con mesa en popa y flybridge con vista.</li>
</ul>

<h2>Cómo reservar</h2>
{STEPS_ES}

<h2>Una fiesta en yate, hora por hora</h2>
<ul>
<li><strong>Hora 1:</strong> Embarque en nuestro muelle del río Miami y salida río abajo frente a las torres de Brickell hacia la bahía.</li>
<li><strong>Hora 2:</strong> Star Island, Palm Island y Fisher Island, las islas de las mansiones.</li>
<li><strong>Hora 3:</strong> Ancla en Nixon's Sandbar: agua clara y poco profunda para nadar junto al barco.</li>
<li><strong>Hora 4:</strong> Regreso con el skyline de frente. Reserve el turno de la tarde y la última hora es el atardecer.</li>
</ul>

<h2>Fiestas en nuestros yates</h2>
{{GALLERY}}

<h2>Yates para una fiesta</h2>
{{TABLE}}
<p>Vea la <a href="yacht.html">flota completa de 9 yates</a>, compare precios en la <a href="miami-yacht-rental-prices.html">guía de precios</a> o lea sobre el <a href="alquiler-de-yates-miami.html">alquiler de yates en Miami</a> en español.</p>
""",
    gallery=["lchaim_crew", "isabella_bay", "lchaim_dining", "empire_hero"],
    table=[("isabella", "Flybridge y plataforma de baño para la parada en el sandbar"), ("azimut-lchaim", "Tres cubiertas para el grupo grande"), ("aicon", "Flybridge con cojines naranja y salón de teca"), ("empire", "Jacuzzi a bordo, salón y comedor")],
    faq=[
        ("¿Cuánto cuesta una fiesta en yate en Miami?", "Desde $1,000 por 4 horas por el yate completo, con capitán y tripulación incluidos. El Isabella de 50' cuesta $1,500, el Azimut L'chaim de 65' $3,000, el Aicon de 75' $3,500 y el Empire II de 85' con jacuzzi $5,000, siempre por 4 horas."),
        ("¿Atienden en español?", "Sí. Reservamos y atendemos en español y en inglés, por llamada o WhatsApp, las 24 horas."),
        ("¿Podemos llevar nuestra música?", "Sí. El paseo es privado, así que los altavoces son suyos durante las 4 horas."),
        ("¿Desde dónde sale el yate?", "Desde nuestro muelle en 668 NW N River Dr, en el río Miami, a unos 10 minutos de Brickell y 15 de Miami Beach."),
        ("¿Necesitamos licencia o experiencia?", "No. Todos los paseos incluyen capitán y tripulación con licencia."),
    ],
    cta=("Reserve la fecha de su fiesta", "Los sábados y los atardeceres se llenan primero. Llame o escriba por WhatsApp y apartamos el yate para su fecha hoy."),
    related=[("alquiler-de-yates-miami.html", "Alquiler de yates en Miami"), ("quinceanera-yacht-party-miami.html", "Quinceañeras en yate"), ("yacht-party-miami.html", "Yacht parties (English)"), ("miami-yacht-rental-prices.html", "Precios")],
    service=("Fiesta en Yate en Miami", "Fiestas privadas en yate en Miami: cumpleaños, despedidas de soltera y soltero, quinceañeras y celebraciones. Capitán y tripulación incluidos, atención en español. Desde $1,000 por 4 horas.", "1000"),
    hreflang_group="party",
))

# ---------------------------------------------------------------- 13. Aluguel de iate (PT-BR)
PAGES.append(dict(
    slug="aluguel-de-iate-em-miami",
    lang="pt-BR",
    title="Aluguel de Iate em Miami desde $1,000 | Capitão Incluso",
    desc="Aluguel de iate e lancha em Miami com capitão e tripulação inclusos. Frota de 9 embarcações de 25 a 85 pés, passeios privativos de 4 horas pela Biscayne Bay, Star Island e o skyline, a partir de $1,000. Atendimento em inglês e espanhol.",
    h1="Aluguel de Iate em Miami",
    crumb="Aluguel de iate",
    lede="Iates e lanchas privativas em Miami com capitão e tripulação inclusos, a partir de $1,000 por 4 horas. Saída do Miami River, a 10 minutos de Brickell e 15 de Miami Beach.",
    facts=[("A partir de", "$1,000 / 4 horas"), ("Frota", "9 embarcações, 25 a 85 pés"), ("Reservas", "Ligação ou WhatsApp, 24 horas")],
    og=P["lchaim_fisher"][0],
    wa="Olá! Quero alugar um iate em Miami. / Hi! I'd like to rent a yacht in Miami. Date:",
    body=f"""
<h2>O passeio de iate em Miami, do jeito certo</h2>
<p>Alugar um iate em Miami é o programa que transforma a viagem: a Biscayne Bay, as mansões de Star Island, o skyline de Brickell e uma parada para nadar na água clara do sandbar, tudo em um passeio privativo de 4 horas. Nenhum passeio é compartilhado: o barco é do seu grupo, com capitão e tripulação licenciados inclusos no preço.</p>
<p>A frota tem 9 embarcações, de uma lancha a jato Yamaha de 25 pés até o Empire II de 85 pés com jacuzzi a bordo. O preço vai de $1,000 a $5,000 por 4 horas, sem plataforma e sem comissão de intermediário. A equipe atende em inglês e espanhol pelo WhatsApp e por telefone.</p>

<h2>Para onde o passeio vai</h2>
<ul>
<li><strong>Star Island, Palm Island e Hibiscus Island:</strong> As ilhas das mansões de celebridades, vistas da água.</li>
<li><strong>Fisher Island:</strong> A ilha privativa na entrada do canal de Government Cut.</li>
<li><strong>Nixon's Sandbar:</strong> Um banco de areia raso de água transparente em frente a Key Biscayne, a parada para nadar.</li>
<li><strong>Stiltsville:</strong> Casas sobre palafitas no limite da baía, dentro do Biscayne National Park.</li>
<li><strong>O skyline:</strong> Downtown e Brickell vistos da baía, melhor ainda no pôr do sol.</li>
</ul>

<h2>Como reservar</h2>
{STEPS_PT}

<h2>Ocasiões</h2>
<ul>
<li><strong>Aniversários e festas:</strong> O iate inteiro para o grupo, com a sua música nas caixas de som.</li>
<li><strong>Despedidas de solteira e de solteiro:</strong> O Isabella de 50 pés tem flybridge, solário na proa e plataforma de banho.</li>
<li><strong>Pôr do sol a dois:</strong> Reserve o horário da tarde e a última hora é o skyline dourado.</li>
<li><strong>Família:</strong> Crianças são bem-vindas e há coletes salva-vidas infantis a bordo.</li>
<li><strong>Antes ou depois do cruzeiro:</strong> O píer fica a poucos minutos do Port of Miami e dos hotéis do centro.</li>
</ul>

<h2>Nossos iates</h2>
{{GALLERY}}

<h2>Preços por embarcação</h2>
{{TABLE}}
<p>Veja a <a href="yacht.html">frota completa</a> e a <a href="miami-yacht-rental-prices.html">tabela de preços</a> (em inglês). Prefere espanhol? Veja <a href="alquiler-de-yates-miami.html">alquiler de yates en Miami</a>.</p>
""",
    gallery=["lchaim_fisher", "isabella_bay", "empire_hero", "anvera_skyline"],
    table=[("empire", "Empire II de 85 pés com jacuzzi a bordo"), ("aicon", "Flybridge com almofadas laranja e salão de teca"), ("azimut-lchaim", "Três conveses para grupos grandes"), ("anvera", "Convés aberto, design italiano"), ("azimut", "Flybridge com teto rígido"), ("isabella", "Flybridge, solário na proa e cabine"), ("axopar-brabus", "Lancha esportiva edição Brabus"), ("yamaha-255xd", "Lancha a jato para grupos pequenos")],
    faq=[
        ("Quanto custa alugar um iate em Miami?", "A partir de $1,000 por 4 horas no Flybridge de 50 pés, com capitão e marinheiro. O Isabella de 50 pés custa $1,500, o Azimut L'chaim de 65 pés $3,000 e o Empire II de 85 pés com jacuzzi $5,000, sempre por 4 horas."),
        ("Vocês falam português?", "A equipe atende em inglês e espanhol. Pode escrever no WhatsApp em português que respondemos em inglês ou espanhol."),
        ("Precisa de habilitação náutica?", "Não. Todos os passeios incluem capitão e tripulação licenciados."),
        ("De onde sai o iate?", "Do nosso píer em 668 NW N River Dr, no Miami River, a cerca de 10 minutos de Brickell e 15 de Miami Beach."),
        ("O passeio pode ser de 2 horas?", "Não. Todos os passeios são de 4 horas, o tempo de ver as ilhas, o skyline e ainda parar para nadar."),
    ],
    cta=("Reserve o seu passeio em Miami", "Fins de semana e horários de pôr do sol são os primeiros a acabar. Ligue ou mande WhatsApp e seguramos o iate para a sua data hoje."),
    related=[("alquiler-de-yates-miami.html", "En español"), ("index.html", "In English"), ("star-island-boat-tour-miami.html", "Star Island boat tour"), ("miami-yacht-rental-prices.html", "Preços (English)")],
    service=("Aluguel de Iate em Miami", "Aluguel de iates e lanchas privativas em Miami com capitão e tripulação inclusos. Frota de 9 embarcações. A partir de $1,000 por 4 horas.", "1000"),
    hreflang_group="home",
))
