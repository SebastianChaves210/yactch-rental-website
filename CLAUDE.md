# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Miami Yacht Collective** — A static yacht rental lead-generation website for Miami.
- **Domain**: `https://miamiyachtcollective.com`
- **Goal**: Convert visitors into booking leads via Call or WhatsApp. No backend, no forms, no payment processing.
- **Origin**: Migrated from a Webflow "YachtLux" template. Domain registered 2026-03-04.
- **Deploy**: Vercel project `yactch-rental-website` builds from `main` of `github.com/SebastianChaves210/yactch-rental-website` (local remote `deploy`). Work on `design-overhaul`, then `git push deploy design-overhaul:main`. The `origin` remote is stale.
- **Stack**: Pure HTML/CSS/JS — no build tools, no frameworks. The `package.json` and `app/` directory contain an unused Next.js setup; the live site is the root HTML files served statically.

## Dev Server

```bash
python3 seo-tools/devserver.py        # http://localhost:8000 — behaves like Vercel (cleanUrls, trailingSlash:false, vercel.json redirects, 404.html)
```

`python3 -m http.server` no longer works for this site: pages are served at clean URLs (`/yachts/50-isabella` → `yachts/50-isabella.html`) and the old URLs rely on `vercel.json` redirects. Acceptance checks: `python3 seo_validate.py --base http://localhost:8000` and `python3 -I seo-tools/check_ui.py`.

## Architecture

### Two Layers (only the static layer is live)

1. **Static HTML** — The actual production site. Pages live at the root (`index.html`, `about.html`, `prices.html`, `book.html`, `faq.html`…) and in section folders (`yachts/`, `experiences/`, `destinations/`, `events/`, `guides/`, each with an `index.html` hub). `vercel.json` has `cleanUrls: true` + `trailingSlash: false`, so `yachts/50-isabella.html` is served at `/yachts/50-isabella` and every asset path is root-absolute (`/css/…`, `/photos/…`). Each page still carries the booking modal inline; the header, footer and sticky bar are rendered by `seo-tools/chrome.py`.
2. **Next.js app (`app/`, `public/`)** — A dormant experiment. Untracked, not deployed. Ignore unless explicitly asked.

### Asset Locations

Production serves the committed root-level directories. The untracked `public/` copy is not live.

- `css/` — Webflow stylesheets plus `myc-theme.css`, the override layer loaded last on every page
- `js/` — `webflow.js` (Webflow runtime), `tracking.js` (GA4 event tracking)
- `images/` — Template images (backgrounds, icons) in `.avif`/`.svg`. Template stock; no longer shown on the homepage, About or Gallery (replaced 2026-10-04)
- `photos/site/` — Fleet photos cropped to the exact pixel size of the template slots they replaced (homepage about/marquee/testimonial/overview images, About images, and `hero-bay.webp` behind the About and Gallery heroes via `myc-theme.css`)
- `photos/<boat>/` — Real fleet photos. Each photo used on a card or landing page also has a `<name>-800.webp` copy (800px wide); `index.html`, `yacht.html`, the guides and the landing pages point at those, the boat detail galleries use the full-size originals
- `videos/` — Hero and section background videos. Not present in the local working tree by default (`git checkout -- videos/<file>` to restore one)
- `vercel.json` — security headers, 7-day cache for `photos/`, `images/`, `videos/`, `cleanUrls`/`trailingSlash` and 124 `statusCode: 301` redirects (every old `.html` URL and old slug → its final URL, no chains). It is **generated** by `python3 seo-tools/ia_migrate.py --write` from the `PAGES` map in `seo-tools/ia.py`; add a page there, never by hand

### Performance rules

- New photos: resize before committing (Pillow is installed; max 1920px for originals) and generate the `-800.webp` copy for any card or content use.
- Images on `index.html` and `yacht.html` carry `width`/`height` attributes and rely on `:where(img[width][height]) { height: auto; }` in `myc-theme.css`. Do not long-cache `css/` or `js/`: stale CSS with new HTML stretches those images.
- The homepage hero video is injected by an inline script only at 768px and wider. Phones get `videos/Yacht-poster-00001.webp` (the `.jpg` original is kept in git).
- Google Fonts load non-blocking on every page (`rel="preload" as="style"` + `onload` swap, with a `<noscript>` fallback). Keep that pattern on new pages.
- The header logo is `images/main-boat-logo-420.webp` (420px, 20 KB); the 512px PNG stays for schema and is the source art for the icons and share cards.
- Local checks: `python3 -m http.server` plus a browser will serve cached CSS. Force a reload before trusting a layout check.

### Information architecture (2026-10-28)

- **URL map and data:** `seo-tools/ia.py` — `PAGES` (old slug → final URL, file, section, language), `FLEET` (length, price, photos, amenities, occasions, similar yachts), `DESCRIPTIONS` (every meta description, ≤155 chars), `WA` (per-page WhatsApp prefill), `rewrite_links()` (old hrefs/assets → final form).
- **Chrome:** `seo-tools/chrome.py` renders the skip link, header (redesigned 2026-12-14: Fleet/Experiences/Destinations dropdowns, Prices, Journal; About and Contact only in the mobile menu and footer; EN ES PT switcher and a solid gold "Book a yacht" → page-specific WhatsApp link; no call icon; transparent over the homepage hero until scrolled past it), the homepage hero (`home_hero()`, strings in `T`, re-rendered between the `myc-home-hero` markers by `ia_migrate.patch_index`; the Google review count goes in `T[lang]["rating_l"]` once verified), footer (brand/NAP, Fleet, Experiences & Destinations, Company, legal + language + Instagram bottom bar), sticky mobile bar, booking modal, fleet cards and the document shell. ES/PT labels live in its `T` dict. Behaviour is in `js/myc-site.js` (dropdowns with hover/keyboard/touch, full-screen mobile menu, lightbox, WhatsApp booking forms, fleet filters); styles are section 20 of `css/myc-theme.css`, maintained in `seo-tools/ia_block.css` and re-applied by `ia_migrate.py`.
- **Generated pages:** `python3 seo-tools/build_site.py [yachts|fleet|destinations|events|faq|addons|legal|book|404]` rebuilds the 8 yacht pages (copy from `seo-tools/fleet_content.json` + `FLEET`), `/yachts`, `/destinations`, `/events`, `/faq`, `/add-ons`, the three legal drafts, `/book` and `404.html`. Edit the data, not the HTML.
- **Migrated pages:** everything else (home, about, contact, gallery, the landing pages, guides, ES/PT) was transformed in place by `seo-tools/ia_migrate.py`. Re-running `ia_migrate.py --write` is idempotent: it refreshes the header/footer/sticky/modal on every migrated page, re-applies the per-page patches, regenerates `vercel.json`, `robots.txt`, `llms.txt`, `sitemap.xml` and the theme CSS block. Run it after any change to `chrome.py`, `ia.py` or `ia_block.css`, then `build_site.py` for the generated pages.
- **Adding a page:** add it to `PAGES` in `ia.py` (+ `DESCRIPTIONS`, `WA`, a `make_og.py` card keyed by the page basename), build or write it at its final path, run `ia_migrate.py --write`, then `seo_validate.py`.
- **Yacht template facts:** only the 4 hour price is shown. Every listed rate is for a 4 hour private charter. A 2 hour or 3 hour trip is not the same price on any boat (owner, 2026-12-08). Do not publish a price for 2, 3, 6, or 8 hours, and do not say shorter trips are available or unavailable. Where a rate note used to claim the same price, the line is "Want more than 4 hours? Contact us and we will set it up." with Contact us linking to /contact. Guests stay "Based on your needs", builder/model/cabins are omitted, and the fallback form composes a WhatsApp message. Each remaining gap is an owner TODO (see OWNER-TODO.md). Do not fill them in without the owner.
- **Card refresh:** `ia_migrate.py --write` re-renders every `<div class="myc-cards">` block on migrated pages from `chrome.card()` (the boats are read from the card links), so a label, price or photo change in `chrome.py`/`ia.py` propagates to the landing pages too. Its `WEBFLOW_SYNC_RE` also adds `defer` to jQuery/webflow.js on the pages that still carry them.
- `seo-tools/sitewide.py` is retired. `generate_pages.py` writes legacy-format pages from `seo-tools/landing-legacy-template.html` and must be followed by `ia_migrate.py --write`.

### Icons and link previews (2026-10-19)

- **Icons:** gold yacht mark on midnight navy. `seo-tools/make_icons.py` builds `favicon.ico`, `favicon-16x16.png`, `favicon-32x32.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png` and overwrites the old Webflow `images/favicon.png` / `images/webclip.png` with the same art. `site.webmanifest` lists the 192/512 icons
- **Share cards:** every page's `og:image`/`twitter:image` points at a branded 1200x630 card in `photos/og/<page>.jpg` (navy panel, gold kicker, Cormorant headline, facts line, wordmark). Built by `seo-tools/make_og.py` from its `PAGES` map (photo, kicker, headline, facts); fonts are in `seo-tools/fonts/`. Keep cards under ~250 KB (WhatsApp drops larger thumbnails) and landscape (portrait and AVIF previews break). Facts on the cards repeat prices: include `photos/og/` in a reprice
- **Head tags:** `seo-tools/head_polish.py` (idempotent) applies the icon block, manifest, `theme-color`, the card URL, `og:image:width/height/alt`, `twitter:image:alt` and `og:locale` to every page. Cards are keyed by the page **basename** (`yachts/50-isabella.html` → `photos/og/50-isabella.jpg`, `yachts/index.html` → `yachts.jpg`). A new page needs a `PAGES` entry in `make_og.py`, then run `make_og.py <slug>` and `head_polish.py`. The `pay/` pages keep their Stripe crops (`photos/stripe/*-og.jpg`); their head comes from `stripe-payment-links/build-pay-pages.mjs`, which carries the same icon block

### Key Pattern: Booking Modal

Every page must include the booking modal markup and JS inline. It's not in an external file — it's copy-pasted into each HTML page's `<head>` (styles) and `<body>` (markup + script).

- In-page CTA buttons use the `data-modal` attribute to trigger the modal; since 2026-10-28 their `href` is the page's WhatsApp URL (no-JS fallback, never `#`). The header "Book a yacht", the homepage hero "Check availability" and the booking widgets go straight to WhatsApp; all `tel:` links use the `+1` form (`tel:+17876645040`)
- Modal offers: Call (787) 664-5040 or WhatsApp (wa.me/17876645040); the modal markup is rendered by `chrome.modal()` and refreshed by `ia_migrate.py`
- `js/tracking.js` tracks `modal_open`, `call_click`, `whatsapp_click` via GA4 with a `cta_location` param (`modal`, `sticky`, `header`, `footer`, `widget`, `card`, `inline`); `[data-modal]` links are excluded from `whatsapp_click`
- **Sticky mobile bar:** rendered by `chrome.sticky()` on every page (Call + WhatsApp; on yacht pages "from $X · 4h · Check availability"), shown only under 768px; labels translated on the Spanish and Portuguese pages
- **CTA label:** every "Book now" button/link label became "Check availability" on 2026-11-04 (`T["book_now"]` in `chrome.py`, the homepage card buttons; ES "Ver disponibilidad", PT "Ver disponibilidade"). The header keeps "Book a Yacht" and the widgets "Book on WhatsApp"
- **Prefilled WhatsApp text:** every `wa.me/17876645040` link carries `?text=` with a page-specific message. The map is `WA` in `seo-tools/ia.py` (+ `seo-tools/wa_new_pages.json`); new pages need an entry

### SEO Validation

`python3 seo_validate.py --base http://localhost:8000` (dev server running) is the acceptance suite: one H1, unique title ≤60 and description ≤155, self canonical, OG/Twitter, lang, JSON-LD validity and BreadcrumbList, alt text, final-URL-only internal links, heading order, phone numbers, competitor names, crawl + orphan check, sitemap hygiene, and (with `--base`) every old sitemap URL = 200 or exactly one 301. `python3 -I seo-tools/check_ui.py` covers keyboard/touch behaviour of the header, mobile menu, lightbox and booking widget. `seo-reference.json` is stale and unused. See `SEO-NOTES.md` for the running log.

## Rebuild 2026-12 (branch `rebuild/master-2026-12`, see REBUILD-NOTES.md)

These supersede older lines in this file where they conflict.

- **Owner facts, 2026-12-13:** 4 / 6 / 8 hour rates are published for the 50' Flybridge ($1,000 / $1,700 / $2,400), 50' Isabella ($1,500 / $2,200 / $2,900), 75' Aicon ($3,500 / $4,900 / $6,000) and 85' Empire II ($5,000 / $7,000 / $9,000); every other yacht shows "ask us" for 6 and 8 hours. Jet skis are $200. Card payments have a 2.9% fee. All rates live in `seo-tools/data/rates.json`; never type a rate anywhere else.
- **Guests:** no guest count, Guests field, column, filter or "Based on your needs" row anywhere, in any language. The optional "Group size" form field is off (`show_group_size_field`).
- **Copy rules:** no em or en dashes, no arrows typed as characters, no year in titles, "Check availability" is retired outside the homepage hero.
- **Reviews:** nothing renders, and no "X on Google" rating, unless `seo-tools/data/reviews.json` has `"verified": true`. Never write or edit a review.
- **Shared code:** design system and components in `seo-tools/ds_block.css` (minified into `css/myc-theme.css` after `ia_block.css`); partials in `seo-tools/chrome.py` (`photo_hero`, `ycard`, `lead_popup`, `floating_wa`, `specialist_band`, `trust_row`, `newsletter`); yacht page and `/yachts` in `seo-tools/yacht_tpl.py`; homepage below the hero in `seo-tools/home_tpl.py`; photo derivatives in `seo-tools/photos.py` (written to `photos/d/`); interface text in `seo-tools/i18n/<lang>.json`.
- **Build:** `python3 seo-tools/build_site.py` now builds only the yacht pages, `/yachts` and the hidden `/es` and `/pt` copies. The other generated pages (faq, add-ons, hubs, legal, book, 404, occasion pages) carry hand edits and are only chrome-refreshed by `ia_migrate.py --write`; do not rebuild them without reconciling the live HTML first. Yacht copy lives in `seo-tools/data/yacht_copy.json`.
- **Languages:** `ia.I18N_PUBLISHED = False` keeps `/es/...` and `/pt/...` noindex and unlinked until the owner approves the text. Yacht pages and `/yachts` are translated from `seo-tools/data/*_copy.<lang>.json`; every other page from the English HTML plus the segment dictionaries `seo-tools/i18n/pages.<lang>.json` (`seo-tools/i18n_pages.py`): after editing English copy, run `python3 seo-tools/i18n_pages.py extract`, translate the new segments, then `build_site.py i18n`.
- **Phase 5 transforms:** `seo-tools/phase5.py` (rate card, experience rows, steps, journal grid, topic cards, add-on cards, principles, gallery pictures) runs inside `ia_migrate.py --write`. The rebuilt templates skip the Webflow stylesheets (`lean=True` in `chrome.shell`).
- **Serving:** `cleanUrls` is off; every URL is a generated rewrite in `vercel.json`. Run `ia_migrate.py --write` after adding a page.
- **Forms:** the lead pop-up, yacht request form and newsletter post to the existing formsubmit.co handler (`LEAD_ENDPOINT` in `js/myc-site.js`) with the `company` honeypot, then offer WhatsApp.

## Post-trip review page (2026-12-14, see REVIEW-PAGE-NOTES.md)

- `/review` → `review.html`: standalone page customers open from a text message to draft and post a Google review. Deliberately outside the site system: not in `PAGES`, not in the sitemap, `noindex, nofollow`, no header/footer/modal chrome (only the logo, plus Call and WhatsApp links in its footer), its own inline CSS with the site tokens copied by value, and excluded from `seo_validate.py`. `ia_migrate.py` only writes its rewrite and `.html` redirect.
- All copy and the phrase bank live in `js/myc-review-strings.js`; logic and the URL parameter contract (`name`, `boat`, `trip`, `captain`) in `js/myc-review.js`. The boat slug → name JSON inside `review.html` is generated from `FLEET`: run `python3 seo-tools/build_review.py` after a fleet change.
- After editing a phrase run `node seo-tools/test_review_engine.js`. Drafts may only mention what the customer tapped, never a price, a headcount, a discount or a reward, and never a dash.
- GA4 on this page is sent without the query string (the link carries the customer's first name). Do not add the Vercel insights script or any other tracker here.

## Pages

| Page | URL → file | Notes |
|------|------|-------|
| Post-trip review | `/review` → `review.html` | Standalone, `noindex`, not in the sitemap. See the section above |
| Homepage | `/` → `index.html` | Hero video (poster only on phones), fleet grid, FAQ, CTA. The H1 holds a `.myc-h1-kicker` span plus the headline. Keeps jQuery/webflow.js for its interactions |
| Fleet hub | `/yachts` → `yachts/index.html` | Generated (`build_site.py fleet`): filterable cards (size, budget, feature), at-a-glance table, how to choose, FAQ, ItemList schema |
| Yacht detail pages | `/yachts/85-empire`, `/yachts/75-aicon`, `/yachts/65-azimut-lchaim`, `/yachts/62-anvera`, `/yachts/55-azimut`, `/yachts/50-isabella`, `/yachts/28-axopar-brabus`, `/yachts/25-yamaha-255xd` → `yachts/<slug>.html` | 8 boats, generated (`build_site.py yachts`) from `FLEET` + `fleet_content.json`: stat strip, lightbox gallery, pricing tiers, specs `<dl>`, included + amenities (from the photos only), sample itinerary, occasion chips, FAQ, WhatsApp booking widget, similar yachts, sticky price bar. The 90' Acgua Alberti was removed 2026-10-04; its URLs redirect to the Deep Blue. The 48' Isabella and 46' Maxum were merged into the 50' Isabella 2026-11-30 (no jet ski included; jet skis are $150 extra); their page and `/pay` URLs redirect to it. Fleet count "8"/"eight" sitewide, top price $5,000 |
| Experiences hub | `/experiences` → `experiences/index.html` | Migrated `services.html`: one card per occasion page, recommended yachts, destinations + events links, guides, FAQ |
| Experience pages | `/experiences/<slug>` for birthday, bachelorette, bachelor, quinceañera, yacht-party, party-boat-rental, proposal, wedding, private-sunset-cruise, corporate, family, yacht-photoshoot, yacht-charter-before-cruise | Migrated landing pages (keyword slugs kept). Each has a recommended-yachts card block after its boat table and a `.myc-related` block with ≥2 experiences + 1 guide. Prices repeat here: update on a reprice |
| Destinations | `/destinations` (generated hub) + `/destinations/<slug>` for sandbar-yacht-charter-miami, star-island-boat-tour-miami, yacht-rental-miami-beach, south-beach-yacht-rental, yacht-rental-brickell | Location pages describe the Miami River dock only — never claim pickup elsewhere |
| Events | `/events` (generated hub) + `/events/<slug>` for art-basel, new-years-eve, spring-break, miami-grand-prix | Dates in copy, fact tiles and FAQ (Art Basel Dec 4-6 2026; Ultra Mar 26-28 2027 / Music Week Mar 22-28 2027; Grand Prix "early May") need a yearly refresh |
| Guides | `/guides` → `guides/index.html` + `/guides/<slug>` for the four guides | Article + FAQPage schema; each links ≥2 yachts and ≥2 experiences |
| Prices | `/prices` → `prices.html` | Migrated `miami-yacht-rental-prices.html` |
| Boat rentals | `/boat-rental-miami` | Head-term landing page kept at the root |
| Book | `/book` → `book.html` | Generated: yacht/date/guests/duration → WhatsApp, call, how booking works, form fallback |
| FAQ | `/faq` → `faq.html` | Generated hub of the existing FAQ answers, grouped, FAQPage schema |
| Add-ons | `/add-ons` → `add-ons.html` | Generated, `noindex` until the owner confirms the add-on list |
| Legal drafts | `/privacy-policy`, `/terms`, `/cancellation-policy` | Generated templates marked "DRAFT – owner to review", `noindex`, not in the sitemap |
| About, Contact, Gallery | `/about`, `/contact`, `/gallery` | Migrated Webflow pages (keep jQuery/webflow.js). About has a "How booking works" block and a team/story placeholder |
| Spanish / Portuguese | `/alquiler-de-yates-miami`, `/fiesta-en-yate-miami` (es), `/aluguel-de-iate-em-miami` (pt-BR) | Kept at their keyword slugs; chrome rendered in their language; hreflang pairs only where a true translation exists |
| Error pages | `404.html` (generated, links to `/yachts`, `/experiences`, `/contact`), `401.html` (untouched template page) | Share card `photos/og/404.jpg` |
| Template artifacts | `detail_*.html`, `search.html`, `logo-preview.html`, `utility/` | Robots-blocked and 301-redirected in both spellings; left untouched |
| Blog | Removed 2026-08-10 | Old `/blog` URLs redirect to the guides |

## Do NOT

- Add npm, webpack, or any build step
- Move or rename a page without updating `PAGES` in `seo-tools/ia.py` and re-running `ia_migrate.py --write` (every old URL must keep a single 301 to a 200; no redirect chains)
- Link to a `.html` URL, a trailing-slash URL or a relative asset path anywhere: internal links use the final clean URL and assets are root-absolute (`seo_validate.py` fails otherwise)
- Change any `<title>`, `<meta description>`, heading text (`h1`/`h2`/`h3`), image `alt` text, image `src` paths, or internal link `href` values without explicit instruction (2026-07-08: titles/metas/schema were deliberately optimized in an owner-requested SEO pass; 2026-10-28: descriptions were shortened to ≤155 chars and live in `DESCRIPTIONS` — see SEO-NOTES.md before "fixing" them back)
- Break the booking modal flow (Call + WhatsApp must remain on every page)
- Replace existing `.avif` or image references with different paths
- Edit `sitemap.xml`, `vercel.json` redirects, `robots.txt` or the header/footer HTML by hand: they are generated by `seo-tools/ia_migrate.py --write` (sitemap = final 200 URLs only, no `noindex` pages, `xhtml:link` hreflang for the en/es/pt-BR clusters)
- State unverified amenities or policies in copy (BYOB, fuel, catering, towels, gratuity, cancellation, pickup anywhere but the dock, trips to Haulover) — owner-confirmed facts are: captain and crew included, Miami River departure at 668 NW N River Dr, per-yacht prices, 24/7 call/WhatsApp booking, and service in Spanish and English (confirmed 2026-10-04). Confirmed 2026-10-16: every charter is 4 hours (do not say a shorter trip is available or unavailable; see the 2026-12-08 correction), prices are identical on holidays and event weeks (NYE, Art Basel, Ultra, F1), nobody on the team speaks Portuguese (the Portuguese page says service is in English and Spanish), commercial photo and video shoots are allowed, children are welcome and children's life jackets are on board, and wedding ceremonies may be held on board. Confirmed 2026-11-30: jet skis are $150 extra (never included), and on the 50' Isabella there is ice on board and guests may bring alcohol. Confirmed 2026-12-03, for the 50' Isabella, the 75' Aicon and the 85' Empire II only: the 4 hour rate includes captain, crew, fuel, taxes and fees. Corrected 2026-12-08: a 2 hour or 3 hour trip is not the same price as a 4 hour charter, on any boat, and no other length has a published price. Occasion pages publish only these three offers. Haulover sandbar is a destination page at /destinations/haulover-sandbar-boat-party-miami; boarding is still the Miami River dock, never a pickup at Haulover. Still unconfirmed: whether the captain narrates the Star Island route (the page says "happy to point things out", not "guided tour")
- Invent boat specs (make, model, year, cabins, engines) — the owner has not supplied them; "On board" copy describes only what the photos show
- Let a `<title>` run past 60 characters (trimmed sitewide 2026-10-04)
- State a NUMERIC guest / passenger capacity anywhere (2026-07-09: owner had ALL "up to 13 guests"/"Max 13"/guest-count copy, the "Guests" table column, capacity fact tiles, "Max Guests" schema, and the guest-count FAQ removed sitewide — do not reintroduce numeric headcount in copy, schema, tables, or alt text. 2026-08-10: the sanctioned replacement is the "Guests: Based on your needs" spec row now on all 10 yacht pages — keep that line, never swap a number back in)
- `git add -A` — the working tree carries intentional uncommitted deletions (assets moved to untracked `public/` for a dormant Next.js experiment); stage files explicitly
- Add payment forms, login, or backend functionality

## Repricing checklist

Prices appear in: `FLEET` in `seo-tools/ia.py` (drives the header dropdown, footer, cards, yacht pages, hubs and `/book`), `seo-tools/fleet_content.json` (yacht copy, FAQ, titles), `DESCRIPTIONS` in `ia.py`, `index.html`, `prices.html`, every experience/destination/event page (tables and FAQ), the guides that quote "from $1,500", `experiences/index.html`, `contact.html`, `about.html`, `faq.html`, `llms.txt`, the share cards (`make_og.py` facts) and `stripe-payment-links/catalog.json`. After editing the data run `build_site.py` and `ia_migrate.py --write`, then grep for the old figure before calling a reprice done.

## Image Path Gotcha

Production runs on case-sensitive Linux. File names must be lowercase and URL-safe. Past bugs were caused by case mismatches between HTML `src` attributes and actual filenames on disk (macOS is case-insensitive, Linux is not).

## Social

- Instagram: `https://www.instagram.com/miamiyachtcollective/`
