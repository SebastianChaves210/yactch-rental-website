/*
 * Miami Yacht Collective - /review page: ALL copy lives in this file.
 *
 * window.MYC_REVIEW_STRINGS[<lang>] = { ui, chips, bank }
 *   ui     interface text. review.html carries the same English text as a first-paint and no-JS fallback;
 *          js/myc-review.js overwrites every [data-t] element from here, so this file is the source of truth.
 *   chips  the tappable answers, in display order (id + label). The ids are fixed: the engine, the
 *          ?trip= parameter and analytics use them. Translate the labels only.
 *   bank   the phrase bank the draft engine composes from (js/myc-review.js, "DRAFT ENGINE").
 *
 * Adding Spanish or Portuguese later: copy the whole "en" object to "es" / "pt-BR", translate every
 * string, keep the keys, ids and {placeholders}. The page picks the language from ?lang=es (falls back to en).
 *
 * Placeholders
 *   {name}  customer first name (ui.greetNamed only)
 *   {c}     captain's first name (only in the "named" captain lines; used when the link carries ?captain=)
 *   {b}     boat display name (only in the "named" boat lines; used when the link carries ?boat=)
 *   {L}     list of what the customer tapped ("the sunset, the music and the sandbar")
 *   {Lc}    the same list with a capital first letter, for the start of a sentence
 *
 * Rules for every phrase (owner brief, 2026-12-14). Please keep them when editing:
 *   - sounds like a real person typing on a phone, not marketing copy
 *   - no em dashes or en dashes, no prices, no guest counts or numbers of people, no hashtags
 *   - no emoji inside phrases (the engine adds at most one, sometimes, from bank.emoji)
 *   - never mention discounts or rewards
 *   - a chip's lines talk ONLY about that chip. Do not slip in a second topic (no "sunset over the
 *     skyline" in the sunset lines): the draft must never claim something the customer did not tap
 *   - write "Miami Yacht Collective" in full; the engine keeps it to one mention per draft
 *   - a template with "min: 2" is only used when the list has two or more items (it needs a plural)
 *   - openers, closers, chip lines, lists and alsoLists are ONE sentence each (fused may be two). That is
 *     what keeps a short draft at 1 to 2 sentences and a long one at 3 to 5
 *   - node seo-tools/test_review_engine.js checks all of the above
 */
window.MYC_REVIEW_STRINGS = {
  en: {
    ui: {
      docTitle: "Share Your Review | Miami Yacht Collective",
      home: "Miami Yacht Collective, home",
      kicker: "Welcome back ashore",
      greet: "Thank you for sailing with us.",
      greetNamed: "Thank you for sailing with us, {name}.",
      lede: "A quick Google review means a lot to our crew. Tap what you loved and we will help you find the words.",
      q: "What did you love most?",
      qHint: "Tap as many as you like.",
      moreLabel: "Anything else?",
      morePlaceholder: "Optional. Add it in your own words.",
      draftLabel: "Your draft",
      draftAria: "Your review draft. You can edit it.",
      editHint: "Feel free to edit it so it sounds like you.",
      stale: "Your picks changed. Tap Try another version to refresh the draft.",
      copy: "Copy",
      copied: "Copied",
      another: "Try another version",
      cue: "Your draft is ready",
      post: "Post on Google",
      postHint: "Paste your review and tap Post.",
      postHintCopied: "Copied. Paste your review on Google and tap Post.",
      postThanks: "Thank you. It means a lot to all of us.",
      reassure: "Your review is posted by you, in your own words. We never post for you.",
      own: "Prefer to write your own?",
      ownLink: "Open Google reviews",
      help: "Need anything from us?",
      helpWa: "WhatsApp",
      helpCall: "Call (787) 664-5040",
      saCopied: "Copied to clipboard.",
      saCopyFail: "Could not copy automatically. Press and hold the text to copy it.",
      saNewDraft: "New draft ready.",
      chipBoat: "The {b}",
      chipCaptain: "Captain {c} and the crew"
    },

    chips: [
      { id: "sunset", label: "The sunset" },
      { id: "captain", label: "The captain and crew" },
      { id: "skyline", label: "The skyline views" },
      { id: "sandbar", label: "The sandbar" },
      { id: "swimming", label: "Swimming" },
      { id: "music", label: "The music" },
      { id: "boat", label: "The boat itself" },
      { id: "friends", label: "Celebrating with friends" },
      { id: "booking", label: "Easy booking" },
      { id: "jetskis", label: "The jet skis" }
    ],

    bank: {
      brand: "Miami Yacht Collective",
      and: "and",

      /* General first sentences. They say the trip was good and nothing more specific. */
      openers: {
        excited: [
          "Had the BEST time with Miami Yacht Collective!",
          "What a trip, Miami Yacht Collective was amazing!",
          "Ok this was so much fun.",
          "Can't say enough good things about Miami Yacht Collective!",
          "10/10 experience with Miami Yacht Collective!",
          "Still thinking about our trip with Miami Yacht Collective!",
          "So so good, Miami Yacht Collective did not disappoint!",
          "We had a blast with Miami Yacht Collective!",
          "Loved every minute with Miami Yacht Collective!",
          "This was such a good experience!",
          "Amazing time on the water with Miami Yacht Collective!",
          "Miami Yacht Collective, you guys killed it!",
          "Wow, just wow.",
          "Honestly could not be happier with how this went!",
          "Yes yes yes, do this!",
          "Such a fun time out on the water!"
        ],
        relaxed: [
          "Really nice time out on the water with Miami Yacht Collective.",
          "Good experience with Miami Yacht Collective.",
          "We had a wonderful time with Miami Yacht Collective.",
          "Such a good trip.",
          "Really enjoyed our charter with Miami Yacht Collective.",
          "Lovely time on the water.",
          "Glad we went with Miami Yacht Collective.",
          "Had a really good time with Miami Yacht Collective.",
          "Very happy with our trip with Miami Yacht Collective.",
          "This was a really good time.",
          "Just what we were hoping for.",
          "Easy to recommend Miami Yacht Collective.",
          "Went out with Miami Yacht Collective and it was just right.",
          "Nothing but good things to say about Miami Yacht Collective.",
          "A really nice way to spend time in Miami.",
          "Happy we did this."
        ]
      },

      /* General last sentences. */
      closers: {
        excited: [
          "Highly recommend!",
          "Would do it again in a heartbeat!",
          "Already want to go back.",
          "Thank you guys!",
          "Do it, you won't regret it.",
          "Can't wait to do it again!",
          "Thanks for an awesome time!",
          "Five stars from me.",
          "Thank you Miami Yacht Collective!",
          "If you're thinking about it, book it!",
          "Will be telling everyone about this.",
          "Go go go!",
          "Miami Yacht Collective, see you again soon!",
          "Easy five stars."
        ],
        relaxed: [
          "Would recommend.",
          "Would happily do it again.",
          "Thanks to the whole team.",
          "Thank you for having us.",
          "We'll be back.",
          "Definitely recommend.",
          "Hope to be back soon.",
          "Thanks again.",
          "Really glad we did this.",
          "Happy to recommend Miami Yacht Collective.",
          "Nice work, Miami Yacht Collective.",
          "Recommend it to anyone looking for a boat in Miami.",
          "Thank you, Miami Yacht Collective.",
          "Will do this again."
        ]
      },

      /* A whole short review in one or two sentences, built around the list of picks. */
      fused: {
        excited: [
          "Had the best time with Miami Yacht Collective! Loved {L}.",
          "Amazing time with Miami Yacht Collective, especially {L}!",
          "So much fun with Miami Yacht Collective. {Lc} made it for me!",
          "Miami Yacht Collective nailed it. Loved {L}!",
          { t: "{Lc}, yes to all of it! Thank you Miami Yacht Collective!", min: 2 },
          "Obsessed with {L}. Thank you Miami Yacht Collective!",
          "Yes to {L}! Miami Yacht Collective was so good.",
          "Still thinking about {L}. Thank you Miami Yacht Collective!"
        ],
        relaxed: [
          "Good time with Miami Yacht Collective, especially {L}.",
          "Really nice trip with Miami Yacht Collective. {Lc} stood out.",
          "Lovely time on the water. Loved {L}.",
          "Really enjoyed {L}. Thanks, Miami Yacht Collective.",
          { t: "Good times with Miami Yacht Collective. My favorites were {L}.", min: 2 },
          "Very happy with Miami Yacht Collective. {Lc} stood out for me.",
          "Went out with Miami Yacht Collective and really liked {L}.",
          "Nice and easy trip. {Lc} made it."
        ]
      },

      /* One sentence that lists the picks. Used on its own next to an opener or a closer. */
      lists: {
        excited: [
          "Loved {L}!",
          "Big fan of {L}!",
          { t: "{Lc}, all so good!", min: 2 },
          { t: "Favorite parts: {L}.", min: 2 },
          "Could not get enough of {L}!",
          "{Lc} made it for me!",
          "Here for {L}!"
        ],
        relaxed: [
          "Loved {L}.",
          "Really enjoyed {L}.",
          { t: "{Lc} were all so nice.", min: 2 },
          "We especially liked {L}.",
          { t: "The standouts for me were {L}.", min: 2 },
          "{Lc} stood out.",
          "Really liked {L}."
        ]
      },

      /* The same, but placed after one or more full sentences about other picks. */
      alsoLists: {
        excited: [
          "Also loved {L}!",
          "And {L}, so good!",
          "{Lc} too!",
          "Plus {L}, so fun!",
          "Oh and {L}!",
          "Can't forget {L}!"
        ],
        relaxed: [
          "Also really enjoyed {L}.",
          "{Lc} too.",
          "Also liked {L}.",
          "And {L} as well.",
          "{Lc} stood out too.",
          "Also worth a mention: {L}."
        ]
      },

      /*
       * One entry per chip id.
       *   excited / relaxed   full sentences about this pick only
       *   n                   how the pick reads inside a list ("Loved the sunset and ...")
       *   ns                  optional: list form that also works as the subject of a sentence
       *   named               optional (captain, boat): the same three, used when the link gave a name
       */
      chips: {
        sunset: {
          excited: [
            "The sunset was unreal.",
            "That sunset though!",
            "Watching the sunset from the water was incredible.",
            "Still not over that sunset.",
            "The sunset was the best part for me.",
            "Sunset from the boat = perfect.",
            "The sunset had me speechless!"
          ],
          relaxed: [
            "The sunset was beautiful.",
            "Watching the sunset from the water was really special.",
            "The sunset was my favorite part.",
            "Hard to beat that sunset.",
            "We got a gorgeous sunset.",
            "The sunset from the boat was so pretty.",
            "Seeing the sunset from the water is something I will remember."
          ],
          n: ["the sunset", "that sunset", "the sunset from the water"]
        },

        captain: {
          excited: [
            "The captain and crew were amazing!",
            "Huge shoutout to the captain and crew!",
            "The captain and crew made the whole trip.",
            "Our captain and crew were the best!",
            "Captain and crew were awesome.",
            "Can't thank the captain and crew enough!",
            "The captain and crew are the real deal!"
          ],
          relaxed: [
            "The captain and crew were great.",
            "The captain and crew took good care of us.",
            "Really liked our captain and crew.",
            "The captain and crew were wonderful.",
            "Thank you to the captain and crew.",
            "Our captain and crew could not have been nicer.",
            "The captain and crew made it easy for us."
          ],
          n: ["the captain and crew", "the crew", "our captain and crew"],
          named: {
            excited: [
              "Captain {c} and the crew were amazing!",
              "Huge shoutout to Captain {c} and the crew!",
              "Captain {c} and the crew made the whole trip.",
              "Captain {c} was the best!",
              "Can't thank Captain {c} and the crew enough!",
              "Captain {c} is the real deal!",
              "Ask for Captain {c}, trust me!"
            ],
            relaxed: [
              "Captain {c} and the crew were great.",
              "Captain {c} took good care of us.",
              "Really liked Captain {c} and the crew.",
              "Thank you to Captain {c} and the crew.",
              "Captain {c} and the crew could not have been nicer.",
              "Captain {c} was wonderful.",
              "Captain {c} and the crew made it easy for us."
            ],
            n: ["Captain {c} and the crew", "Captain {c}", "Captain {c} and crew"]
          }
        },

        skyline: {
          excited: [
            "The skyline views were insane!",
            "Seeing the Miami skyline from the water was incredible.",
            "The views of the skyline were unreal.",
            "Those skyline views!",
            "The skyline from the boat is something else.",
            "Best view of the Miami skyline I've had.",
            "Could not stop taking pictures of the skyline!"
          ],
          relaxed: [
            "The views of the skyline were beautiful.",
            "Seeing the skyline from the water was a treat.",
            "The skyline looks so good from the water.",
            "Loved the skyline views.",
            "The view of the Miami skyline was my favorite part.",
            "Really nice views of the skyline.",
            "You see the skyline in a whole different way from the water."
          ],
          n: ["the skyline views", "the views of the skyline", "the Miami skyline"]
        },

        sandbar: {
          excited: [
            "The sandbar was so much fun!",
            "The sandbar was a whole vibe.",
            "Loved hanging out at the sandbar!",
            "The sandbar stop was the best part!",
            "Could have stayed at the sandbar forever.",
            "The sandbar was everything!",
            "Take me back to the sandbar!"
          ],
          relaxed: [
            "The sandbar was really nice.",
            "Loved our time at the sandbar.",
            "The sandbar was a great stop.",
            "Hanging out at the sandbar was my favorite part.",
            "The sandbar was so relaxing.",
            "Really enjoyed the sandbar.",
            "The sandbar was a nice change of pace."
          ],
          n: ["the sandbar", "the sandbar stop", "hanging out at the sandbar"]
        },

        swimming: {
          excited: [
            "Jumping in the water was the best!",
            "Swimming off the boat was so much fun!",
            "The swim was a highlight!",
            "Got to swim right off the boat and loved it!",
            "Swimming out there was unreal!",
            "Did not want to get out of the water!",
            "Swimming off the boat, yes please!"
          ],
          relaxed: [
            "Swimming off the boat was great.",
            "Loved getting in the water.",
            "The swim was so refreshing.",
            "Getting to swim was a nice touch.",
            "Swimming was my favorite part.",
            "Really enjoyed the swim.",
            "Nothing like a swim off the boat."
          ],
          n: ["swimming", "swimming off the boat", "getting in the water"]
        },

        music: {
          excited: [
            "The music was on point!",
            "Loved the music!",
            "The music set the mood!",
            "Good music, good vibes!",
            "The music was so good!",
            "Music was exactly right!",
            "The music kept the energy up!"
          ],
          relaxed: [
            "The music was great.",
            "Loved having good music on the water.",
            "The music set the mood perfectly.",
            "Really enjoyed the music.",
            "Music on the boat was a nice touch.",
            "The music fit the trip.",
            "Good music the whole way."
          ],
          n: ["the music", "the music on board", "the tunes"]
        },

        boat: {
          excited: [
            "The boat was gorgeous!",
            "The boat itself was stunning!",
            "Such a beautiful boat!",
            "Obsessed with the boat!",
            "The boat was amazing!",
            "That boat is something else!",
            "The boat blew me away!"
          ],
          relaxed: [
            "The boat was beautiful.",
            "The boat itself was really nice.",
            "Loved the boat.",
            "The boat was lovely.",
            "Really impressed with the boat.",
            "Very nice boat.",
            "The boat was just right for us."
          ],
          n: ["the boat", "the boat itself", "that boat"],
          named: {
            excited: [
              "The {b} was gorgeous!",
              "The {b} is stunning!",
              "Obsessed with the {b}!",
              "The {b} was amazing!",
              "Such a beautiful boat, the {b}!",
              "The {b} is something else!",
              "The {b} blew me away!"
            ],
            relaxed: [
              "The {b} was beautiful.",
              "The {b} is a really nice boat.",
              "Loved the {b}.",
              "Really impressed with the {b}.",
              "We were on the {b} and it was lovely.",
              "The {b} is a very nice boat.",
              "The {b} was just right for us."
            ],
            n: ["the {b}", "the boat itself", "the {b}"]
          }
        },

        friends: {
          excited: [
            "Perfect way to celebrate with friends!",
            "Celebrating with my friends on the water was the best!",
            "Such a fun way to celebrate with friends!",
            "My friends and I had a blast celebrating!",
            "Could not have picked a better way to celebrate with friends!",
            "Celebrating out there with my friends was unreal!",
            "My friends are still talking about it!"
          ],
          relaxed: [
            "It was a great way to celebrate with friends.",
            "Celebrating with friends on the water was special.",
            "Loved getting to celebrate with my friends.",
            "A really nice way to celebrate with friends.",
            "My friends and I had a wonderful time celebrating.",
            "Good friends and a good reason to celebrate.",
            "My friends and I really enjoyed celebrating out there."
          ],
          n: ["celebrating with friends", "getting to celebrate with my friends", "celebrating with my friends"]
        },

        booking: {
          excited: [
            "Booking was so easy!",
            "Super easy to book!",
            "Booking could not have been easier!",
            "Setting it all up was a breeze!",
            "Booked it in no time!",
            "Booking was painless!",
            "Zero stress booking this!"
          ],
          relaxed: [
            "Booking was easy.",
            "Booking was simple and smooth.",
            "Easy to book.",
            "The booking process was really easy.",
            "Booking was straightforward.",
            "Setting everything up was easy.",
            "No hassle at all with the booking."
          ],
          n: ["how easy booking was", "how easy it was to book", "the easy booking"],
          ns: ["the easy booking", "the simple booking"]
        },

        jetskis: {
          excited: [
            "The jet skis were so much fun!",
            "Jet skis were a blast!",
            "The jet skis were the best part!",
            "Loved the jet skis!",
            "Get the jet skis, trust me!",
            "The jet skis were wild!",
            "Could have stayed on the jet skis forever!"
          ],
          relaxed: [
            "The jet skis were a lot of fun.",
            "Really enjoyed the jet skis.",
            "The jet skis were a great addition.",
            "Glad we did the jet skis.",
            "The jet skis were my favorite part.",
            "The jet skis were well worth adding.",
            "Had a good time on the jet skis."
          ],
          n: ["the jet skis", "riding the jet skis", "the jet ski time"]
        }
      },

      /*
       * A draft is rejected and re-rolled when two of its sentences use a word from the same group, so
       * two sentences never lean on the same word. Each inner list is one group and counts together.
       */
      repeatGuard: [
        ["best part", "favorite part", "highlight", "favorites", "standouts", "stood out"],
        ["amazing"], ["incredible"], ["unreal"], ["beautiful", "gorgeous", "stunning"],
        ["so much fun", "blast"], ["loved"], ["great"], ["the best"], ["really enjoyed"],
        ["really nice", "nice touch"], ["special"], ["perfect"], ["so good"], ["trust me"],
        ["forever"], ["something else"], ["recommend"], ["thank"], ["easy"], ["obsessed"],
        ["wonderful"], ["lovely"], ["liked"], ["glad"], ["happy", "happier"], ["good"]
      ],

      /* At most one, only on some excited drafts. "sunset" is only used when the sunset chip is picked. */
      emoji: {
        any: ["🙌", "🛥️", "💙", "👏", "✨"],
        sunset: ["🌅"]
      }
    }
  }
};
