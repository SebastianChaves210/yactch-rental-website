# Post-trip review page

A private page at `/review` for the text a customer gets right after a charter. They tap what they loved, get a human draft, copy it, and post it on Google themselves.

The page is `noindex`, absent from the sitemap, and not linked in the header or footer. The logo goes home. Nothing on the page is sent to a server. The only thing stored in the browser is a hash of drafts already shown, so the same wording is not repeated.

## URL parameters

All optional. Bad or missing values are ignored. Nothing from the query string is rendered as HTML.

| Param | Use |
| --- | --- |
| `name` | First name, greeting only. Example: `Maria`. Extra words are dropped. |
| `boat` | Fleet slug from `seo-tools/ia.py` (`50-flybridge`, `85-empire`, `75-aicon`, `65-azimut-lchaim`, `62-anvera`, `55-azimut`, `50-isabella`, `28-axopar-brabus`, `25-yamaha-255xd`). A known slug preselects "The boat itself" and may name the boat in the draft. |
| `trip` | Preselects one chip. Accepted: `sunset`, `captain`, `crew`, `skyline`, `views`, `sandbar`, `swim`, `swimming`, `music`, `boat`, `yacht`, `friends`, `party`, `celebration`, `birthday`, `bachelorette`, `bachelor`, `booking`, `jetski`, `jetskis`. Spaces and hyphens are stripped before the lookup. |
| `captain` | Short name, example `Leo`. Used only if the customer leaves "The captain and crew" selected. A leading word "captain" is removed so the draft does not say it twice. |

Example: `/review?name=Maria&boat=50-flybridge&trip=sunset&captain=Leo`

The same notes are in the comment at the top of `js/review-engine.js`.

## Copy

All English sentences live in `js/review-copy.en.js`. Spanish and Portuguese can be added as sibling objects later. The draft engine does not call an API.

## Needed from Sebastian

- Captain names are not stored on the site. The texting bot should pass a name it already knows. Please confirm those spellings before the texts go out.
- Say if a chip should be added or removed. The ten chips are the sunset, the captain and crew, the skyline views, the sandbar, swimming, the music, the boat itself, celebrating with friends, how easy booking was, and the jet skis.
- This page does not load the site Google Analytics tag, so these visits will not show in GA4. Say if you want that tag here.
- The Google button opens `https://g.page/r/CU-KKQL5ef4MEBM/review`.

## Checks

`node seo-tools/test_review_drafts.mjs` builds hundreds of drafts and checks that none repeat, and that none contain dashes, prices, guest counts, hashtags, or more than one emoji.
