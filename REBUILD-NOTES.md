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
| `2553539` | Spanish and Portuguese yacht pages and listing, hidden (1.4, partial) |
| last | Notes, checklist, CLAUDE.md |

Screenshots (1440 px and 375 px): `~/Desktop/myc-review/rebuild-2026-12/final-*.png`. Local preview: `python3 seo-tools/devserver.py`, then http://localhost:8000.

### Phase 1
- **1.1 Single source.** No new build step was needed: the Python generators already give shared partials. Added per-language text files (`seo-tools/i18n/en.json`, `es.json`, `pt-BR.json`), data files (`seo-tools/data/rates.json`, `reviews.json`, `team.json`, `cta.json`, `yacht_copy*.json`, `hub_copy*.json`) and a photo pipeline (`seo-tools/photos.py`). Output URLs are identical.
- **1.2 Navigation.** Fleet, Experiences and Destinations are links; the arrow is its own button (`aria-expanded`, `aria-label`). Hover (120 ms), arrow, keyboard and touch all tested in `seo-tools/check_ui.py`.
- **1.3 Links.** `a { color: inherit }` plus light and dark link rules. No blue or purple link found on 13 sampled pages.
- **1.4 Languages.** Built for the rebuilt templates only: 9 yacht pages and the listing in Spanish (`/es/...`) and Portuguese (`/pt/...`), with translated copy, alt text, form labels, validation and success messages, WhatsApp prefill, titles and descriptions. **Hidden**: `noindex`, not in the sitemap, no hreflang, not linked from the English site, because the text needs your approval. One flag publishes them: `I18N_PUBLISHED = True` in `seo-tools/ia.py`, then `build_site.py` and `ia_migrate.py --write` (switcher, hreflang and links then point at the same page in each language; sitemap alternates still need wiring, see "left to do").
- **1.5 Photo hero.** One component, three sizes, on 43 pages plus the yacht pages and the listing. H1 text and intros unchanged. Best existing photo used (the one each page's share card already uses).
- **1.6** Only partly done: heroes, cards, header, footer band and pop-up are shared everywhere; the body of the landing pages still uses the older text sections.

### Phase 2
Done as specified. Deviations, all conservative:
- The eyebrow inside each yacht H1 keeps that page's existing phrase ("Luxury Yacht Charter in Miami", "Jet Boat Rental in Miami"...) so no H1 text changed. The H1 text order is unchanged in the HTML; only the visual order is new.
- 6 and 8 hour rates show for the four confirmed yachts; the other five show "6 hours: ask us".
- Spec strip shows Length, Type, Crew, Departs. Year and Builder are omitted until supplied (`rates.json` > `specs`).
- Inclusion lines are the existing confirmed ones: Flybridge "Captain, mate, fuel, ice and water included"; Isabella, Aicon, Empire II "Captain, crew, fuel, taxes and fees included"; the other five "Captain and crew included". "Gratuity and taxes included" is used nowhere.
- The optional "Group size" field is built but switched off (`show_group_size_field` in `rates.json`).
- Add-ons in the form: jet ski ($200) only, the one confirmed extra.
- The request form posts to the same formsubmit.co inbox as `/book` and `/contact` (honeypot kept), then offers WhatsApp. Previously the yacht page forms only opened WhatsApp.
- "Card payments have a 2.9% fee." is shown under the rates on yacht pages and under the fleet table.
- JSON-LD: published blocks kept verbatim; 6 and 8 hour offers added for the four confirmed yachts. The `/yachts` ItemList now lists all 9 yachts (the live one listed 8).

### Phase 3
Done. Notes:
- The pop-up, the yacht request form and the newsletter all use the existing handler (formsubmit.co). No new backend.
- Hero buttons on inner pages are outline, not gold, because the header button is gold ("never two gold buttons in one view"). "Book this yacht" and "View this yacht" are gold as the brief names them.
- The floating WhatsApp button is hidden over the homepage hero so it does not cover the phone number, and appears after 240 px of scroll.
- The wordmark beside the logo shows from 1500 px and on phones wider than 480 px; between those widths the header has no room for it next to the full button label.
- Analytics: `button_click` (name, page, language), `lead_popup_open`, `form_start`, `form_submit`, `form_error`, `filter_change`, `search`, `accordion_open`, plus the existing events.

### Phase 4
Done. Removed from the homepage: the template sections "Club, Fishing, Diving, Tours, Sailing", the "bespoke menus ... yachting concierge" line, the template amenity cards, the four testimonials, the counter strip, the "Crafting unforgettable journeys" tagline. Reviews stay hidden.

### Not done in this run (in order)
1. **1.4 for the rest of the site**: home, hubs, experiences, destinations, events, journal, prices, about, contact, book, FAQ in Spanish and Portuguese (about 44 pages x 2). The landing pages are hand-edited HTML, so each needs its body moved to a data file first. Sitemap alternates for translated pages. Homepage text file `i18n/home.es.json` / `home.pt-BR.json`.
2. **1.6 and all of phase 5**: Prices rows with 4/6/8 hours, Experiences hub alternating rows, experience and event page template, Journal wording and article template, About, Contact, Book, Destinations, FAQ topic cards, Add-ons cards, `/itineraries`, Gallery tabs.
3. **Phase 6.1 and 6.2**: team section and reviews carousel (data files exist and are empty or unverified; nothing renders).
4. **Phase 7**: the pipeline exists and is used by every rebuilt component (AVIF + WebP + JPEG, srcset, sizes, width and height, fixed ratios). Not yet applied to the older landing page images. No 2400 or 2880 px derivative exists because no original is wider than 1920 px.
5. **Phase 8**: footer brand band, jQuery still loaded from the Webflow CDN (not removed, as instructed), `/add-ons` still `noindex` and out of the sitemap.
6. The photoshoot page (`/experiences/yacht-photoshoot-miami`) keeps its old hero and five dashes: an existing project rule keeps that page byte-for-byte apart from header and footer.
7. Old generators `build_site.py` (destinations, events, faq, addons, legal, book, 404, occasions) are stale against the live HTML. They no longer run by default.

## Final checklist

| Item | Result |
|---|---|
| Guest count appears nowhere | **Pass.** 79 pages scanned in three languages. No number next to guest, passenger, people, invitados, pasajeros, personas, convidados, passageiros, pessoas; no "capacity" word; no Guests field, column, filter or "Based on your needs". The words "guests" and "invitados" remain in ordinary prose ("guests may bring alcohol") |
| Hero video plays in all three languages | **Partial.** English homepage: video loads at 768 px and wider, untouched. There is no Spanish or Portuguese homepage yet |
| Colors, fonts, style are the existing ones | **Pass.** Only existing tokens and the three existing font families |
| No blue or purple link | **Pass** on 13 sampled pages (computed color of every link) |
| Fleet, Experiences, Destinations clickable; dropdowns by hover, arrow, keyboard, touch | **Pass** (`check_ui.py`) |
| Every page in three languages | **Not done.** 10 of 54 pages, hidden |
| Every page opens on a photo or video hero and uses shared sections | **Hero: pass** except the photoshoot page and the 404 page. **Shared sections: partial** |
| Yachts page | **Pass**, filters work from the URL (`/yachts?size=large&sort=price-asc`) |
| Every yacht page | **Pass**, all 9 |
| Specialist button in the header on every page and size, opens the pop-up; lead, success, focus trap, Escape | **Pass** in automated tests with the handler mocked |
| Every form delivers a test lead to where leads arrive today | **Not verified live.** I did not send test leads to your inbox from an unattended run. Requests go to the same formsubmit.co address as before. Please send one from the pop-up, one from a yacht page and one newsletter sign-up after deploy to a preview |
| Existing WhatsApp, phone and booking links, phone bar | **Pass.** Crawl finds no broken link; the phone bar is unchanged except on yacht pages, where the main button is now "Book this yacht" with the phone icon beside it |
| Team, reviews, trust, prices, inclusion lines only from supplied or existing content | **Pass** |
| Newsletter sign-up works and confirms | **Pass** with the handler mocked; live delivery not verified |
| Animations run once, off with reduced motion | **Pass** |
| Old URLs 200 or one 301; no broken links or images; sitemap lists every page in every language | **Pass** for URLs and links (`seo_validate.py`: 59 pages, 54 sitemap URLs, all checks passed). Translated pages are not in the sitemap on purpose |
| Titles, descriptions, JSON-LD intact; one H1 | **Pass** |
| Lighthouse before and after | **Not run.** Lighthouse is not installed here. Yacht heroes are preloaded AVIF, later card photos load on demand, Lenis is local |
| Checked by eye at 1440 and 375 | Done for the ten views listed, English, plus one Spanish yacht page and the Portuguese listing |

## Waiting on Sebastian

**Decisions**
1. `/alquiler-de-yates-miami`, `/fiesta-en-yate-miami`, `/aluguel-de-iate-em-miami`: kept as they are. `/es` and `/pt` already 301 to the two landing pages. Recommendation once the full translations exist: keep the three URLs live as keyword landing pages and make `/es` and `/pt` the translated homepages. Your call.
2. Approve the Spanish and Portuguese text (start with `/es/yachts/50-flybridge` and `/pt/yachts`), then I flip `I18N_PUBLISHED`. Nobody on the team reads Portuguese, so someone should proofread it.
3. Keep the optional "Group size" form question? It is off.
4. Which email tool for the newsletter? Sign-ups currently arrive by email through formsubmit.co.
5. Is a real lead store wanted (CRM or a Vercel function)? "Save the lead first" today means "email it first".
6. Accessibility widget and cookie bar: not added.
7. The homepage and `/book` showed four reviews and "5.0 on Google" from `chrome.py`. They are now hidden. The same four texts are in `seo-tools/data/reviews.json` with `"verified": false`. If they are real Google reviews, add each reviewer's name, the rating and the count, set `verified` to true and the section returns.
8. The homepage hero button still says "Check availability" (you asked that the hero stay exactly as it is). Change it to "Find my yacht" or leave it?

**Data**
9. 6 and 8 hour rates for the 65' Azimut L'chaim, 62' Anvera, 55' Azimut, 28' Axopar Brabus and 25' Yamaha 255XD.
10. Per yacht: are taxes and gratuity included, and the exact inclusion line. Year and builder.
11. Add-ons you offer and their prices (only the $200 jet ski is confirmed).
12. Team: names, titles, 4:5 portraits, bios, languages.
13. Which guarantees you offer beyond the six existing claims.
14. A hero photo per page. Photo gaps: the 50' Flybridge has no level side-profile or daytime running shot (10 photos); the 55' Azimut has one photo; the 50' Isabella has no level side profile (14); 85' Empire II 14; 75' Aicon 14; 62' Anvera 12 used of 52 on disk; 28' Axopar 7 used of 11; 25' Yamaha 6 used of 47, and its card photo is only 800 px wide. Only the 65' Azimut L'chaim has 16 or more. Originals wider than 1920 px are needed for 2400 and 2880 px derivatives.
15. The Instagram strip uses five fleet photos linking to the profile, not live posts.
