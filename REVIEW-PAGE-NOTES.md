# /review page notes

Branch `review/post-trip-page`. Written 2026-12-14. Nothing was pushed or merged.

## Read this first: it has not been run yet

The session that built this page was not allowed to run Python, Node or a browser, so **nothing here has been executed**. The code was checked by reading it line by line, not by running it. Before this goes live, someone needs to do the checks below. They take about ten minutes.

```bash
node seo-tools/test_review_engine.js          # phrase bank + draft engine rules. Must end with "All checks passed."
python3 seo-tools/build_review.py             # should print "boat map already current"
python3 seo-tools/make_og.py review           # builds photos/og/review.jpg (the text message preview card)
python3 seo-tools/head_polish.py              # points review.html at that new card
python3 seo-tools/ia_migrate.py --write       # vercel.json should come out unchanged for /review (see "By hand" below)
python3 seo-tools/devserver.py                # then open the URLs under "What to look at"
python3 seo_validate.py --base http://localhost:8000
```

Not done, and still owed:

- No browser test at 375, 390, 414 or 1440 wide.
- No Lighthouse run. The page was built to score 95+ (details under Performance) but the score is unmeasured.
- No test on a real iPhone or Android phone, or from inside a text message. The copy button is the part most worth trying on a real phone.
- The share card `photos/og/review.jpg` does not exist yet. Until `make_og.py review` and `head_polish.py` are run, the link preview uses the existing About card, which is safe to ship.

### What to look at

- `http://localhost:8000/review` (neutral greeting, nothing preselected)
- `http://localhost:8000/review?name=Maria&boat=50-flybridge&trip=sunset&captain=Leo`
- `http://localhost:8000/review?name=%3Cscript%3Ealert(1)%3C/script%3E&boat=nope&trip=%%%&captain=` (must load normally, no alert)

On each: tap chips, type in "Anything else?", tap "Try another version" several times, tap "Copy" and paste somewhere, tap "Post on Google" and paste into the Google box. Turn on "Reduce Motion" once and confirm nothing animates.

### By hand

Two generated things were written by hand because the generators could not be run. Both match what the generator produces, so re-running it should change nothing:

- `vercel.json`: the `/review` rewrite and the `/review.html` 301. `ia_migrate.py` now emits both (one line added to `write_vercel`).
- The boat name JSON inside `review.html` (`build_review.py` output).

If either command produces a diff for those lines, trust the generator and commit its output.

## What was built

One page at `/review` (`review.html`), for a customer opening a text message right after a trip.

1. **Welcome.** Logo linking home, the 85' Empire II skyline photo behind it with a very slow drift, and "Thank you for sailing with us, Maria." (or without the name).
2. **"What did you love most?"** Ten chips, any number: the sunset, the captain and crew, the skyline views, the sandbar, swimming, the music, the boat itself, celebrating with friends, easy booking, the jet skis. Plus an optional "Anything else?" field.
3. **Draft.** Appears as soon as one chip is tapped, in an editable box, with "Feel free to edit it so it sounds like you."
4. **Copy** and **Try another version** under the draft.
5. **Post on Google.** Copies the current text, then opens `https://g.page/r/CU-KKQL5ef4MEBM/review` in a new tab. Hint: "Paste your review and tap Post." On phones this button stays pinned to the bottom of the screen.
6. "Your review is posted by you, in your own words. We never post for you."

Files:

| File | What it is |
|------|------------|
| `review.html` | The page, with its CSS inline (one less download on cellular) |
| `js/myc-review-strings.js` | **All copy**: interface text, chip labels and the phrase bank. Add `es` / `pt-BR` blocks here later |
| `js/myc-review.js` | URL parameters, sanitizing, the draft engine, the interface |
| `seo-tools/build_review.py` | Refreshes the boat slug to name map in `review.html` from `FLEET` |
| `seo-tools/test_review_engine.js` | Checks every phrase and 6,000 generated drafts against the writing rules |
| `seo-tools/ia_migrate.py`, `vercel.json` | Serve `/review` |
| `seo-tools/make_og.py` | Share card entry for the text message preview |
| `seo_validate.py` | Skips `review.html` (standalone page, no site chrome by design) |

### How the drafts work

No AI, no server, no keys. The engine picks a tone (excited or relaxed) and a length, then assembles sentences from the bank:

- short: 1 to 2 sentences. medium: 2 to 3. long: 3 to 5. The customer's own sentence, if they typed one, is added on top.
- "Try another version" steps through tone and length in turn, so the next draft is visibly different, and cross-fades the text.
- A draft only uses general openers and closers plus lines that belong to the tapped chips. The captain's name appears only if the captain chip is tapped, the boat's name only if the boat chip is tapped. The customer's name is never put in the draft.
- "Miami Yacht Collective" appears at most once. Two sentences never lean on the same word ("amazing" twice, two "favorite parts").
- At most one emoji, on about one excited draft in five. Never on relaxed drafts.
- Every draft shown is remembered for the visit and in the phone's storage (`myc_review_seen_v1`, short hashes only, no text), so the same text does not come back.
- Variety: 32 openers, 28 closers, 14 lines per chip (more with a captain or boat name) and 3 list wordings per chip. Two chips alone give tens of thousands of combinations. The test script prints the real count of distinct drafts once it is run.

If the customer has edited the draft and then changes a chip, their text is left alone and a line says "Your picks changed. Tap Try another version to refresh the draft."

## URL parameters

All optional. Any of them can be missing or broken and the page still loads in its neutral form. Encode values with `encodeURIComponent`.

```
/review?name=Maria&boat=50-flybridge&trip=sunset&captain=Leo
```

| Parameter | Effect | Rules |
|-----------|--------|-------|
| `name` | Greeting only: "Thank you for sailing with us, Maria." | Letters, spaces, hyphen, apostrophe, period. 24 characters max. Never in the draft, never stored, never sent to analytics |
| `boat` | Preselects the boat chip, labels it "The 50' Flybridge", lets the draft name the boat | A yacht page slug: `50-flybridge`, `85-empire`, `75-aicon`, `65-azimut-lchaim`, `62-anvera`, `55-azimut`, `50-isabella`, `28-axopar-brabus`, `25-yamaha-255xd`. Unknown slugs are ignored |
| `trip` | Preselects chips | Chip ids, comma separated: `sunset`, `captain`, `skyline`, `sandbar`, `swimming`, `music`, `boat`, `friends`, `booking`, `jetskis`. Also understood: `sunset-cruise`, `haulover`, `swim`, `party`, `bachelorette`, `bachelor`, `celebration`, `sightseeing`, `tour`, `jetski` |
| `captain` | The captain chip reads "Captain Leo and the crew" and the draft may say "Captain Leo". Does not preselect anything | Same rules as `name` |
| `lang` | Reserved for `es` / `pt-BR` | Does nothing until those blocks exist in the strings file |

Every value is stripped to the allowed characters, cut to length and inserted as plain text only. The full contract is also in the comment block at the top of `js/myc-review.js`.

`birthday` is deliberately not mapped to "celebrating with friends", because a birthday is not always with friends. The bot can send `trip=friends` when it was.

## Performance and privacy

- No theme stylesheet, no jQuery, no Webflow, no hero video. The page is about 27 KB of HTML and CSS plus two deferred scripts (about 47 KB before compression), one photo (31 KB AVIF on a phone) and the 20 KB logo. Fonts load non-blocking, in three weights only.
- GA4 (the site's existing property) loads two seconds after the page is ready, and is sent the page address **without the query string**, so the customer's name never reaches analytics. Events: `review_draft`, `review_copy`, `review_another`, `review_post`, each with the chip ids and the boat. No name, no captain, no review text.
- The Vercel insights script that other pages carry is left off on purpose, because the address contains a first name.
- `noindex, nofollow`, not in the sitemap, not linked from anywhere on the site.

## Decisions worth a second look

- **Standalone page.** CLAUDE.md says every page carries the booking modal. This one does not, because the brief asked for no navigation. Call and WhatsApp are still there as two quiet links in the footer.
- **A "Your draft is ready" cue** sits above the Post button on phones until the draft has been on screen once, so nobody posts text they have not read. It was not in the brief.
- **"Prefer to write your own? Open Google reviews"** in the footer, for people who do not want a draft. Also not in the brief.
- **Short drafts mention at most four picks.** Medium and long drafts mention every pick.
- **Openers and closers are general praise** ("Had a really good time", "Would recommend"). They are the only sentences not tied to a chip. If "never claim things they did not choose" should also rule out "Would recommend", delete those closers in the strings file and the engine carries on.

## Needed from Sebastian

1. **Run the checks at the top** and look at the page on a real phone. This is the one thing that blocks going live.
2. **Captain first names**, as the bot will send them (`captain=Leo`). The page accepts any name, so this is only about what the bot sends.
3. **Confirm the Google link** `https://g.page/r/CU-KKQL5ef4MEBM/review` opens the review box for the right Business Profile.
4. **Read the phrase bank** in `js/myc-review-strings.js` once. It is about 300 short lines. Cut anything that does not sound like your customers.
5. **Send the link to every customer, not only the happy ones, and never offer anything in return.** Google's review rules forbid both, and the page is written to stay inside them.
6. **Jet skis and sandbar chips** show for everyone, including trips that had neither. Say so if the bot should hide them per trip and a `hide=` parameter can be added.
7. **Spanish and Portuguese** are ready to add in the strings file whenever you want them.
