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

## Decisions taken for you (most conservative option each time)

See the running list at the end of this file ("Waiting on Sebastian").
