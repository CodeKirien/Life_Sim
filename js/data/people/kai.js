// Kai Moreno: bartender at The Lantern. Charming about everything except his past. Wants you to be fun, then patient, then honest.
window.LS = window.LS || { data: {} };
(LS.data.people = LS.data.people || []).push({
  id: 'kai', name: 'Kai Moreno', short: 'Kai', title: 'The Bartender', color: '#ff6fb5',
  bio: 'Runs the bar at The Lantern like a magic act. Knows everyone\'s order and nobody\'s business. Never talks about Miami, or the kitchen he walked out of.',
  birthday: '2029-07-02',
  gateStat: 'charm', gates: { 4: 2, 7: 3, 9: 4 },
  spots: [
    { days: [2, 3, 0], slots: ['late'], place: 'The Lantern', cost: 8, gains: { charm: 1 } },
    { days: [0], slots: ['afternoon'], place: 'Gull Point Beach', seasons: ['Spring', 'Summer', 'Fall'], cost: 0, gains: { fitness: 1 } },
    { days: [0], slots: ['afternoon'], place: 'Night Market Row', seasons: ['Winter'], cost: 6, gains: { courage: 1 } },
  ],
  free: [{ days: [1], slots: ['afternoon', 'evening', 'late'] }, { days: [0], slots: ['afternoon', 'evening'] }],
  meetTeaser: 'A slow weeknight at The Lantern. The bartender is flipping a bottle like it owes him money.',
  loves: ['newfood', 'karaoke', 'cook', 'records'],
  likes: ['openmic', 'thrift', 'photowalk', 'swim'],
  hates: ['budget', 'library', 'chores'],
  inviteTexts: ['Night off {when}. {act}? I\'ll bring the bad decisions, you bring the good ones.', '{act}, {when}. Say yes, I already told the bouncer you\'re my plus-one.'],
  readyText: 'Swing by the bar soon? Slow night. I\'ll make you something that isn\'t on the menu.',
  gatedText: 'I\'d tell you more, but you\'d have to be able to keep up with me. Charm-wise. (Needs Charm {rank}.)',
  stallText: 'Your stool\'s getting cold. Someone almost sat in it. I stopped them. Physically.',
  birthdayText: 'Birthday. I don\'t do birthdays. I do, however, do free drinks for people who show up.',
  hangouts: [
    { min: 1, lines: [['Kai', 'Taste this. Don\'t ask what\'s in it. Okay, ask. It\'s grapefruit and a secret. The secret is more grapefruit.']] },
    { min: 1, lines: [['', 'Kai tells a story about a regular who proposed with an onion ring. You\'re not sure it\'s true. You\'re not sure it matters.']] },
    { min: 1, lines: [['Kai', 'Rule of the bar: everybody\'s interesting after midnight. Before midnight, it\'s fifty-fifty.']] },
    { min: 4, lines: [['', 'He chops limes faster than you can follow, but slower than he could. You notice the knife work. He notices you noticing.']] },
    { min: 4, lines: [['Kai', 'My sister texted. Mari. I didn\'t answer. ...I\'m going to answer. Tomorrow. Probably.']] },
    { min: 7, lines: [['', 'After close, he cooks for you on the bar\'s one hot plate. It\'s the best thing you\'ve eaten in this city.']] },
    { min: 7, lines: [['Kai', 'I used to think if I stopped moving, the old stuff would catch up. Turns out it just sits down next to you. Like you do.']] },
  ],
  scenes: {
    1: {
      title: 'Last Call',
      lines: [
        ['', 'The Lantern on a weeknight: three regulars, one sad guy with a laptop, and a bartender doing tricks for nobody.'],
        ['Kai:happy', 'Finally. A new face. I\'ve been flipping this bottle for an hour with no audience.'],
        ['Kai', 'Tell you what. Tell me what kind of day you had, and I\'ll make you the drink for it. No menu.'],
      ],
      choice: { options: [
        { text: 'A day that needs a drink with a tiny umbrella in it.', score: 'great', reply: [['Kai:happy', 'Oh, I LIKE you. I\'m Kai. Umbrellas are in the back. Hold on.'], ['', 'He comes back with three umbrellas in one glass.']] },
        { text: 'Honestly? Long. Just a beer is fine.', score: 'okay', reply: [['Kai', 'Respect. Kai. One honest beer, coming up.']] },
        { text: 'I don\'t really do the whole bartender chat thing.', score: 'bad', reply: [['Kai', 'Noted. Kai. I\'ll just be over here. Being delightful. Alone.']] },
      ] },
    },
    2: {
      title: 'The Regulars',
      lines: [
        ['Kai', 'Okay, game. Every person at this bar has a secret. Guess theirs.'],
        ['', 'He nods at an older man in a fedora, nursing the same whiskey for an hour.'],
        ['Kai', 'Him. Go.'],
      ],
      choice: { options: [
        { text: 'Retired magician. Still carries a dove, just in case.', score: 'great', reply: [['Kai:happy', 'He was a FERRY captain. But I\'m changing it. He\'s a magician now. You\'ve ruined him for me.']] },
        { text: 'He\'s waiting for someone who isn\'t coming.', score: 'okay', reply: [['Kai', '...Okay, that\'s sad and probably true. Lighter, please. It\'s a bar.']] },
        { text: 'Isn\'t that kind of nosy?', score: 'bad', reply: [['Kai', 'It\'s a GAME. Nobody\'s nosier than a bartender, that\'s the job.']] },
      ] },
    },
    3: {
      title: 'Karaoke Rules',
      lines: [
        ['', 'Lucky Seven Karaoke, Kai\'s night off. He\'s already picked three songs for you.'],
        ['Kai', 'Rule one: no ballads before midnight. Rule two: if you\'re going to be bad, be bad at full volume.'],
        ['', 'Your song comes up. It\'s very, very high.'],
      ],
      choice: { options: [
        { text: 'Go for the high note. Miss it spectacularly.', score: 'great', reply: [['', 'You miss it by a whole key. Kai is on his knees laughing. The room gives you a standing ovation.'], ['Kai:happy', 'THAT\'S what I\'m talking about.']] },
        { text: 'Drop it an octave and sing it safe.', score: 'okay', reply: [['Kai', 'Rule two, rule two! ...Fine. Solid. Very responsible singing.']] },
        { text: 'Hand him the mic. You\'re not doing this.', score: 'bad', reply: [['Kai', 'Wow. Okay. More for me, I guess.'], ['', 'He sings it great. He looks a little disappointed anyway.']] },
      ] },
    },
    4: {
      title: 'The Knife',
      lines: [
        ['', 'Kai\'s prepping garnishes before open. He\'s using a chef\'s knife, not a bar knife. His hands are very fast and very sure.'],
        ['', 'You\'ve seen that kind of knife work on cooking shows. On people with very fancy restaurants.'],
        ['Kai', 'What? Why are you looking at me like that?'],
      ],
      choice: { options: [
        { text: 'You\'re good with that. Just saying. You don\'t have to tell me anything.', score: 'great', reply: [['Kai', '...Thanks for not asking.'], ['', 'He\'s quiet for a while. Then: "Miami. Long story. Not tonight." It\'s more than he\'s ever said.']] },
        { text: 'Were you a chef?', score: 'okay', reply: [['Kai', 'I was a lot of things. Now I\'m a bartender. Want a lime wheel?']] },
        { text: 'Come on, there\'s a story there. Spill.', score: 'bad', reply: [['Kai', 'There\'s a story everywhere. Doesn\'t mean you get it.'], ['', 'The bar gets very busy, very fast, at his end.']] },
      ] },
    },
    5: {
      title: 'Mari',
      lines: [
        ['', 'Gull Point, Sunday afternoon. Kai\'s skipping stones and not hitting any.'],
        ['Kai', 'My sister\'s getting married. In Miami. In June. She wants me there.'],
        ['Kai', 'My father will be there. And his restaurant will cater it. Of course it will.'],
      ],
      choice: { options: [
        { text: 'You don\'t have to decide today. What do you want to say to her?', score: 'great', reply: [['Kai', '"I love you. I\'m sorry I left. I\'m not sorry I left." All three. At once.'], ['Kai', '...Huh. Okay. That\'s actually a text I could send.']] },
        { text: 'You should go. It\'s your sister.', score: 'okay', reply: [['Kai', 'I know. I know it\'s my sister. That\'s what makes it hard.']] },
        { text: 'Skip it. You don\'t owe them anything.', score: 'bad', reply: [['Kai', 'I don\'t owe HIM. Mari\'s different. I thought you\'d get that.']] },
        { text: '💗 For what it\'s worth, I\'d go with you. As backup. As whatever you need.', score: 'great', flirt: true, reply: [['Kai:blush', '...As whatever I need. Careful. I might take you up on that.'], ['', 'His next stone skips four times.']] },
      ] },
    },
    6: {
      title: 'The Kitchen',
      lines: [
        ['', 'Monday. The Lantern is closed. Kai let you in the back.'],
        ['', 'He\'s cooking. Really cooking. Three burners, a pan of something with saffron, a tasting spoon in his teeth.'],
        ['Kai', 'Two Michelin inspectors ate at my father\'s place the night I walked out. I made the sauce. He sent it back. In front of everyone.'],
        ['Kai', 'Haven\'t cooked for anyone since. Until now. Taste.'],
      ],
      choice: { options: [
        { text: 'Taste it slowly. Tell him what you actually taste.', score: 'great', reply: [['', 'Saffron, orange peel, something smoky. You tell him. He closes his eyes.'], ['Kai', 'That\'s it. That\'s exactly it. He never once told me what he tasted. Just what was wrong.']] },
        { text: 'It\'s incredible.', score: 'okay', reply: [['Kai', 'Incredible how? ...Sorry. Old kitchen habit. Thank you.']] },
        { text: 'Your dad was probably just stressed about the inspectors.', score: 'bad', reply: [['Kai', 'Yeah. That\'s what everyone says. Thanks.'], ['', 'He turns off the burners.']] },
      ] },
    },
    7: {
      title: 'The Toast',
      lines: [
        ['Kai', 'I said yes to the wedding. Mari wants me to give a toast. A toast. In front of him.'],
        ['Kai', 'I\'ve got two versions. One where I\'m funny and nobody gets hurt. One where I say true things.'],
        ['', 'He hands you two napkins covered in handwriting.'],
      ],
      choice: { options: [
        { text: 'Funny first. True at the end. One line. For Mari.', score: 'great', reply: [['Kai', 'Funny first, true at the end. That\'s a cocktail, that\'s literally how you build a cocktail.'], ['', 'He writes it on a third napkin. It\'s perfect.']] },
        { text: 'The funny one. Keep it safe.', score: 'okay', reply: [['Kai', 'Safe. Yeah. ...Feels like a missed shot, though.']] },
        { text: 'The true one. Let your dad have it.', score: 'bad', reply: [['Kai', 'It\'s Mari\'s wedding. Not my therapy session.']] },
        { text: '💗 Read me the true one. I want to hear what you sound like when you mean it.', score: 'great', flirt: true, reply: [['', 'He reads it. His voice goes rough on the last line.'], ['Kai:blush', 'You\'re dangerous, you know that? You make me want to say true things out loud.']] },
      ] },
    },
    8: {
      title: 'Miami',
      lines: [
        ['', 'Your phone buzzes at 2am. A video. Kai at a wedding, holding a mic, his tie loose.'],
        ['', 'Funny first. Then: "Mari, you\'re the only person who never asked me to be someone else. I hope he never asks you, either."'],
        ['', 'In the background, an older man in a chef\'s coat is wiping his eyes. Then the video ends. A text follows.'],
        ['Kai', 'He hugged me. He said the sauce was good. Eight years late. I don\'t know what to do with that.'],
      ],
      choice: { options: [
        { text: 'You don\'t have to do anything with it tonight. I\'m proud of you.', score: 'great', reply: [['Kai', 'Proud of me. ...Okay. I\'m going to go cry in a hotel bathroom now. Good night. Thank you.']] },
        { text: 'That\'s amazing! You fixed it!', score: 'okay', reply: [['Kai', 'Not fixed. Started, maybe.']] },
        { text: 'Too little, too late, honestly.', score: 'bad', reply: [['Kai', 'Maybe. But it\'s what I got. Let me have it.']] },
      ] },
    },
    9: {
      title: 'Mondays',
      lines: [
        ['', 'The Lantern, a Monday. Closed. Kai has pushed four tables together and put candles on them.'],
        ['Kai', 'The owner said I can use the place on Mondays. A supper club. Twelve seats. I cook. For real.'],
        ['Kai', 'Tonight\'s the test run. You\'re the only guest. Be harsh. Be my dad, but nicer.'],
      ],
      choice: { options: [
        { text: 'Eat everything. Tell him the one course that isn\'t ready yet, and why.', score: 'great', reply: [['Kai', 'The fish. You\'re right. It\'s the fish. It was always going to be the fish.'], ['', 'He writes it down. He\'s smiling like a man with a plan.']] },
        { text: 'It\'s all perfect. Open tomorrow.', score: 'okay', reply: [['Kai', 'Nothing\'s perfect. But I like that you think so.']] },
        { text: 'Are you sure about this? Restaurants fail all the time.', score: 'bad', reply: [['Kai', 'I know. I\'ve seen one almost fail from the inside. I\'m doing it anyway.']] },
      ] },
    },
    10: {
      title: 'Twelve Seats',
      lines: [
        ['', 'Opening night of "Mondays at the Lantern." Twelve seats. Booked solid for six weeks.'],
        ['', 'Mari flew up from Miami. She\'s in seat one. She keeps telling strangers "that\'s my brother."'],
        ['Kai', 'Last course. Off the menu. It\'s called "The Regular."'],
        ['', 'He sets it in front of you. Grapefruit, a secret, and a tiny umbrella.'],
      ],
      choice: { options: [
        { text: 'You did it, Kai.', score: 'great', reply: [['Kai:happy', 'We did. You kept showing up to an empty bar. That counts.']] },
        { text: 'Is the secret still more grapefruit?', score: 'great', reply: [['Kai:happy', 'The secret is always more grapefruit.']] },
        { text: 'Your dad would love this.', score: 'great', reply: [['Kai', 'He\'s coming next month. I\'m terrified. I\'m going to make him the sauce.']] },
      ] },
    },
  },
  moments: [
    { id: 'kai_test', date: '2029-11-12', slot: 'late', minRank: 5, name: 'Kai\'s secret after-hours tasting', place: 'The Lantern', points: 9,
      lines: [
        ['', 'After close, Kai locks the door and lights one candle on the bar.'],
        ['Kai', 'Five bites. Things I haven\'t cooked in eight years. You\'re the first person who gets to taste them.'],
        ['', 'The third bite makes you put down your fork and just sit there. Kai pretends not to be watching your face. He\'s watching your face.'],
      ] },
  ],
  romanceable: true,
  interestedIn: ['man', 'nonbinary'],
  romance: {
    busy: [{ days: [4, 5, 6], slots: ['evening', 'late'] }],
    confess: {
      text: '💗 Kai. I want to be in seat one. Every Monday. With you.',
      reply: [
        ['Kai:surprised', '...'],
        ['Kai', 'I had a whole thing planned. Candles. A speech. A dessert with a pun in it.'],
        ['Kai:blush', 'And you just say it, over a plate of fish that isn\'t ready. Yes. God, yes.'],
      ],
      warm: [['Kai:happy', 'For the record, I\'ve been saving your stool since the umbrella drink. I don\'t save stools.']],
    },
    confessLater: [
      ['', 'The bar, after close. Kai\'s counting tips into neat little stacks.'],
      ['Kai', 'You\'ve been nursing that soda for an hour. Talk to me.'],
    ],
    scene10: {
      title: 'Twelve Seats',
      lines: [
        ['@cg', 'kai-rank10'],
        ['', 'Opening night of "Mondays at the Lantern." Twelve seats. Booked solid for six weeks.'],
        ['', 'Mari flew up from Miami. She\'s in seat one, next to you. She keeps telling strangers "that\'s my brother, and that\'s his person."'],
        ['Kai', 'Last course. Off the menu. It\'s called "The Regular."'],
        ['', 'He sets it in front of you. Grapefruit, a secret, and a tiny umbrella. On the umbrella, in his handwriting: "Stay."'],
      ],
      choice: { options: [
        { text: 'I\'m staying. I love you.', score: 'great', reply: [['Kai:happy', 'Okay. Okay. Don\'t say that while I\'m plating. I\'ll cry on the fish.']] },
        { text: 'Is the secret still more grapefruit?', score: 'great', reply: [['Kai:happy', 'The secret is me. I\'m the secret ingredient. I\'m in love with you. And grapefruit.']] },
        { text: 'Kiss the chef?', score: 'great', reply: [['', 'Twelve diners applaud. Mari is filming.']] },
      ] },
    },
    ending: 'Kai cooks on Mondays now, for twelve people and one regular. The regular always gets seat one.',
    dateLoves: ['nightmarket', 'bonfire', 'dinner_home'],
    dateHates: ['lantern'],
    dateLoveLine: ['Kai:happy', 'Okay, you get me. Nobody gets me. This is unsettling. Do it again.'],
    dateHateLine: ['Kai', 'A date. At my work. On my night off. ...I love you, but I can see the dirty glasses from here.'],
    dateLines: {
      nightmarket: [['Kai', 'I know every stall owner here. Watch. We\'re eating free tonight.']],
      dinner_home: [['Kai', 'You\'re cooking? For me? Bold. I\'ll sit on my hands. I won\'t touch anything. I\'m touching the salt.']],
      bonfire: [['Kai:happy', 'Beach, fire, you. This is the Miami part of me that I actually miss.']],
    },
    dateGeneric: [
      [['Kai', 'Night off. No bottles to flip. Just me. Brace yourself.']],
      [['Kai:blush', 'I wore the good shirt. The one without lime juice on it.']],
    ],
    first: [['Kai:blush', 'First date report: zero tricks, all genuine. That\'s new for me. I liked it.']],
    kiss: [
      ['', 'Outside The Lantern, under the red sign that buzzes.'],
      ['Kai', 'I make people drinks so I don\'t have to say what I\'m feeling. Let me try something else.'],
      ['@cg', 'kai-kiss'],
      ['', 'He kisses you. He tastes like grapefruit. Of course he does.'],
    ],
    night: [
      ['Kai:blush', 'My place is above a laundromat. It\'s warm and it smells like dryer sheets. Come up?'],
      ['@fade'],
      ['@cg', 'kai-morning'],
      ['', 'In the morning he makes eggs with saffron because he can, and feeds you off the spatula.'],
    ],
    jealous: [
      ['Kai:angry', 'Funny thing about bartenders. Everybody tells us everything. Somebody told me about you and {other}.'],
      ['Kai', 'I don\'t do jealous. I left a whole city so I wouldn\'t have to be the guy waiting by the door.'],
      ['Kai:sad', 'Tell me I\'m not that guy again.'],
    ],
    breakup: [
      ['Kai:sad', 'I\'m good at goodbyes. I\'ve done a big one before. This one\'s smaller. It still sucks.'],
      ['Kai', 'You\'re welcome at the bar. Your drink\'s still your drink. Just not on the house anymore.'],
    ],
    dumped: [
      ['Kai:sad', 'Ah.'],
      ['Kai', 'No, I get it. I\'d break up with a bartender too. Terrible hours.'],
      ['', 'He makes a joke of it. He doesn\'t flip the bottle once the rest of the night.'],
    ],
    breakupText: 'Stool\'s still yours if you want it. I\'ll just be at the other end of the bar for a while.',
    missText: 'Ten days, no you. I\'ve been making your drink and drinking it myself. Not great for business.',
    sweetTexts: ['Made a new drink. Named it after you. It\'s sweet with a kick. Accurate.', 'Slow night. Thinking about you instead of wiping the bar. The bar\'s sticky. Your fault.', 'Mari says hi. Mari says a lot of things about you. All good. Suspiciously good.'],
    yesTexts: ['{spot}, {when}? Taking the night off. I never take the night off.', 'Date. {when}. I\'ll bring the charm. You bring the face.'],
    stoodUpText: 'Got stood up on my night off. Rookie move. Mine, for expecting you.',
    cancelText: 'No worries. I\'ll pick up the shift. Somebody has to get the tips.',
    birthdayText: 'My birthday. I made myself a cake. I\'d rather share it. Hint.',
    secretDate: [['Kai', 'Hey. I hear things at the bar. Aren\'t you with someone? I\'m not a secret kind of guy.']],
  },
  ending: 'Kai cooks on Mondays now, for twelve people. His father came in February and asked for the recipe.',
});
