# SEO Work Notes — Miami Yacht Collective

Running log so future sessions build on this instead of repeating it. One lesson per entry, summary first.

---

## 2026-12-08 (4 hour rates only)

Sebastian Chaves, Dec 8, 2026: a 2 hour or 3 hour trip is not the same price as a 4 hour charter, on every boat. Every listed rate is for a 4 hour private charter. The site does not publish a price for 2, 3, 6, or 8 hours, and it does not say shorter trips are available or unavailable. Where a rate note used to make that claim (the main rate statements on /prices, each yacht page rate note, the experience and destination rate notes, and llms.txt), the line is "Want more than 4 hours? Contact us and we will set it up." Contact us links to /contact. The figures $375, $875, and $1,250 stay only as math on the 4 hour rate. Edited in the HTML and in seo-tools/build_site.py, occasions.py, ia.py, pages_spec.py, and fleet_content.json. The generators were not run.

---

## 2026-12-04 (occasion pages, three offers)

Owner approval from Dec 3: the occasion pages publish only the 50' Isabella at $1,500, the 75' Aicon at $3,500 and the 85' Empire II at $5,000. On those three, the 4 hour rate includes captain, crew, fuel, taxes and fees. The same-price claim for a shorter trip was removed on 2026-12-08 (see the 2026-12-08 note). Jet skis are $150 extra on regular dates. Ice and guests bringing alcohol stay confirmed only on the 50' Isabella. Copy lives in `seo-tools/occasions.py` (called from `build_site.py`). `generate_pages.py` skips those slugs. The `/prices` ItemList is rewritten to the same three offers by `patch_prices` in `ia_migrate.py`; the visible table still lists the other five yachts. The public address is `info@miamiyachtcollective.com` (`EMAIL = EMAIL_BRANDED` in `seo-tools/ia.py`), published in the footer, schema, and llms.txt.

---

## 2026-11-04 session (Claude, content/perf review pass — branch `ia-overhaul-2026-10`, not committed)

### Summary
Pricing on the nine yacht pages went from three cards (4h price, "6 hours Ask for quote", "8 hours Ask for quote") to one price card plus "Longer charters available, ask for a quote" — no 6h/8h figures exist anywhere in the site data, so the placeholders came out rather than being filled. Every "Book now" label became "Check availability" (chrome `T["book_now"]`, homepage cards, sticky bar; ES/PT "Ver disponibilidad"/"Ver disponibilidade"). The homepage got the missing 25' Yamaha 255XD card and each card's "Luxury yacht in Miami, NNft" subtitle became one concrete detail from `FLEET` amenities. Mobile speed: jQuery/webflow.js are `defer` on the pages that still load them, yacht pages preload their first gallery photo, About/Gallery preload the CSS hero photo, the three autoplay videos inside About's hidden legacy section no longer download, the Gallery hero video is `preload="none"`.

### Lesson: landing-page fleet cards were inserted once and never refreshed
`patch_landing()` only inserted `chrome.cards()` when the page had none, so the 23 landing pages kept whatever `card()` rendered on 2026-10-28 (no `data-yacht`, old label). `ia_migrate.py` now re-renders every `myc-cards` block from the boat links inside it; label/price/photo edits propagate on the next `--write`.

### Flagged, not changed (needs the owner)
- Homepage Webflow "Club / Fishing / Diving / Tours / Sailing" cards were template filler claiming services MYC does not offer; the section is now `hidden` with a TODO comment, not deleted.
- Homepage headings still carry template copy ("Crafting unforgettable journeys at sea with unmatched elegance…", "Your journey, your way — from bespoke menus to custom itineraries…" — catering is unconfirmed). Headings are not changed without instruction.
- The four homepage testimonials remain unverified (existing TODO).
- `about.html` shows the full-size `deepblue-1.jpg` (408 KB) below the fold; an 800px copy exists but `src` paths are not changed without instruction.
- Party photos (`photos/party/`) are Pinterest/Instagram sourced (existing OWNER-TODO entry) and some filenames contain other businesses' names and URL-unsafe characters.

## 2026-10-28 session (Claude, information-architecture rebuild — branch `ia-overhaul-2026-10`, local dev server only, not pushed)

### Summary
The flat Webflow export (every page a root `.html`) became a sectioned site with clean URLs: `/yachts/<length>-<name>`, `/experiences/<slug>`, `/destinations/<slug>`, `/events/<slug>`, `/guides/<slug>`, plus `/prices`, `/book`, `/faq`, `/add-ons` and three legal drafts. One shared header (Yachts / Experiences / Destinations dropdowns, Prices, Guides, About, Contact, EN·ES·PT, call icon, "Book a Yacht" → WhatsApp) and one four-column footer are rendered from `seo-tools/chrome.py` onto every page. The nine yacht pages were rebuilt on a new template (stat strip, lightbox gallery, pricing tiers, `<dl>` specs, included/amenities, sample itinerary, occasion chips, FAQ, WhatsApp booking widget with a form fallback, similar yachts, sticky price bar). Every old URL 301s once to its final URL; `cleanUrls` and `trailingSlash:false` are on.

### URL map (old → final)
- `/` stays. `yacht.html` → `/yachts`. `services.html` → `/experiences` (`services.html#events` → `/events`). `guides.html` → `/guides`.
- Yachts: `empire` → `/yachts/85-empire` (was `deep-blue` → `/yachts/85-empire` until 2026-11-30), `aicon` → `/yachts/75-aicon` (was `ferretti` → `/yachts/75-ferretti` until 2026-11-27), `azimut-lchaim` → `/yachts/65-azimut-lchaim`, `anvera` → `/yachts/62-anvera`, `azimut` → `/yachts/55-azimut`, `isabella` → `/yachts/50-isabella` (was `/yachts/48-isabella` until 2026-11-30), `maxum` → `/yachts/50-isabella` (was `/yachts/46-maxum` until 2026-11-30), `axopar-brabus` → `/yachts/28-axopar-brabus`, `yamaha-255xd` → `/yachts/25-yamaha-255xd`.
- Experiences (slug kept, nested): birthday, bachelorette, bachelor, quinceañera, yacht-party, party-boat-rental, proposal, wedding, private-sunset-cruise, corporate, family, yacht-photoshoot, yacht-charter-before-cruise → `/experiences/<slug>`.
- Destinations: sandbar-yacht-charter-miami, star-island-boat-tour-miami, yacht-rental-miami-beach, south-beach-yacht-rental, yacht-rental-brickell → `/destinations/<slug>` (breadcrumbs and BreadcrumbList now say Destinations, not Experiences).
- Events: art-basel, new-years-eve, spring-break, miami-grand-prix → `/events/<slug>`.
- Guides: the four guides → `/guides/<slug>`.
- `miami-yacht-rental-prices.html` → `/prices`; `booking.html` → `/book`; `about`, `contact`, `gallery` → extensionless.
- **Kept at the root, by design:** `boat-rental-miami` (a head-term landing page, not an occasion), and the Spanish/Portuguese pages at their keyword slugs (`/alquiler-de-yates-miami`, `/fiesta-en-yate-miami`, `/aluguel-de-iate-em-miami`). `/es` and `/pt` 301 to the ES/PT home pages for the language switcher's benefit.
- Share cards moved with their pages (`photos/og/50-isabella.jpg` etc.; `make_og.py` keys renamed, 7 new cards rendered).

### Redirects
`vercel.json` now has 124 redirects, all `statusCode: 301`, every destination a final URL (the old 308 chains such as `/detail_yacht.html → /yacht.html → /yachts` were flattened). Both the `.html` and the old extensionless spelling of every page redirect. Template artifacts (`detail_*`, `utility/`, `logo-preview`, `yacht-details`) and the dead March/August slugs are covered in both spellings. `seo-tools/sitemap-before-ia-2026-10-28.xml` is the frozen list of old URLs that `seo_validate.py --base` curls (each must be 200 or exactly one 301 to a 200).

### Titles and descriptions
- **Titles changed: none.** Every existing title was kept (price-in-title boat titles, 2026 price/guide titles, the ES/PT titles). New pages: "Yacht Charter Destinations in Miami | Miami Yacht Collective", "Miami Event Week Yacht Charters | Miami Yacht Collective", "Miami Yacht Charter FAQ | Miami Yacht Collective", "Yacht Charter Add-Ons in Miami | Miami Yacht Collective", "Privacy Policy | …", "Terms of Service | …", "Cancellation Policy | …". The yacht H1s keep the existing "{len}' {Name} — Yacht Rental in Miami" wording (it carries the jet-ski / Jacuzzi USP and matches the title keyword) rather than the "{len}' {Name}: Yacht Charter in Miami" pattern.
- **Descriptions: all 46 existing pages were over 155 characters (156–236).** Each was rewritten to ≤155 keeping the facts and voice; the canonical list is `DESCRIPTIONS` in `seo-tools/ia.py`, old values are in `git show ac3c47c:<old file>`.

### Schema
Service (not Product) kept on yacht pages — it is what was live and what a charter is — but enriched: `serviceType`, image array, `availableChannel`, `UnitPriceSpecification` with `referenceQuantity` 4 HUR, `seller`. Site-wide `@graph` of Organization + LocalBusiness (same `#business` @id as before; pages that already define the LocalBusiness only get the Organization), WebSite on the home page, BreadcrumbList on every page but home (added to about/contact/gallery), ItemList on `/yachts`, `/experiences`, `/destinations`, `/events`, `/guides`, FAQPage wherever FAQs are visible, Article on the guides unchanged. No AggregateRating anywhere.

### Internal linking (enforced by `seo_validate.py`)
Yacht pages link `/yachts`, 3 similar yachts, 4 occasions and `/prices`. Every experience/destination/event page got a 3-card "recommended yachts" block (from its own boat table) and its related block now carries ≥2 experiences and a guide. Guides link ≥2 yachts and ≥2 experiences with descriptive anchors. Hubs list all children. Footer carries every yacht, the top occasions and destinations, Boat rentals, Events, Prices, Guides, Company links and the legal/language rows, so no sitemap URL is an orphan (long-tail experience pages are reachable from the nav via their hub).

### Performance / accessibility
Generated pages (yacht pages, hubs, FAQ, book, legal, 404) and the 30 landing pages no longer load jQuery + `webflow.js` (≈790 KB) or the custom cursor; only `index`, `about`, `contact` and `gallery` keep them for their Webflow interactions. Yacht galleries render five 800-px WebP thumbnails (made on demand by `build_site.py`) with the full-size originals only in the lightbox; the old pages loaded every original (7.3 MB on the Isabella page → 0.9 MB). Heading outlines were fixed without visual change (re-tagged Webflow headings keep their size via class rules; hidden legacy sections demoted to `<p>`). Lighthouse numbers are in the final report of this session (local before/after on the same machine; live before: home 68/91/100/100, Isabella 70/94/100/100).

### Tooling (all in `seo-tools/`)
`ia.py` (URL map, fleet data, descriptions, WhatsApp map, link rewriting) · `chrome.py` (header, footer, sticky bar, modal, cards, document shell, translations) · `build_site.py` (generated pages) · `ia_migrate.py` (legacy page migration, idempotent re-link, patches, vercel.json/robots/sitemap/llms, theme CSS block from `ia_block.css`) · `devserver.py` (Vercel-like local server) · `check_ui.py` (Playwright keyboard/touch checks) · root `seo_validate.py` (acceptance checks). `sitewide.py` is retired; `generate_pages.py` now writes from the frozen `landing-legacy-template.html` and must be followed by `ia_migrate.py --write`.

### Lessons
- `backdrop-filter` on a fixed header makes it the containing block for a fixed child: the full-screen mobile panel collapsed until the filter was removed.
- A `body`-level "on light" class leaked into the dark hero breadcrumbs; scope such modifiers to sections.
- The generated pages have no inline `.myc-*` styles, so the landing-page component CSS (facts, tables, CTA band…) now lives in the theme block.
- Playwright `expect_popup` on a `wa.me` link resolves after WhatsApp's redirect to `api.whatsapp.com/send/?phone=…&text=…` (spaces as `+`).

---

## 2026-10-16 session (Claude, tourist-SEO branch `seo-tourist-2026-10`, Vercel preview before merge)

### Diagnosis
Technical SEO was already clean (35 indexable pages, canonicals, titles <= 60, schema, Brotli, redirects, live = repo). The gaps were conversion and coverage: no sticky CTA on phones (70% of traffic), bare `wa.me` links (owner cannot tell which page a lead came from), Lighthouse mobile 71 / LCP 5.6 s on the homepage (Google Fonts CSS blocked render for ~0.8 s), no hreflang, the Miami Beach / Brickell / party-boat pages had 3 to 4 inbound links, and no pages for the tourist calendar (Art Basel, NYE, spring break / Ultra, F1), Star Island sightseeing, South Beach, families, weddings, quinceañeras, photoshoots, pre-cruise days, or Portuguese speakers.

### Owner answers used (2026-10-16)
Only 4-hour charters; prices identical on every date including events; no Portuguese speaker on the team; commercial photo and video shoots allowed; children welcome with children's life jackets on board; ceremonies on board allowed. Not answered: whether the captain narrates Star Island (page avoids "guided").

### Shipped on the branch
- **Sticky mobile Call + WhatsApp bar** on every page (`.myc-sticky-cta`, mobile-only CSS in `myc-theme.css`, body padding so the footer clears it).
- **Prefilled WhatsApp text** on every `wa.me` link, per page (boat name / occasion / language), so the first message identifies the page. `js/tracking.js` now tracks every `tel:` and `wa.me` link with `cta_location` (modal / sticky / inline); before, the CTA-band WhatsApp buttons were not tracked at all.
- **Speed:** Google Fonts loaded as `preload` + `onload` swap (non-blocking) on all pages; header logo is a 420px WebP (20 KB vs 61 KB PNG); mobile hero poster is WebP (66 KB vs 87 KB). Not done: responsive `srcset` for the homepage cards (gain is marginal at phone DPR) and the Webflow CSS is still render-blocking (layout depends on it).
- **hreflang** clusters: `/` + `alquiler-de-yates-miami` + `aluguel-de-iate-em-miami` (en / es / pt-BR / x-default) and `yacht-party-miami` + `fiesta-en-yate-miami`, in the HTML heads and as `xhtml:link` in the sitemap.
- **13 pages** generated from `seo-tools/pages_spec.py` via `seo-tools/generate_pages.py` (template: the sandbar page): Star Island, South Beach, Art Basel, New Year's Eve, spring break / Music Week / Ultra, Grand Prix, before-or-after-cruise, photoshoot, family, wedding, quinceañera, fiesta-en-yate (es), aluguel-de-iate (pt-BR). Each has Service + BreadcrumbList + FAQPage schema, a 4-image gallery from the `-800.webp` set, a boats table, 4 to 5 FAQs, a related-links block and the CTA band.
- **Internal links:** `.myc-related` block on all 18 existing landing pages and guides; 7 new cards plus a "Miami events on a yacht" section (`services.html#events`) on the hub; homepage explore paragraphs extended; footer gained Star Island Tours, Weddings, Family Charters, Miami Events and a Português link on every page.
- Spanish page title now "Alquiler y Renta de Yates en Miami | Desde $1,000" (LatAm "renta" wording) with one added sentence in the lede.
- `sitemap.xml` regenerated (48 URLs, lastmod 2026-10-16), 13 extensionless redirects added to `vercel.json`, `llms.txt` updated, `seo-tools/` and `scripts/` added to `.vercelignore`.

### Lessons
- `seo-tools/sitewide.py` is idempotent and is the one place for the WhatsApp message map, the hreflang clusters, the related-links map and the footer additions. Re-run it after regenerating pages.
- `detail_*.html` and `search.html` were touched by the sitewide script (sticky bar, prefill). They are robots-blocked; `detail_*` stays unstaged as before.
- The Playwright QA script must click a *visible* `[data-modal]` on mobile; the nav "Book Now" is hidden under 768px.
- PageSpeed Insights' anonymous API quota was exhausted; `npx -y lighthouse@12 <url> --form-factor=mobile --screenEmulation.mobile --chrome-flags="--headless=new"` works with the local Chrome.
- Event pages carry dates in copy, fact tiles and FAQ. Refresh every January (Art Basel is announced ~a year ahead; the F1 2027 date was not confirmed by F1 at writing, so the page says "early May").

### How to export Search Console data (for the owner)
1. Open https://search.google.com/search-console, pick the `miamiyachtcollective.com` property.
2. **Performance > Search results**: set the date range to "Last 3 months", tick Clicks, Impressions, CTR and Position, then click **Export** (top right) > **Download CSV**. The zip holds Queries.csv and Pages.csv.
3. **Indexing > Pages**: click **Export** > CSV for the indexed / not-indexed breakdown.
4. Send the files or paste the Queries and Pages tables into the chat.

### Open
- Owner: preview the branch on a phone, then approve the merge (`git push deploy seo-tourist-2026-10:main` fast-forwards main after merging into `design-overhaul`).
- Owner: Search Console export; resubmit sitemap after launch; confirm Star Island narration.
- Watch for cannibalisation between `south-beach-yacht-rental` and `yacht-rental-miami-beach`, and between `spring-break-yacht-miami` and `party-boat-rental-miami`, in Search Console after 4 to 6 weeks.


## 2026-10-04 session (Claude, traffic audit and three rounds of fixes — all live)

### Diagnosis: the site is healthy; the domain is new and has no footprint
Domain registered 2026-03-04. Vercel Web Analytics showed 53 to 177 unique visitors a month from June to September, with Google sending only 16 to 25 of them. Brand searches return only our own pages: no TripAdvisor, Yelp or third-party reviews. URLs churned for months (11 pages deleted 12 days after launch, occasion pages re-created under new names in July, blog removed in August). On-site work helps, but reviews, listings and links are the larger lever. No Search Console data was available to me; ask the owner for exports before diagnosing rankings.

### Shipped
- **c6667a8 / a28be9c:** photos recompressed in place (709 MB to 55 MB), `vercel.json` tracked with security headers and redirects for dead URLs, boat pages expanded with unique copy and FAQ, corporate and sandbar pages added.
- **49c890b (speed, guides, boat pages, titles):** 800px WebP card photos on `index.html` and `yacht.html` (23 MB to 4.8 MB), lazy-loading and image dimensions, hero video recompressed and skipped on phones, 7-day media cache. Guides hub plus four guides. "On board" sections and per-photo alt text on boat pages. Every title at 60 characters or fewer. Boat H1s carry a search term. Homepage testimonials and counter digits demoted from `h2` to `div`. Gallery stock images replaced with fleet photos.
- **7e74523 (+ Spanish follow-up):** seven landing pages: boat rental, party boat, bachelor party, proposal and anniversary, Miami Beach, Brickell, and a Spanish page.

### Lessons
- **Titles are now short on purpose.** This reverses the July note that 77 to 91 character titles were deliberate. Keep them at 60 or fewer.
- **Superseded:** the July note "any new content must say max 13 guests" is void. Numeric guest counts are forbidden (see CLAUDE.md).
- **`boat-rental-miami.html` exists despite the July finding that the head term is marketplace-walled.** It was built at the owner's request to cover the long tail ("with captain", small-boat prices). Do not expect it to rank for the head term.
- **Haulover has a page (2026-12-04).** `/destinations/haulover-sandbar-boat-party-miami` offers the north-bay day. Boarding is still 668 NW N River Dr. Do not claim a pickup at Haulover Park, and do not combine it with Nixon's on one charter. The sandbar guide still describes the geography.
- **Location pages are not pickup pages.** Miami Beach and Brickell pages describe travel to the Miami River dock only.
- **`party-boat-rental-miami.html` overlaps `yacht-party-miami.html`.** It is aimed at smaller boats and the "private, not ticketed" angle, and the two link to each other. Watch Search Console for the two competing on the same queries.
- **Acgua Alberti's page shows Deep Blue's photos.** Its gallery srcs are `photos/deep-blue-90/*`; only `photos/legacy/acgua-alberti.avif` is its own. No "On board" section was written for it.
- **Template stock images on the homepage, About and Gallery were replaced the same day** with fleet photos cropped into `photos/site/`. Still stock: the three background videos on `about.html` (their sections are hidden by the theme) and the `View-Yacht-Showcase` text badge.
- **New pages are generated from `sandbar-yacht-charter-miami.html`** by replacing the head tags, the three JSON-LD blocks and everything between `<section class="myc-hero">` and the footer. The Spanish page's menu and footer were then translated by hand in the file, so regenerating it would lose them.
- **Correction to my own audit:** homepage testimonials are named, not anonymous, and boat-page main copy was about 45% shared before this work, not 50%.

- **Acgua Alberti removed (same day, owner's decision).** Page deleted, `/acgua-alberti` and `/acgua-alberti.html` redirect to `deep-blue.html`, fleet count changed from 10 to 9 on every page, top price is now $5,000, both Stripe links deactivated and its pay pages removed. If the boat comes back with its own photos, restore it from git history (`git show 3a078a0:acgua-alberti.html`) and reverse those counts.

### Open
- Owner: Google reviews, Business Profile posts, TripAdvisor/Yelp/Bing/Apple listings, local links (see OWNER-TODO.md).
- Owner: real specs per boat, more Maxum and 55' Azimut photos (one each today).
- Resubmit `sitemap.xml` in Search Console (35 URLs now) and export queries and page indexing after 3 to 4 weeks.
- "(2026)" in the prices and license titles needs a January 2027 refresh.

---

## 2026-07-09 session (Claude, design overhaul — branch `design-overhaul`)

### What shipped (commit 1210d8f, NOT yet merged to main)
"Midnight & Champagne" premium theme: new `css/myc-theme.css` override layer loaded after the Webflow CSS on all 25 pages (detail_*.html, 401, logo-preview skipped). Midnight navy / warm ivory / champagne gold, Cormorant Garamond display serif + Inter Tight body. NO changes to titles, metas, headings text, alt text, image srcs, hrefs, schema, or URLs — the 2026-07-08 SEO pass is fully preserved.

### Key mechanics for future sessions
- The theme wins over per-page inline `<style>` blocks via specificity prefixes: `html .modal-*` (head styles), `body .myc-*` / `body .home-faq-*` (body styles), and `!important` only where inline `style=""` attributes had to be beaten (`.yacht-page-header`, `.footer-nap-block`, booking/contact pill CTAs targeted by `a[style*="#25D366"]`).
- Fixed pre-existing bug: white nav links were invisible on light pages (all pages use the base transparent header). Header is now permanent navy glass.
- Font loading: webfont.js + WebFont.load (Lato/Aclonica/Inter Tight) replaced sitewide with one `display=swap` css2 link (Cormorant Garamond + Inter Tight). Any NEW page must copy the new head pattern.
- Booking modal upgraded on all pages: role=dialog, aria-modal, focus trap/restore; open() focuses close btn after a 60ms rAF delay (visibility transition race).
- Local QA: expected console 404s remain /videos/* and /_vercel/insights only. Axopar page has a pre-existing Webflow "improperly configured forms" warning (template artifact).

---

## 2026-07-08 session (Claude, autonomous SEO run)

### Lesson: The live site and the local working tree have diverged — trust git, not the filesystem
The owner (or a Next.js experiment) moved `css/`, `js/`, `images/`, `photos/`, `videos/` into an untracked `public/` dir, leaving ~430 uncommitted deletions in the working tree. The live site still serves the committed root-level dirs. Never `git add -A` in this repo; stage files explicitly. I restored `css/ js/ images/` locally via `git checkout --` for verification only.

### Lesson: Owner standardized all guest capacities to "up to 13 guests" (uncommitted edits, likely USCG 12-passenger + captain rule)
index.html/yacht.html/detail pages all edited to 13. `llms.txt` still said 30/20/15 — fixed this session to match. Any new content must say max 13 guests per charter.

### Lesson: Prior session's audit (2026-05-17) already shipped the critical fixes
sitemap.xml, robots.txt, llms.txt, LocalBusiness+Service+Breadcrumb schema, template brand-name cleanup are all live and verified (curl 200s this session). Don't redo. Remaining gaps found this session:
- No FAQ content or FAQPage schema anywhere
- No Open Graph / Twitter Card tags on any page
- services/contact/booking missing meta descriptions; booking has no H1
- yacht.html (the nav "Yachts" fleet page!) was noindexed + robots-blocked as a "template artifact" but is linked 4x from homepage nav — wasted link equity
- yacht.html + detail_*.html linked to yamaha-255xd.html which 404s (boat photos exist in public/photos/yamaha-255xd-25/ but page was never created; no price/capacity facts available, so card removed rather than page invented)
- No dedicated intent pages for "yacht party miami" / "sunset cruise miami" (the two biggest non-brand intents we can win); party photos exist in public/photos/party/
- priceRange "$$$" instead of numeric; no hasOfferCatalog

### Lesson: Facts for content must come from llms.txt + yacht page schemas
Verified facts usable in copy: fleet 28–90 ft, from $899/4hr (Maxum) to $3,000/4hr (Deep Blue), licensed captain + crew included on every charter, departs 668 NW N River Dr on the Miami River (10 min Brickell / 15 min Miami Beach), 24/7, booking via call/WhatsApp (787) 664-5040, areas: Biscayne Bay, Star Island, Fisher Island, Stiltsville, Nixon's Sandbar. DO NOT invent: fuel policy, BYOB policy, cancellation policy, catering details — owner never confirmed these.

### Party photo filenames contain other businesses' names
public/photos/party/ has files like "best-miami-boat-rentals_-aquarius-boat-rental-...jpg" (scraped from Instagram/Pinterest). When using, copy + rename to neutral SEO names (miami-yacht-party-XX.jpg) and skip photos watermarked/branded by competitors.

### Lesson: Occasion pages are how small operators win Miami yacht SERPs (research-backed)
Fresh SERP research (July 2026, 15 searches): "birthday yacht party miami" and "bachelorette yacht miami" are won exclusively by small local operators with DEDICATED landing pages (feelingyachty, primeluxuryrentals, onkor, vistayachts) — zero marketplaces. "miami yacht rental prices" is won by standalone price-guide pages with real numbers and a year in the title. "sunset cruise miami" head term is Viator/$14-ticket territory — only winnable with the "private" modifier. "boat rental miami" is marketplace-walled; don't chase it. Head term "yacht rental miami" is winnable long-term (miamiyachtingcompany holds #1 as a local operator).

### Shipped this session (2026-07-08)
- 6 NEW pages: yacht-party-miami.html, birthday-yacht-party-miami.html, bachelorette-yacht-party-miami.html, private-sunset-cruise-miami.html, miami-yacht-rental-prices.html (2026 price table, all 10 yachts), yamaha-255xd.html (fixes the 404 fleet card)
- services.html REBUILT: was Webflow template junk ("Donut Ride"/"Banana Ride" cards hotlinking another site's CDN) → now the Experiences hub linking all occasion pages
- yacht.html rehabilitated: removed noindex + robots block, real title/meta/canonical, ItemList schema, H1 "Yachts & Boats for Rent in Miami"
- index.html: title → "Yacht Rental Miami | Private Charters from $899…", new meta, 6-question FAQ section + FAQPage schema, LocalBusiness priceRange "$899 - $3,000" + hasOfferCatalog (10 offers), "Yachtlux Club" artifact reworded
- Site-wide: "Experiences" nav link on all pages, footer "Experiences" column (6 links), full OG/Twitter tags on all 22 indexable pages (9 pages had stale duplicate og:description tags from Webflow — removed)
- contact/booking: meta descriptions + intent titles; booking got an H1 (promoted existing h2); gallery H1 aligned to party intent
- sitemap.xml: +7 URLs, lastmod 2026-07-08; robots.txt: yacht.html unblocked; llms.txt: 10 vessels, capacities fixed to 13, experience pages listed

### Lesson: f-string page generation ate a JS brace — always console-check generated pages
Generated pages had `WebFont.load({...})` missing a closing brace (f-string `{{` escaping), which threw "Unexpected token ')'" on every new page. Caught only via Playwright console. Any future template generation: load the page headless and assert zero console errors (excluding local-only 404s for /_vercel/insights and /videos/*).

### Lesson: verify with a fresh-context agent — it caught what self-review missed
The adversarial verifier found: stale duplicate og:description tags (first-tag-wins for WhatsApp/FB previews — the old one advertised "onboard catering", an unverified amenity), the "Yachtlux Club" template artifact, and an implied-champagne phrase. All fixed. It also confirmed: all 25 JSON-LD blocks parse with no duplicate keys, all prices/capacities consistent across text+schema+llms.txt, all links/sitemap/robots/modals clean.

### Open items / caveats for next session
- seo-reference.json is now STALE (predates this pass) — seo_validate.py comparisons against it will fail; regenerate reference before using
- Party photos (photos/party/) are Pinterest/Instagram-sourced third-party images the owner collected. Copyright + authenticity risk. Owner should replace with real charter photos ASAP; keep filenames/dimensions to avoid touching HTML
- Owner's uncommitted "up to 13 guests" edits on index/yacht/detail pages were included in this commit (consistent, intentional). detail_*.html template pages still carry uncommitted edits — left unstaged (robots-blocked artifacts)
- Titles run 77–91 chars (keyword+price front-loaded, brand suffix truncates in SERPs) — deliberate
- Email in schema/llms.txt is still sebastian@mcaiconsulting.com — action plan item 15 (business-domain email) still open
- Off-site work still owned by Sebastian: GBP services/photos/reviews cadence, Yelp/TripAdvisor listings, Bing Places/Apple Business Connect, 305/786 number
- DONE later same day: Google Search Console property https://miamiyachtcollective.com/ added under sebastian@mcaiconsulting.com (auto-verified via existing DNS record) and sitemap.xml resubmitted 2026-07-08 — GSC read it immediately: Status Success, 22 discovered pages. Check Pages report in ~1-2 weeks for indexing coverage of the 6 new pages.
