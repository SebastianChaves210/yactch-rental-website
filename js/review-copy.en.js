/* Miami Yacht Collective post-trip review copy.
   English only. Add an "es" or "pt-BR" object later and point the page at it.
   Every sentence the customer can see or post lives in this file.
   No prices, no guest counts, no hashtags, no em dashes, no en dashes. */
(function (root) {
  var en = {
    ui: {
      greetNamed: "Thank you for sailing with us, {name}.",
      greetPlain: "Thank you for sailing with us.",
      lede: "If you have a minute, tell us what made the day. We will draft a review you can edit and post.",
      loveTitle: "What did you love most?",
      loveHint: "Tap any that fit. Pick as many as you like.",
      noteLabel: "Anything else?",
      notePlaceholder: "A detail only you would say",
      draftTitle: "Your review",
      editNote: "Feel free to edit it so it sounds like you.",
      copy: "Copy",
      copied: "Copied",
      another: "Try another version",
      post: "Post on Google",
      postHint: "Paste your review and tap Post.",
      reassurance: "Your review is posted by you, in your own words. We never post for you.",
      copyFailed: "Select the review and copy it, then post on Google.",
      statusNew: "Here is another version.",
      fallback: "We had a really nice time on the water.",
      skip: "Skip to your review",
      eyebrow: "After your charter",
      noscript: "This draft needs JavaScript. You can still post your own words on Google."
    },
    emoji: "\u2728",
    emojiRate: 0.16,
    chipOrder: ["sunset", "captain", "skyline", "sandbar", "swimming", "music", "boat", "friends", "booking", "jetskis"],
    openers: {
      excited: [
        "I am still smiling.",
        "What a day.",
        "Okay, that was so good.",
        "I cannot stop thinking about it.",
        "We had the best time.",
        "Honestly, I loved it.",
        "This made our whole trip.",
        "I did not expect to enjoy it this much."
      ],
      relaxed: [
        "Just what we needed.",
        "Such a lovely day.",
        "We felt calm the whole time.",
        "Really glad we did this.",
        "It was simple and so nice.",
        "We got to slow down for a while.",
        "A quiet kind of perfect.",
        "I feel lucky we went."
      ],
      sweet: [
        "This meant a lot to us.",
        "Such a sweet day on the water.",
        "We will remember this one.",
        "I am so glad we went out.",
        "It felt really special.",
        "A beautiful way to spend the afternoon.",
        "We left happier than we arrived.",
        "Thank you for a lovely time out there."
      ]
    },
    openersBoat: {
      excited: [
        "Just got off the {boat} and I am still smiling.",
        "What a day on the {boat}.",
        "I cannot stop thinking about our time on the {boat}.",
        "Still buzzing from our time on the {boat}.",
        "Our day on the {boat} was so good.",
        "The {boat} was the setting and the day lived up to it."
      ],
      relaxed: [
        "A peaceful afternoon on the {boat}.",
        "We slowed down on the {boat}.",
        "I liked the easy pace on the {boat}.",
        "The {boat} was a quiet place to be.",
        "We had room to breathe on the {boat}.",
        "Everything felt unhurried on the {boat}."
      ],
      sweet: [
        "So glad our day was on the {boat}.",
        "We will remember this time on the {boat}.",
        "The {boat} held such a sweet afternoon.",
        "I am grateful for our day on the {boat}.",
        "A lovely afternoon on the {boat}.",
        "The {boat} made the day feel gentle."
      ]
    },
    generic: {
      excited: [
        "We had such a good time out on the water.",
        "I had a blast and would happily come back.",
        "Really fun from start to finish.",
        "The whole thing left me smiling.",
        "I would happily recommend it.",
        "We enjoyed every bit of it."
      ],
      relaxed: [
        "It was an easy, peaceful time on the water.",
        "We enjoyed the quiet as much as the ride.",
        "A really nice day out, nothing forced.",
        "We came back rested and glad we went.",
        "It felt good to be off shore for a while.",
        "Simple, calm, and exactly enough."
      ],
      sweet: [
        "Such a lovely time on the water.",
        "We felt happy the whole way through.",
        "A beautiful day we will remember.",
        "I am grateful we got to do this.",
        "It was tender and really nice.",
        "We left with full hearts."
      ]
    },
    closers: {
      excited: [
        "I would do it again in a heartbeat.",
        "Already want to come back.",
        "Happy we said yes.",
        "Worth every minute.",
        "This is the Miami day I hoped for.",
        "Seriously, I would do it again.",
        "We are already talking about coming back.",
        "Go if you get the chance."
      ],
      relaxed: [
        "We got back feeling rested.",
        "I would happily do it again.",
        "Exactly the kind of day I wanted.",
        "No notes, just a really good time.",
        "We left calm and content.",
        "I hope we get to do it again.",
        "It was enough, in the best way.",
        "Glad we kept the plan simple."
      ],
      sweet: [
        "Thank you for a beautiful day.",
        "We felt really welcome.",
        "I am grateful for this one.",
        "It was a kindness of a day.",
        "We will hold onto this memory.",
        "Sending a little thank you with this.",
        "It made us really happy.",
        "So glad this is how we spent the time."
      ]
    },
    listFrames: {
      excited: [
        "The highlights were {list}.",
        "I am still thinking about {list}.",
        "What stood out was {list}.",
        "The best parts were {list}."
      ],
      relaxed: [
        "What stayed with me was {list}.",
        "I keep coming back to {list}.",
        "The parts that felt best were {list}.",
        "I was happiest with {list}."
      ],
      sweet: [
        "The parts I loved most were {list}.",
        "I am grateful for {list}.",
        "What felt special was {list}.",
        "My favorite parts were {list}."
      ]
    },
    chips: {
      sunset: {
        label: "The sunset",
        list: "the sunset",
        excited: [
          "The sunset was unreal.",
          "I keep picturing that sunset.",
          "The sunset stole the whole show.",
          "We caught the sunset and it was perfect.",
          "That sunset over the water was the moment.",
          "The sunset turned everything warm and I loved it."
        ],
        relaxed: [
          "We sat with the sunset and did not rush it.",
          "The sunset was slow and beautiful.",
          "Nothing beat watching the sunset from the water.",
          "The sunset settled the whole day down.",
          "I liked how quiet the sunset felt.",
          "The sunset was the calm I wanted."
        ],
        sweet: [
          "The sunset felt really special.",
          "I loved sharing that sunset.",
          "The sunset made the day feel tender.",
          "We got quiet for the sunset and it was lovely.",
          "That sunset is the one I am keeping.",
          "The sunset was such a sweet finish."
        ]
      },
      captain: {
        label: "The captain and crew",
        list: "the captain and crew",
        excited: [
          "The captain and crew were wonderful.",
          "The captain and crew made the whole day feel easy.",
          "We felt so taken care of by the captain and crew.",
          "The captain and crew were kind, calm, and fully on it.",
          "Shout out to the captain and crew.",
          "The captain and crew set a great tone."
        ],
        relaxed: [
          "The captain and crew kept everything calm.",
          "The captain was steady and easy to be around, and the crew matched that.",
          "We could relax because the captain and crew had it covered.",
          "The captain and crew never made a fuss and we loved that.",
          "The pace felt right with the captain and crew.",
          "The captain and crew were quiet in the best way."
        ],
        sweet: [
          "The captain and crew were genuinely kind.",
          "The captain and crew made us feel welcome right away.",
          "We really liked the captain and crew.",
          "The captain and crew treated the day with so much care.",
          "Thank you to the captain and crew.",
          "The captain and crew made it feel personal."
        ]
      },
      skyline: {
        label: "The skyline views",
        list: "the skyline views",
        excited: [
          "The skyline views were incredible.",
          "Seeing the skyline from the water was so cool.",
          "The skyline looked amazing from out there.",
          "I was not ready for those skyline views.",
          "We could not stop looking at the skyline.",
          "The skyline from the water is a whole different city."
        ],
        relaxed: [
          "The skyline views were easy to get lost in.",
          "We drifted by the skyline and it was so peaceful.",
          "The skyline from the water is my favorite way to see it.",
          "I liked how quiet it felt looking back at the skyline.",
          "The skyline views gave us a long, easy look.",
          "Just watching the skyline go by was enough."
        ],
        sweet: [
          "The skyline views made it feel a little magical.",
          "The skyline views were beautiful.",
          "Seeing the skyline together was really sweet.",
          "The skyline looked soft and lovely from the water.",
          "Those skyline views are staying with me.",
          "I will remember the skyline more than I expected."
        ]
      },
      sandbar: {
        label: "The sandbar",
        list: "the sandbar",
        excited: [
          "The sandbar was so much fun.",
          "We had a blast at the sandbar.",
          "The sandbar stop was a highlight.",
          "I loved the time at the sandbar.",
          "The sandbar was sunny and so good.",
          "Pulling up to the sandbar made the day."
        ],
        relaxed: [
          "The sandbar was the perfect place to pause.",
          "We hung out at the sandbar and did not rush.",
          "The sandbar felt easy and unhurried.",
          "Stopping at the sandbar was really nice.",
          "The sandbar gave us room to just be.",
          "I liked how laid back the sandbar was."
        ],
        sweet: [
          "The sandbar was a sweet spot to stop.",
          "Our time at the sandbar felt really special.",
          "The sandbar is where the day got soft and happy.",
          "I loved the sandbar more than I expected.",
          "The sandbar made space for a really nice pause.",
          "Being at the sandbar together was lovely."
        ]
      },
      swimming: {
        label: "Swimming",
        list: "the swim",
        excited: [
          "Swimming off the back was the best.",
          "The swim was so refreshing.",
          "I loved that swim.",
          "Swimming out there was a blast.",
          "We swam and it was perfect.",
          "That swim woke everything up in the best way."
        ],
        relaxed: [
          "The swim was easy and really nice.",
          "Swimming for a bit was just what I wanted.",
          "We swam and then just floated.",
          "Getting in for a swim felt wonderful.",
          "The water was lovely for a swim.",
          "A slow swim was my favorite part."
        ],
        sweet: [
          "That swim felt really special.",
          "I loved the swim more than I can explain.",
          "Swimming together was such a sweet part.",
          "The swim made me so happy.",
          "We swam and everything felt lighter.",
          "A quiet swim near the end was lovely."
        ]
      },
      music: {
        label: "The music",
        list: "the music",
        excited: [
          "The music was perfect.",
          "We had such good music the whole time.",
          "The playlist fit the day so well.",
          "The music had us in the best mood.",
          "I loved how good the music was.",
          "The songs were exactly right."
        ],
        relaxed: [
          "The music stayed easy and never too much.",
          "I liked having music in the background.",
          "The playlist was mellow and just right.",
          "The music let us settle in.",
          "Soft music made the ride feel easy.",
          "The songs matched the pace of the day."
        ],
        sweet: [
          "The music made it feel personal.",
          "I loved the songs we had on.",
          "The playlist was a sweet touch.",
          "The music fit the mood so well.",
          "Those songs are tied to this day now.",
          "The music made us smile."
        ]
      },
      boat: {
        label: "The boat itself",
        list: "the boat",
        excited: [
          "The boat itself was a highlight.",
          "I loved the boat.",
          "Being on the boat was half the fun.",
          "The boat felt beautiful and comfortable.",
          "We were happy the moment we saw the boat.",
          "The boat made the day."
        ],
        relaxed: [
          "The boat was comfortable and easy to be on.",
          "I liked how relaxed the boat felt.",
          "The boat gave us room to just sit and enjoy it.",
          "Being on the boat was calm and really nice.",
          "The boat suited a slow day perfectly.",
          "I felt at ease on the boat."
        ],
        sweet: [
          "The boat was lovely.",
          "I have a soft spot for the boat now.",
          "The boat felt beautiful in a quiet way.",
          "We felt lucky to be on the boat.",
          "The boat was such a beautiful setting.",
          "I will remember the boat for a long time."
        ]
      },
      friends: {
        label: "Celebrating with friends",
        list: "celebrating with friends",
        excited: [
          "Celebrating with friends was everything.",
          "Being out there with friends was so fun.",
          "We came to celebrate with friends and it delivered.",
          "The best part was celebrating with friends.",
          "Our friends made it, and the day made it better.",
          "I loved celebrating with friends on the water."
        ],
        relaxed: [
          "Time with friends out there was easy and good.",
          "Celebrating with friends without a rush was perfect.",
          "We got real time with friends and it felt great.",
          "Being with friends on the water was so relaxing.",
          "Celebrating with friends felt natural and unhurried.",
          "I liked how easy it felt to just be with friends."
        ],
        sweet: [
          "Celebrating with friends meant a lot.",
          "I am grateful we got to be with friends out there.",
          "Being with friends made it really special.",
          "This was such a sweet way to celebrate with friends.",
          "Our friends are a big part of why I loved it.",
          "Celebrating with friends felt warm and happy."
        ]
      },
      booking: {
        label: "How easy booking was",
        list: "how easy booking was",
        excited: [
          "Booking was so easy.",
          "I could not believe how easy booking was.",
          "Booking took no stress at all.",
          "The easy booking set the tone for a great day.",
          "We booked it and everything just worked.",
          "Booking was simple and the day was even better."
        ],
        relaxed: [
          "Booking was easy and the day stayed that way.",
          "I liked how simple booking felt.",
          "No hassle when we booked, which I really appreciated.",
          "Booking was straightforward in the best way.",
          "It was easy from the moment we booked.",
          "Easy booking let us actually look forward to it."
        ],
        sweet: [
          "Booking was easy and that kindness carried through.",
          "I felt taken care of from the moment we booked.",
          "How easy booking was made me feel welcome.",
          "We booked it without any worry.",
          "The easy booking was a relief and a kindness.",
          "From booking on, it felt thoughtful."
        ]
      },
      jetskis: {
        label: "The jet skis",
        list: "the jet skis",
        excited: [
          "The jet skis were a blast.",
          "I loved the jet skis.",
          "The jet skis added so much fun.",
          "We took the jet skis out and it was awesome.",
          "The jet skis were a highlight for sure.",
          "Riding the jet skis was pure fun."
        ],
        relaxed: [
          "The jet skis were a fun break in the day.",
          "I liked taking the jet skis out without any rush.",
          "The jet skis were easy to enjoy.",
          "A little time on the jet skis was really nice.",
          "The jet skis fit the day better than I expected.",
          "We tried the jet skis and then settled back in."
        ],
        sweet: [
          "The jet skis were such a fun surprise.",
          "I loved that we got time on the jet skis.",
          "The jet skis made us laugh.",
          "Sharing the jet skis was a sweet part of the day.",
          "The jet skis brought out the kid in me.",
          "The jet skis were a joyful extra."
        ]
      }
    },
    captainNamed: {
      excited: [
        "Captain {captain} and the crew were wonderful.",
        "Captain {captain} made the whole day feel easy.",
        "We felt so taken care of by Captain {captain} and the crew.",
        "Captain {captain} was kind, calm, and fully on it.",
        "Shout out to Captain {captain} and the crew.",
        "Captain {captain} and the crew set a great tone."
      ],
      relaxed: [
        "Captain {captain} and the crew kept everything calm.",
        "Captain {captain} was steady and easy to be around.",
        "We could relax because Captain {captain} and the crew had it covered.",
        "Captain {captain} never made a fuss and we loved that.",
        "The pace felt right with Captain {captain} and the crew.",
        "Captain {captain} and the crew were quiet in the best way."
      ],
      sweet: [
        "Captain {captain} and the crew were genuinely kind.",
        "Captain {captain} made us feel welcome right away.",
        "We really liked Captain {captain} and the crew.",
        "Captain {captain} treated the day with so much care.",
        "Thank you to Captain {captain} and the crew.",
        "Captain {captain} and the crew made it feel personal."
      ]
    },
    boatNamed: {
      excited: [
        "The {boat} itself was a highlight.",
        "I loved our time on the {boat}.",
        "Being on the {boat} was half the fun.",
        "The {boat} felt beautiful and comfortable.",
        "We were happy the moment we saw the {boat}.",
        "The {boat} made the day."
      ],
      relaxed: [
        "The {boat} was comfortable and easy to be on.",
        "I liked how relaxed the {boat} felt.",
        "The {boat} gave us room to just sit and enjoy it.",
        "Being on the {boat} was calm and really nice.",
        "The {boat} suited a slow day perfectly.",
        "I felt at ease on the {boat}."
      ],
      sweet: [
        "The {boat} was lovely.",
        "I have a soft spot for the {boat} now.",
        "The {boat} felt beautiful in a quiet way.",
        "We felt lucky to be on the {boat}.",
        "The {boat} was such a beautiful setting.",
        "I will remember the {boat} for a long time."
      ]
    }
  };

  root.MYC_REVIEW_COPY = { en: en };
  if (typeof module === "object" && module.exports) module.exports = root.MYC_REVIEW_COPY;
})(typeof globalThis !== "undefined" ? globalThis : this);
