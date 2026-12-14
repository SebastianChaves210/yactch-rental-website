# Rebuild notes (branch `rebuild/master-2026-12`)

Unattended run started 2026-12-14. Nothing here is merged or pushed. Every step is its own commit on this branch.
At each "wait for my OK" point the report is written below and the most conservative option was taken.

## 0. Codebase study (the report you asked for before any change)

**How pages are made.** There is already a build step, in Python, with no npm:

| Layer | Files | What it does |
|---|---|---|
| Data | `seo-tools/ia.py` (`PAGES` URL map, `FLEET`, `DESCRIPTIONS`, `WA`), `seo-tools/fleet_content.json` | One registry for URLs, yachts, prices, meta descriptions and WhatsApp prefill text |
| Shared partials | `seo-tools/chrome.py` | Header, footer, sticky phone bar, booking modal, fleet card, document shell, homepage hero. Labels for EN / ES / PT in its `T` dict |
| Generated pages | `seo-tools/build_site.py` (+ `occasions.py`, `pages_spec.py`) | 9 yacht pages, `/yachts`, `/destinations`, `/events`, `/faq`, `/add-ons`, legal drafts, `/book`, `404`, some occasion pages |
| Migrated pages | `seo-tools/ia_migrate.py --write` | Home, About, Contact, Gallery, Prices, most landing pages, guides, the ES/PT landing pages. Hand-written HTML whose header, footer, sticky bar, modal and fleet cards are re-rendered in place on every run. Also writes `vercel.json`, `robots.txt`, `sitemap.xml`, `llms.txt` and the minified theme CSS |

**CSS.** `normalize.css`, `webflow.css`, `miami-yacht-collective.webflow.css`, `myc-theme.css` on every page. `myc-pages.css` on 28 of 79 HTML files (the generated ones). `myc-theme.css` ends with a block minified from `seo-tools/ia_block.css`; `myc-pages.css` is minified from `seo-tools/ia_pages.css`. Edit the sources, not the minified files.

**JS.** `js/tracking.js` (GA4 events), `js/myc-site.js` (dropdowns, mobile menu, lightbox, WhatsApp forms, fleet filters), Lenis from unpkg, jQuery + `webflow.js` on the pages that still use Webflow interactions (home, About, Contact, Gallery). `js/deal-popup.js` is an expired campaign (ended 2026-11-10) and no longer loads.

**How forms submit.** Every form builds a WhatsApp message and opens `wa.me`. Forms marked `data-lead` (on `/book` and `/contact`) are also posted to `formsubmit.co/ajax/<owner gmail>` first, so those leads reach the owner's inbox. Honeypot field `company`. The only server code is `api/deal-signup.js` (phone numbers for the expired flash-deal campaign, stored in Vercel Blob). There is no CRM.

**Deploy.** Vercel project builds from `main` of the `deploy` remote. Static files, `cleanUrls`, 301s generated into `vercel.json`.

**Risks found.**
1. **The committed HTML has drifted from the generators.** Running `build_site.py` today changes 20 files and fails on one occasion page (a 173 character description). Live pages carry hand edits made after the last build (extra internal links, reworded FAQ answers, a New Year's line on the Aicon). A blind rebuild would silently delete them. Handling: pages I rebuild take their copy from the live HTML first (`seo-tools/sync_from_live.py`); pages I do not rebuild only get their shared chrome refreshed in place.
2. Some live pages still say "eight yachts" and "$1,500" in the footer (the legal drafts) because they were never re-rendered. The chrome refresh fixes that.
3. The audit's "54 pages x 3 languages" would be 108 new translated pages. Nobody on the team reads Portuguese (CLAUDE.md). See 1.4 below.
4. `CLAUDE.md` rules that the Dec 13 instructions supersede: 6 and 8 hour prices (now confirmed for four yachts), jet skis ($200, was $150), and the "Guests: Based on your needs" row (now removed everywhere).
5. The homepage and `/book` show a "5.0 on Google" block with four reviews hard-coded in `chrome.py`. Per the Dec 13 note it is now hidden until a reviews data file is marked verified.

6. `CLAUDE.md` says `cleanUrls: true`. It is off in production: every page is served by a generated rewrite in `vercel.json`. New pages need `ia_migrate.py --write` or they 404.

## What was done (one commit per step, nothing merged or pushed)

| Commit | Step |
|---|---|
| `0da74a6` | Codebase study |
| `5e29f57` | Design system, clickable header, lead pop-up, floating WhatsApp, specialist band, photo heroes (1.2, 1.3, 1.5, 3.1 to 3.5) |
| `176581e` | Yachts page and yacht page template (2.1, 2.2, 6.3 trust row, 6.4 newsletter) |
| `03b32c5` | Dec 13 facts sitewide: jet skis $200, no guests field, one card everywhere |
| `175199d` | Homepage below the hero (phase 4) |
| `2553539` | Spanish and Portuguese yacht pages and listing, hidden |
| `e1e24b2` | Review fixes: full yacht names on cards, Highlights always visible |
| `61df23b` | Phase 5 and 1.6: other templates on the shared sections |
| `9302d1e` | B-55: year tokens out of four titles |
| `96cb5f8` | B-53: per-page WhatsApp prefills |
| `8f1da7e` | Phase 8: footer brand band, jQuery hosted locally |
| `d276408` | Phase 7: landing-page galleries on the photo pipeline |
| `9596845` | B-51: boating license guide (sections A to E and G) |
| `eeaf343` | Performance: rebuilt templates skip the Webflow stylesheets |
| `1d514cd` | Spanish and Portuguese for the remaining 42 pages, hidden |
| last | Notes, checklist |

Screenshots (1440 px and 375 px): `~/Desktop/myc-review/rebuild-2026-12/final-*.png` (English, plus `final-es-*` and `final-pt-*`). Local preview: `python3 seo-tools/devserver.py`, then http://localhost:8000. Translated pages: `/es/...` and `/pt/...`; the translated homepages are at `/es/home` and `/pt/home`.

### Review items from the last round
- **(a) Empty Highlights.** The list waited for a scroll reveal, so it was blank until the page moved. It is now always visible on all nine yacht pages.
- **(b) Cut-off card names.** Fixed: the full name shows and wraps ("85' Empire II with Jacuzzi", "28' Axopar Brabus Edition").
- **(c) "Taxes and fees included".** Kept for the Isabella, Aicon and Empire II. The live pages already said "The rate includes the captain, crew, fuel, taxes and fees" before this branch (checked against commit `4d83f37`).
- **Bug I introduced and fixed.** From `03b32c5` to `e1e24b2`, an old patch re-inserted the recommended-yachts block on every run on 13 pages (eleven copies each). Restored and corrected in `61df23b`. Nothing was deployed.

### Phase 1
- **1.1** No new build step: the Python generators already give shared partials. Added per-language text files (`seo-tools/i18n/`), data files (`seo-tools/data/`) and a photo pipeline (`seo-tools/photos.py`). URLs are identical.
- **1.2** Fleet, Experiences and Destinations are links; the arrow is its own button. Hover, arrow, keyboard and touch are covered by `seo-tools/check_ui.py`.
- **1.3** `a { color: inherit }` plus light and dark link rules. No blue or purple link found.
- **1.4** Done for all 52 pages, **hidden**: 104 files under `es/` and `pt/`, all `noindex`, none in the sitemap, no hreflang, and no English page links to them. One flag publishes them: `I18N_PUBLISHED = True` in `seo-tools/ia.py`, then `build_site.py` and `ia_migrate.py --write` (switcher, hreflang and sitemap alternates are already wired). Translated: body text, menus, buttons, form labels, validation and success messages, WhatsApp prefills, alt text, aria-labels, titles, descriptions, Open Graph titles and descriptions. Not translated: the JSON-LD on the 42 hand-edited pages (still English), the three legal drafts, the 404 page.
- **1.5** Photo hero on every page except the photoshoot page (kept byte-for-byte by an existing rule) and the 404 page.
- **1.6** Done through phase 5 (below).

### Phase 2, 3, 4
Unchanged from the previous report: done. Conservative choices still in force:
- The eyebrow inside each yacht H1 keeps that page's existing phrase, so no H1 text changed.
- 6 and 8 hour rates only for the four confirmed yachts; "ask us" elsewhere. Year and Builder omitted.
- The "Group size" field is built and switched off.
- The pop-up, the yacht request form and the newsletter post to the existing formsubmit.co inbox, then offer WhatsApp.
- Hero buttons on inner pages are outline because the header button is gold.
- The homepage hero is untouched, including its "Check availability" label.

### Phase 5
- **Prices:** rate card of all nine yachts (thumbnail, name, 4 / 6 / 8 hours, inclusion line, link) and "What the price includes". The existing text and FAQ stay below it. Not done: folding the long text into accordions.
- **Experiences hub:** alternating photo and text rows with the existing two sentences, a from-price, each page's own pop-up button and "Read more".
- **Experience, destination and event pages:** hero with two buttons, three recommended yachts, three-step block, FAQ, specialist band, related links. Reviews hidden.
- **Journal:** card grid with covers on the hub; articles have a 720 px column at 18 px and a share row. The nav and breadcrumbs say Journal; URLs stay `/guides`.
- **About:** principles accordion added; the three template sections hidden with `display:none` are deleted. Team and reviews render nothing until data exists.
- **Destinations and Events hubs:** 4:5 photo cards.
- **FAQ:** five numbered topic cards with counts. No capacity topic.
- **Add-ons:** three cards (jet ski $200, Jacuzzi on the Empire II, slide and water toys on the L'chaim "On request"), each opening the pop-up. Still `noindex`.
- **Book:** photo hero; the form already had the yacht select first; guests field removed.
- **Not done:** Contact form card over the hero, dock map and five FAQs; `/itineraries`; Gallery tabs. Each would be new copy or a new page and I had no confirmed text for them.

### Phase 6
Team section, reviews carousel and the short review beside the booking form are built and wired into About, the homepage and the yacht pages. They render nothing: `team.json` is empty and `reviews.json` is not verified. The trust row and the newsletter are live.

### Phase 7
Every rebuilt component and the landing-page galleries use the pipeline: AVIF and WebP with a JPEG fallback, srcset, sizes, width and height, fixed ratios (hero 16:9, cards 3:2, gallery 4:3, portrait 4:5, square 1:1), heroes eager, the rest lazy. Not converted: images inside the Webflow sections of About, Contact and Gallery. No 2400 or 2880 px derivative exists because no original is wider than 1920 px.

### Phase 8
Footer brand band added; all footer links kept. Lenis and jQuery are served locally (same integrity hash). jQuery and webflow.js are not removed. No accessibility widget, cookie bar or newsletter tool was added. `/add-ons` is still `noindex` and out of the sitemap until you confirm the add-on list. Google Fonts and Google Analytics still load from Google.

### Extra items
- **B-55:** the four titles are changed in `<title>`, `og:title` and `twitter:title` only. No generator holds those strings.
- **B-53:** the 15 pages that shared the generic WhatsApp message now name their page. The 50' Flybridge sentence is unchanged. The new fleet cards have no WhatsApp button, so there is no per-card prefill.
- **B-51:** sections A to E and G applied on exact strings; 7 visible FAQs and 7 in FAQPage; `dateModified` set to 2026-12-14 (change it to the deploy date if that differs). The brief's Flybridge inclusion line says "captain, mate, fuel, ice, floaties and cups"; the rest of the site says "fuel, ice and water". I used the brief's wording on that page only (question 9 below).

## Final checklist

| Item | Result |
|---|---|
| Guest count appears nowhere | **Pass.** 163 files in three languages. No number beside guest, passenger, people, invitados, pasajeros, personas, convidados, passageiros or pessoas; no capacity word; no Guests field, column, filter or "Based on your needs". Those words remain only in ordinary prose |
| Hero video plays in all three languages | **Pass.** `/`, `/es/home` and `/pt/home` load the same video at 768 px and wider |
| Colors, fonts and style are the existing ones | **Pass** |
| No blue or purple link | **Pass** on the sampled pages (computed color of every link) |
| Fleet, Experiences, Destinations clickable; dropdowns by hover, arrow, keyboard, touch | **Pass** (`check_ui.py`) |
| Every page in three languages, same design, switcher to the same page, lang, canonical, titles, descriptions | **Built, hidden.** 52 pages x 2 languages. hreflang and the switcher on the English pages turn on with the publish flag |
| Every page opens on a photo or video hero and uses shared sections | **Pass**, except the photoshoot page and the 404 page |
| Yachts page | **Pass** |
| Every yacht page | **Pass**, all 9, in three languages |
| Specialist button and pop-up | **Pass** in automated tests with the handler mocked |
| Every form delivers a test lead | **Not verified live.** No test lead was sent to your inbox from an unattended run. Please send one from the pop-up, a yacht page and the newsletter on a preview deploy |
| Existing WhatsApp, phone and booking links; phone bar | **Pass** |
| Team, reviews, trust, prices, inclusion lines only from supplied or existing content | **Pass** |
| Newsletter sign-up works and confirms | **Pass** with the handler mocked |
| Animations run once, off with reduced motion | **Pass** |
| Old URLs 200 or one 301; no broken links or images; sitemap | **Pass** (`seo_validate.py`: 77 pages checked, 54 sitemap URLs). Translated pages are out of the sitemap on purpose |
| Titles, descriptions, JSON-LD intact; one H1; no year in any title; none over 60 characters | **Pass** |
| Lighthouse, phone | **Pass, no drop.** Before the rebuild and now. Home: performance 60 to 68, accessibility 94 to 97, SEO 100 to 100. `/yachts`: 85 to 87, 96 to 100, 100 to 100. Yacht page: 74 to 88, 96 to 97, 100 to 100. Measured on the local server, which does not compress, so real numbers should be higher on both sides |
| Checked by eye at 1440 and 375 | Done for the ten English views, plus five Spanish and six Portuguese views |

## Still open

1. Contact page redesign, `/itineraries`, Gallery tabs, Prices text in accordions (phase 5).
2. JSON-LD on the translated copies of the 42 hand-edited pages is still English.
3. Images inside the Webflow sections of About, Contact and Gallery are not on the pipeline.
4. The photoshoot page keeps its old hero and five dashes (existing rule).
5. The old generators for destinations, events, faq, addons, legal, book, 404 and occasion pages are stale against the live HTML and no longer run by default.

## Waiting on Sebastian

**Decisions**
1. `/alquiler-de-yates-miami`, `/fiesta-en-yate-miami`, `/aluguel-de-iate-em-miami`: kept as they are, and `/es` and `/pt` still 301 to them. Recommendation: keep the three as keyword landing pages and point `/es` and `/pt` at the new translated homepages when you publish. Until you decide, the translated homepages are only at `/es/home` and `/pt/home`.
2. Approve the Spanish and Portuguese text, then the flag goes on. Nobody on the team reads Portuguese, so it needs a proofreader. The translations were machine-made in batches and checked for structure, prices, dashes and guest counts, not read line by line by a native speaker.
3. Keep the optional "Group size" form question? It is off.
4. Which email tool for the newsletter? Sign-ups arrive by email through formsubmit.co today.
5. Do you want a real lead store (CRM or a Vercel function)? "Save the lead first" today means "email it first".
6. Accessibility widget and cookie bar: not added.
7. The homepage and `/book` used to show four reviews and "5.0 on Google". They are hidden. The four texts are in `seo-tools/data/reviews.json` with `"verified": false`. If they are real Google reviews, add each reviewer's name, the rating and the count and set `verified` to true.
8. The homepage hero button still says "Check availability". Change it or leave it?
9. B-51 says the 50' Flybridge includes "captain, mate, fuel, ice, floaties and cups"; the yacht page and cards say "captain, mate, fuel, ice and water". Which list is right? I did not change the cards.
10. B-51 section 7: how the $200 jet ski add-on works (who drives, how many, how long, minimum age, where riders meet). The page states only what Florida law requires.
11. `/prices` still says jet skis "are also included on New Year's Eve charters". B-51 flags that this may no longer be true. Not changed.
12. Hero buttons on inner pages are outline because of the "never two gold buttons in one view" rule. Say so if you want them gold.

**Data**
13. 6 and 8 hour rates for the 65' Azimut L'chaim, 62' Anvera, 55' Azimut, 28' Axopar Brabus and 25' Yamaha 255XD.
14. Per yacht: are taxes and gratuity included, and the exact inclusion line. Year and builder.
15. Add-ons you offer and their prices (only the $200 jet ski is confirmed).
16. Team: names, titles, 4:5 portraits, bios, languages.
17. Which guarantees you offer beyond the six existing claims.
18. A hero photo per page. Photo gaps: the 50' Flybridge has no level side-profile or daytime running shot (10 photos); the 55' Azimut has one photo; the 50' Isabella has no level side profile (14); 85' Empire II 14; 75' Aicon 14; 62' Anvera 12 used of 52 on disk; 28' Axopar 7 used of 11; 25' Yamaha 6 used of 47, and its card photo is only 800 px wide. Only the 65' Azimut L'chaim has 16 or more. Originals wider than 1920 px are needed for 2400 and 2880 px sizes.
19. The Instagram strip uses five fleet photos linking to the profile, not live posts.
20. The experience hub rows and some homepage cards use the photos in `photos/party/`, which OWNER-TODO.md says came from Pinterest and Instagram. They predate this branch; your own photos should replace them.
