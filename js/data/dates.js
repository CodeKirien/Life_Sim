// Date spots. Ask your partner out from the phone (PEOPLE tab), pick a spot and a time in the next week,
// then show up at that place on the map. {p} is whoever you're with; {name} is you.
//   loc: map location. slots/days/seasons: when it's possible. cost: you pay.
//   public: easier to get caught at, if this is a date you shouldn't be on.
//   on: a holiday date that appears by itself for you and your partner (no planning needed).
//   lines: the shared opening. Each love interest adds their own lines (see romance.dateLines in people/*.js).
//   choice: one choice; replies use '' (narration) or '{p}' as the speaker.
window.LS = window.LS || { data: {} };
LS.data.dates = [
  {
    id: 'stargaze', name: 'Stargazing on the roof', loc: 'rooftop', slots: ['late'], cost: 0, gains: { creativity: 1 },
    lines: [
      ['', 'You carry up two blankets, a thermos, and the good flashlight. The roof door sticks, like always.'],
      ['', 'The city drowns out most of the stars. The few that are left feel like they\'re yours.'],
    ],
    choice: { prompt: 'The thermos is empty. Neither of you wants to go in.', options: [
      { text: 'Point out a constellation. Make one up if you have to.', score: 'great', reply: [['', '"That one\'s The Landlord. See? He\'s holding a late fee." {p} laughs so hard the blanket slides off.']] },
      { text: 'Lie back and just be quiet together.', score: 'okay', reply: [['', 'It\'s nice. {p}\'s shoulder is warm against yours. Somebody\'s radio is playing three buildings over.']] },
      { text: 'Check your phone for the time.', score: 'bad', reply: [['', 'The screen lights up both your faces. The moment goes back down the stairs without you.']] },
    ] },
  },
  {
    id: 'nightmarket', name: 'Night market crawl', loc: 'nightmarket', slots: ['evening', 'late'], days: [4, 5, 6], cost: 30, public: true, gains: { courage: 1 },
    lines: [
      ['', 'Night Market Row is all steam and paper lanterns. Somebody is grilling something that smells like a good decision.'],
      ['', 'You and {p} split everything: skewers, a bao, something purple neither of you can name.'],
    ],
    choice: { prompt: 'There\'s one dumpling left.', options: [
      { text: 'Split it exactly in half with surgical precision.', score: 'great', reply: [['', 'It goes everywhere. {p} eats their half off the napkin and declares it the best date food in the city.']] },
      { text: 'Let {p} have it.', score: 'okay', reply: [['', '{p} takes it, then feeds you half anyway.']] },
      { text: 'Eat it before they notice.', score: 'bad', reply: [['', 'They noticed.']] },
    ] },
  },
  {
    id: 'riverwalk', name: 'Walk along the river', loc: 'river', slots: ['afternoon', 'evening'], cost: 0, tags: ['outdoor'], gains: { fitness: 1 },
    lines: [
      ['', 'The river path is quiet tonight. Ferry lights, joggers, a guy fishing who is definitely not catching anything.'],
      ['', 'You walk until the path runs out, then sit on the wall with your legs over the water.'],
    ],
    choice: { prompt: '{p} asks what you were like as a kid.', options: [
      { text: 'Tell the truth, even the embarrassing part.', score: 'great', reply: [['', 'You tell the story about the school play and the goat. {p} laughs, then tells you one of theirs. It\'s worse. It\'s perfect.']] },
      { text: 'Give them the short version.', score: 'okay', reply: [['', '{p} nods. "Okay. I\'ll get the long version out of you eventually."']] },
      { text: 'Turn it back on them.', score: 'bad', reply: [['', '{p} notices the dodge. They answer, but they keep a little something back too.']] },
    ] },
  },
  {
    id: 'lantern', name: 'Drinks and music at The Lantern', loc: 'lantern', slots: ['evening', 'late'], days: [3, 4, 5, 6], cost: 25, public: true, gains: { charm: 1 },
    lines: [
      ['', 'The Lantern is loud and gold and crowded. You grab the corner booth with the wobbly table.'],
      ['', 'The band on the little stage is either very good or very drunk. Possibly both.'],
    ],
    choice: { prompt: 'The band starts a slow song.', options: [
      { text: 'Hold out your hand. Dance with them, badly.', score: 'great', reply: [['', 'Nobody else is dancing. You don\'t care. {p} steps on your foot twice and doesn\'t let go once.']] },
      { text: 'Stay in the booth, closer than before.', score: 'okay', reply: [['', 'You trade the wobbly table for {p}\'s knee against yours. Not a bad trade.']] },
      { text: 'Head to the bar for another round.', score: 'bad', reply: [['', 'The line takes twenty minutes. When you get back, {p} is reading the menu like it\'s a novel.']] },
    ] },
  },
  {
    id: 'museum_night', name: 'Late night at the museum', loc: 'museum', slots: ['evening'], days: [5], cost: 15, closed: 'federal', gains: { knowledge: 1 },
    lines: [
      ['', 'First Fridays, the museum stays open late. There\'s a cello player in the atrium and a lot of people pretending to understand sculpture.'],
      ['', 'You and {p} end up in the old maps room, where the harbor is still water.'],
    ],
    choice: { prompt: 'You find your building on a map from 1890. It\'s a fish market.', options: [
      { text: 'Make up the whole history of the fish market, dramatically.', score: 'great', reply: [['', 'By the time you get to the fish market\'s tragic love triangle, {p} is crying with laughter and a guard is glaring at you both.']] },
      { text: 'Read the little plaque out loud together.', score: 'okay', reply: [['', 'You learn a lot about herring. {p} holds your hand through most of it.']] },
      { text: 'Say it smells like fish in your hallway, actually.', score: 'bad', reply: [['', '{p} laughs, but it\'s the polite kind.']] },
    ] },
  },
  {
    id: 'skating', name: 'Ice skating at Hollins Park', loc: 'park', slots: ['afternoon', 'evening'], seasons: ['Winter'], cost: 12, public: true, gains: { fitness: 1 },
    lines: [
      ['', 'The rink at Hollins Park has fairy lights strung over it and a speaker playing the same six songs on loop.'],
      ['', 'Neither of you can skate. This becomes obvious immediately.'],
    ],
    choice: { prompt: 'You\'re both clinging to the wall.', options: [
      { text: 'Let go and take {p} with you. Whatever happens, happens.', score: 'great', reply: [['', 'What happens is you both fall. What also happens is {p} lies on the ice laughing, holding your hand, refusing to get up.']] },
      { text: 'Hold hands and inch along the wall together.', score: 'okay', reply: [['', 'Eleven minutes, one full lap. You both cheer like you won something.']] },
      { text: 'Suggest hot chocolate instead.', score: 'bad', reply: [['', 'The hot chocolate is fine. {p} keeps looking at the rink.']] },
    ] },
  },
  {
    id: 'bonfire', name: 'Bonfire at Gull Point', loc: 'beach', slots: ['evening', 'late'], seasons: ['Summer', 'Fall'], cost: 8, tags: ['outdoor'], gains: { courage: 1 },
    lines: [
      ['', 'Gull Point after dark: driftwood fires up and down the sand, somebody\'s speaker, the bay going on forever.'],
      ['', 'You and {p} claim a fire of your own and burn exactly four marshmallows.'],
    ],
    choice: { prompt: 'The water is cold and very, very dark.', options: [
      { text: 'Dare them to run in with you.', score: 'great', reply: [['', 'You both scream the entire time. Back at the fire, shaking, wrapped in one towel, {p} says it\'s the best idea you\'ve ever had.']] },
      { text: 'Stay by the fire and talk until it burns down.', score: 'okay', reply: [['', 'You talk about everything and nothing. The fire goes to embers. Neither of you notices for a while.']] },
      { text: 'Say it\'s getting late.', score: 'bad', reply: [['', '{p} agrees a little too fast.']] },
    ] },
  },
  {
    id: 'dinner_home', name: 'Dinner at your place', loc: 'home', slots: ['evening'], cost: 20, gains: { creativity: 1 },
    lines: [
      ['', 'You cleaned. You actually cleaned. There are candles, which are the candles that came with the apartment, but still.'],
      ['', 'The recipe said forty minutes. It is now ninety minutes. {p} is sitting on the counter, keeping you company.'],
    ],
    choice: { prompt: 'The sauce is burning.', options: [
      { text: 'Laugh, open a window, and order pizza together.', score: 'great', reply: [['', 'The pizza comes in twenty minutes. You eat it by candlelight on the floor. {p} says it\'s the fanciest pizza of their life.']] },
      { text: 'Serve it anyway. Confidently.', score: 'okay', reply: [['', '{p} eats every bite and compliments the "smoky notes." You love them a little for lying.']] },
      { text: 'Get stressed and apologize the whole night.', score: 'bad', reply: [['', '{p} spends most of dinner telling you it\'s fine. It would have been fine.']] },
    ] },
  },
  {
    id: 'records_booth', name: 'The listening booth at Spin Cycle', loc: 'records', slots: ['afternoon', 'evening'], days: [2, 3, 4, 5, 6], cost: 10, gains: { creativity: 1 },
    lines: [
      ['', 'The listening booth at Spin Cycle Records fits two people if they\'re friendly. You\'re friendly.'],
      ['', 'You take turns picking records for each other without looking at the covers first.'],
    ],
    choice: { prompt: '{p} picks something you\'d never pick. It\'s... a lot.', options: [
      { text: 'Ask what it means to them.', score: 'great', reply: [['', '{p} tells you about the summer they first heard it. By the end of the song you understand it. By the end of the story you understand them a bit more, too.']] },
      { text: 'Nod along gamely.', score: 'okay', reply: [['', 'You nod. {p} can tell. They nod back, grinning.']] },
      { text: 'Skip to the next track.', score: 'bad', reply: [['', '"Oh. Okay." {p} picks safer songs after that.']] },
    ] },
  },
  // Holidays: these show up by themselves when you're dating someone.
  {
    id: 'valentine', name: 'Valentine\'s dinner', on: 'Valentine\'s Day', loc: 'nightmarket', slots: ['evening'], cost: 45, public: true, gains: { charm: 1 },
    blurb: 'You booked a table at the Golden Fold. It\'s Valentine\'s Day.',
    lines: [
      ['', 'The Golden Fold put red paper hearts on every table. It\'s tacky. It\'s great.'],
      ['', 'Across the table, {p} looks at you like you\'re the only person in the room, which, given the noise level, is an achievement.'],
    ],
    choice: { prompt: 'The waiter asks if it\'s a special occasion.', options: [
      { text: '"It\'s our first Valentine\'s Day."', score: 'great', reply: [['', 'The waiter brings you a free dessert with one candle in it. {p} insists you blow it out together.']] },
      { text: '"Just dinner."', score: 'okay', reply: [['', '{p} kicks you gently under the table. "Just dinner," they repeat, smiling.']] },
      { text: '"No, we\'re just friends."', score: 'bad', reply: [['', 'It was a joke. {p} doesn\'t laugh.']] },
    ] },
  },
  {
    id: 'nye', name: 'Midnight on the roof', on: 'New Year\'s Eve', loc: 'rooftop', slots: ['late'], cost: 15, gains: { courage: 1 },
    blurb: 'Fireworks over the harbor. Your partner is coming up to the roof at 11:30.',
    lines: [
      ['', 'From the roof you can see three different fireworks shows and a lot of other people on a lot of other roofs.'],
      ['', 'Cheap sparkling wine in two coffee mugs. {p} is counting down from fifty, way too early.'],
    ],
    choice: { prompt: 'Ten. Nine. Eight.', options: [
      { text: 'Kiss them at midnight. Obviously.', score: 'great', reply: [['', 'The harbor goes gold and green and red. You don\'t see any of it.']] },
      { text: 'Make a wish out loud.', score: 'okay', reply: [['', 'You wish for another year like this one. {p} says that\'s cheating, wishes for the same thing.']] },
      { text: 'Film the fireworks for later.', score: 'bad', reply: [['', 'The video is great. {p} isn\'t in it.']] },
    ] },
  },
];
