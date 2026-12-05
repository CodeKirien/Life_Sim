// Elena Voss: ER nurse on night shifts. Dry, tired, funny in the dark way. Wants nerve, not pity.
window.LS = window.LS || { data: {} };
(LS.data.people = LS.data.people || []).push({
  id: 'elena', name: 'Elena Voss', short: 'Elena', title: 'The Night Nurse', color: '#8fe36b',
  bio: 'Eleven years in the Harbor General ER, mostly nights. Lives on diner coffee and gallows humor. Her brother Danny is eight months sober, and she counts every one.',
  birthday: '2030-01-27',
  gateStat: 'courage', gates: { 4: 2, 7: 3, 9: 4 },
  spots: [
    { days: [4, 5, 6], slots: ['late'], place: 'Starlite Diner', cost: 7, gains: { courage: 1 } },
    { days: [0], slots: ['afternoon'], place: 'Hollins Park', cost: 0, gains: { fitness: 1 } },
    { days: [4], slots: ['morning'], place: 'Riverside Path', cost: 0, gains: { fitness: 1 } },
  ],
  free: [{ days: [4, 5, 6], slots: ['evening', 'late'] }, { days: [0], slots: ['afternoon', 'evening'] }],
  meetTeaser: 'The all-night diner on the east side. A woman in scrubs is eating pie like it\'s a competitive sport.',
  loves: ['horror', 'run', 'climbing', 'volunteer'],
  likes: ['swim', 'documentary', 'newfood', 'karaoke'],
  hates: ['yoga', 'journal', 'scroll'],
  inviteTexts: ['Night off {when}. My body thinks it\'s noon. {act}?', 'I need to do something that isn\'t sleeping or charting. {act}, {when}?'],
  readyText: 'At the Starlite tonight if you\'re up. I could use someone who doesn\'t need an IV.',
  gatedText: 'There\'s something I\'d want you there for, but it takes nerve. Real nerve. (Needs Courage {rank}.)',
  stallText: 'You\'re missing some excellent 3am pie. And me. Mostly the pie.',
  birthdayText: 'Birthday. Working a double. If you come by the diner at 4am, I\'ll let you watch me eat a slice with a candle in it.',
  hangouts: [
    { min: 1, lines: [['Elena', 'Tonight a guy came in with a fork in his hand. Not stuck in it. Just holding it. For six hours. Didn\'t want to let go. I get it, honestly.']] },
    { min: 1, lines: [['', 'Elena orders "the usual," which is cherry pie, black coffee, and a side of fries "for balance."']] },
    { min: 1, lines: [['Elena', 'Night shift rule: never say the word "quiet." The ER hears you. The ER always hears you.']] },
    { min: 4, lines: [['Elena', 'Danny hit nine months. He sent me a picture of his chip. I printed it out. It\'s on my fridge. Don\'t make it weird.']] },
    { min: 4, lines: [['', 'She falls asleep in the booth mid-sentence. You let her. The waitress brings a blanket like it\'s happened before.']] },
    { min: 7, lines: [['Elena', 'I\'ve held a lot of hands at 4am. It\'s nice, having one to hold back.']] },
    { min: 7, lines: [['', 'You walk her home at sunrise. She takes the long way, past the river, and doesn\'t say why.']] },
  ],
  scenes: {
    1: {
      title: 'The Starlite',
      lines: [
        ['', 'The Starlite Diner at 2am: chrome, neon, a jukebox that only plays songs about trucks.'],
        ['', 'The only free seat is across from a woman in blue scrubs. She doesn\'t look up from her pie.'],
        ['Elena', 'Sit. I don\'t bite. I\'ve been bitten today, though, so I\'m not ruling it out.'],
      ],
      choice: { options: [
        { text: 'Bitten? Okay, I need the whole story.', score: 'great', reply: [['Elena:happy', 'Finally, someone with the right priorities. Elena. ER nurse. It was a very confused grandmother.'], ['', 'The story is twenty minutes long and you laugh through all of it.']] },
        { text: 'That sounds rough. Are you okay?', score: 'okay', reply: [['Elena', 'Ask me after the pie. Elena. I\'m fine. Probably.']] },
        { text: 'Gross. Can we not talk about work while I eat?', score: 'bad', reply: [['Elena', 'Sure. Silence. My favorite. I\'m Elena.'], ['', 'She finishes her pie in eleven seconds and leaves.']] },
      ] },
    },
    2: {
      title: 'Pie Theory',
      lines: [
        ['Elena', 'Settle something. The night shift nurses say cherry pie is the best pie. The day shift says apple.'],
        ['Elena', 'This is a matter of professional honor. Choose carefully.'],
      ],
      choice: { options: [
        { text: 'Cherry. Night shift is clearly superior in every way.', score: 'great', reply: [['Elena:happy', 'Correct. You\'re an honorary night nurse now. Terrible pay. Great pie.']] },
        { text: 'Isn\'t pecan the real answer?', score: 'okay', reply: [['Elena', 'Bold. Chaotic. I\'ll allow it.']] },
        { text: 'I don\'t really eat pie.', score: 'bad', reply: [['Elena', '...What do you DO here, then? At 2am? Just sit?']] },
      ] },
    },
    3: {
      title: 'Horror Night',
      lines: [
        ['', 'Elena\'s apartment: a couch, a blackout curtain, and a stack of horror movies she watches "to relax."'],
        ['Elena', 'Real blood doesn\'t bother me. Fake blood is hilarious. Watch, this guy is going to run upstairs. Nobody runs upstairs.'],
        ['', 'The guy runs upstairs. Elena throws popcorn at the screen. Something jumps out. You jump.'],
      ],
      choice: { options: [
        { text: 'Scream, laugh, and grab her arm. No shame.', score: 'great', reply: [['Elena:happy', 'You screamed. I\'m going to remember that forever. That was the best part of the movie.']] },
        { text: 'Pretend you didn\'t jump.', score: 'okay', reply: [['Elena', 'You jumped. I saw you jump. I\'m a trained medical professional.']] },
        { text: 'Ask if you can watch something else.', score: 'bad', reply: [['Elena', 'Oh. Sure. ...I have a documentary about bread.'], ['', 'It is a very long documentary about bread.']] },
      ] },
    },
    4: {
      title: 'Code Blue',
      lines: [
        ['', 'Elena comes into the diner at 6am. She doesn\'t order. She just sits and stares at the napkin dispenser.'],
        ['Elena', 'Kid. Nineteen. We worked him for forty minutes.'],
        ['', 'She doesn\'t say anything else.'],
      ],
      choice: { options: [
        { text: 'Order her the usual and just sit with her. Don\'t fill the silence.', score: 'great', reply: [['', 'The pie comes. She doesn\'t eat it for a long time. Then she does.'], ['Elena', '...Thanks. Most people try to say something. There isn\'t anything.']] },
        { text: '"I\'m so sorry. You did everything you could."', score: 'okay', reply: [['Elena', 'I know. Everybody says that. It\'s true, and it doesn\'t help, and thank you.']] },
        { text: '"How do you even do this job?"', score: 'bad', reply: [['Elena', 'Some days I don\'t know. Today\'s not the day to ask.']] },
      ] },
    },
    5: {
      title: 'Danny',
      lines: [
        ['', 'Hollins Park, Sunday. Elena\'s walking a scruffy dog named Biscuit who belongs to Danny.'],
        ['Elena', 'My brother asked me to come to his meeting. The family one. Where you say how it was for you.'],
        ['Elena', 'I\'ve spent eleven years being calm for strangers. I don\'t know how to not be calm for him.'],
      ],
      choice: { options: [
        { text: 'Maybe the point is to not be calm. Just once.', score: 'great', reply: [['Elena', '...Huh. Yeah. He\'s seen me calm. He\'s never seen me scared for him.'], ['Elena', 'I\'ll go. I\'ll be terrible at it. Good.']] },
        { text: 'You\'ll know what to say when you get there.', score: 'okay', reply: [['Elena', 'Maybe. I usually do. That\'s kind of the problem.']] },
        { text: 'Do you have to go? Sounds intense.', score: 'bad', reply: [['Elena', 'Yeah. I have to go. He\'s my brother.'], ['', 'Biscuit pulls her away toward a squirrel. She lets him.']] },
        { text: '💗 Want company? I\'ll wait outside. With Biscuit. And pie.', score: 'great', flirt: true, reply: [['Elena:blush', 'You\'d sit outside a church basement for an hour for me.'], ['Elena', '...Yeah, okay. That\'s a lot. I like it. Don\'t make it a thing.']] },
      ] },
    },
    6: {
      title: 'The Teaching Job',
      lines: [
        ['Elena', 'Harbor College wants me to teach. Clinical instructor. Days. Weekends off. Students.'],
        ['Elena', 'I\'d see the sun. I\'d sleep at night. I\'d also never be in the room when it matters again.'],
      ],
      choice: { options: [
        { text: 'You\'d be in the room with forty future nurses. That\'s every room, eventually.', score: 'great', reply: [['Elena', '...Oh, that\'s a good line. I\'m going to steal that for the interview.']] },
        { text: 'You deserve to see the sun.', score: 'okay', reply: [['Elena', 'Everybody deserves to see the sun. That\'s not a reason. That\'s a weather report.']] },
        { text: 'Teaching sounds kind of boring after the ER.', score: 'bad', reply: [['Elena', 'Boring is a luxury. You\'ve clearly never had a boring night shift. Neither have I.']] },
      ] },
    },
    7: {
      title: 'The Wall',
      lines: [
        ['', 'Vertical Harbor, the bouldering gym. Elena is halfway up a wall rated way above her level.'],
        ['Elena', 'Okay. I\'m stuck. I can\'t go up, and I won\'t go down.'],
        ['', 'She\'s laughing, but her arms are shaking.'],
      ],
      choice: { options: [
        { text: 'Talk her through the next hold. "Left foot, the blue one. I\'ve got you."', score: 'great', reply: [['', 'She trusts you. Left foot, blue one. She tops out and slaps the last hold, yelling.'], ['Elena:happy', 'I did not think I could do that. I did that.']] },
        { text: 'Tell her it\'s okay to drop. The mat\'s right there.', score: 'okay', reply: [['', 'She drops. She\'s fine. She glares at the wall like it owes her money.']] },
        { text: 'Take a picture for her.', score: 'bad', reply: [['Elena', 'Are you taking a PHOTO? Put that DOWN and HELP.']] },
        { text: '💗 Climb up after her. Whatever happens, you both fall.', score: 'great', flirt: true, reply: [['', 'You both fall. She lands half on you, laughing too hard to move.'], ['Elena:blush', 'Hi. This is... a position. Okay. Hi.']] },
      ] },
    },
    8: {
      title: 'Sunrise',
      lines: [
        ['', 'The roof of Harbor General at 6am, after her last full week of nights. She got the teaching job.'],
        ['Elena', 'Eleven years. I watched the sun come up from this roof maybe five hundred times, and every single time I was too tired to look at it.'],
        ['Elena', 'I\'m going to miss it. Isn\'t that stupid?'],
      ],
      choice: { options: [
        { text: 'It\'s not stupid. You can miss it and still be done with it.', score: 'great', reply: [['Elena', 'Both. Yeah. I\'m allowed both.'], ['', 'She actually watches the sunrise. All of it.']] },
        { text: 'You can come back up here whenever you want.', score: 'okay', reply: [['Elena', 'Security might have opinions. But yeah.']] },
        { text: 'You\'ll forget about it in a month.', score: 'bad', reply: [['Elena', 'No. I won\'t. That\'s kind of the point.']] },
      ] },
    },
    9: {
      title: 'First Day',
      lines: [
        ['', 'Elena\'s first day teaching. You\'re waiting outside the nursing building at Harbor College with coffee.'],
        ['', 'She comes out with forty students trailing behind her like ducklings.'],
        ['Elena', 'One fainted at the sight of a fake wound. A FAKE wound. I love them. I\'m terrified of them. Is this how parents feel?'],
      ],
      choice: { options: [
        { text: 'You were born to do this. The fainter is going to be the best nurse of the bunch.', score: 'great', reply: [['Elena', '...He did get right back up. And he was mad about it. That\'s the good kind of nurse.'], ['', 'She takes the coffee and holds it like it\'s the most valuable thing she owns.']] },
        { text: 'You survived day one!', score: 'okay', reply: [['Elena', 'Barely. Day two is tomorrow. Bring two coffees.']] },
        { text: 'Do you miss the ER yet?', score: 'bad', reply: [['Elena', 'It\'s been eight hours. Let me have this.']] },
      ] },
    },
    10: {
      title: 'Pinning',
      lines: [
        ['', 'The spring pinning ceremony. Elena\'s first class, the ones who finished the clinical rotation, in white.'],
        ['', 'The fainter gives a speech. He thanks "Nurse Voss, who told us fear means you care, and caring means you stay."'],
        ['', 'Danny is in the back row with Biscuit, wearing a tie. Ten months.'],
        ['Elena', 'I don\'t cry. I want that on the record. I\'m not crying.'],
      ],
      choice: { options: [
        { text: 'For the record: you\'re crying.', score: 'great', reply: [['Elena:happy', 'Shut up. Hand me a napkin. A diner napkin. For luck.']] },
        { text: 'You changed forty lives this year.', score: 'great', reply: [['Elena', 'Forty-one. You count, too. Don\'t argue.']] },
        { text: 'Pie after this?', score: 'great', reply: [['Elena:happy', 'Cherry. Obviously. Danny\'s buying.']] },
      ] },
    },
  },
  moments: [
    { id: 'elena_thousand', date: '2029-10-26', slot: 'late', minRank: 5, name: 'Elena\'s 1,000th night shift', place: 'Starlite Diner', points: 9,
      lines: [
        ['', 'The whole night crew squeezes into three booths at the Starlite. Someone has made a sign: 1,000 NIGHTS AND STILL NOT QUIET.'],
        ['Elena', 'You came. At 3am. On a weeknight. You\'re officially worse than us.'],
        ['', 'The waitress brings out a cherry pie with a single birthday candle in it. Elena blows it out and says her wish out loud, which is against the rules. It\'s "more nights like this one."'],
      ] },
  ],
  romanceable: true,
  interestedIn: ['woman', 'nonbinary'],
  romance: {
    busy: [{ days: [1, 2, 3], slots: ['evening', 'late'] }, { days: [2, 3, 4], slots: ['morning'] }],
    confess: {
      text: '💗 I\'ll bring two coffees tomorrow. And every day after, if you\'ll let me. I\'m in love with you, Elena.',
      reply: [
        ['Elena:surprised', '...'],
        ['Elena', 'I have been calm in front of gunshot wounds. I have been calm in front of a man with a fork in his hand for six hours.'],
        ['Elena:blush', 'I am not calm right now. That\'s a yes. In case that wasn\'t clear. That\'s the most yes I\'ve ever said.'],
      ],
      warm: [['Elena:happy', 'You climbed up a wall after me. You think I didn\'t notice? I notice everything. It\'s the job.']],
    },
    confessLater: [
      ['', 'The Starlite. 3am. Your usual booth.'],
      ['Elena', 'You\'ve stirred that coffee for five minutes. It doesn\'t have sugar in it. What\'s wrong?'],
    ],
    scene10: {
      title: 'Pinning',
      lines: [
        ['@cg', 'elena-rank10'],
        ['', 'The spring pinning ceremony. Elena\'s first class, in white.'],
        ['', 'The fainter gives a speech. He thanks "Nurse Voss, who told us fear means you care, and caring means you stay." He looks right at you when he says "stay." Everyone knows. Elena tells everyone.'],
        ['', 'Danny is in the back row with Biscuit, wearing a tie. Ten months.'],
        ['Elena:blush', 'I asked Danny to bring Biscuit because I wanted my whole family here. That includes you. I\'m saying that out loud, at a podium, basically.'],
      ],
      choice: { options: [
        { text: 'I love you. Let\'s go get pie.', score: 'great', reply: [['Elena:happy', 'Cherry. Obviously. I love you too. In that order. No. The other order.']] },
        { text: 'You\'re crying.', score: 'great', reply: [['Elena:happy', 'I\'m allowed. It\'s a ceremony. Kiss me and nobody will notice.']] },
        { text: 'Family, huh?', score: 'great', reply: [['Elena', 'Biscuit\'s already decided. You\'re his favorite. It\'s not up for debate.']] },
      ] },
    },
    ending: 'Elena teaches now, and sees the sun, and sleeps at night next to someone who brings her two coffees in the morning.',
    dateLoves: ['bonfire', 'riverwalk', 'nightmarket'],
    dateHates: ['museum_night'],
    dateLoveLine: ['Elena:happy', 'Okay, this is perfect. I didn\'t think about a single patient for a whole hour.'],
    dateHateLine: ['Elena', 'Quiet rooms make me twitchy. Something always goes wrong in a quiet room.'],
    dateLines: {
      bonfire: [['Elena', 'Fire, water, and a person I trust. Every ER nurse\'s fantasy, honestly.']],
      riverwalk: [['Elena', 'I run this path after shifts. It\'s nicer walking it. Slower. With you.']],
      stargaze: [['Elena', 'I\'ve seen a lot of sunrises. I\'ve never stayed up on purpose for the dark part.']],
    },
    dateGeneric: [
      [['Elena', 'I set four alarms to make sure I was awake for this. That\'s love. Or sleep deprivation.']],
      [['Elena:blush', 'I wore something that isn\'t scrubs. Don\'t stare. Okay, stare a little.']],
    ],
    first: [['Elena:blush', 'Vitals check: heart rate elevated, patient happy. Prognosis good.']],
    kiss: [
      ['', 'She walks you home and stops at the bottom of your stoop.'],
      ['Elena', 'I spend all night being careful. I\'m tired of being careful.'],
      ['@cg', 'elena-kiss'],
      ['', 'She isn\'t careful at all. It\'s great.'],
    ],
    night: [
      ['Elena:blush', 'I have the blackout curtains. Nobody will know if it\'s day or night. Come over.'],
      ['@fade'],
      ['@cg', 'elena-morning'],
      ['', 'You wake up and genuinely don\'t know what time it is. Elena\'s asleep with her hand on your arm, like she\'s checking your pulse. Maybe she is.'],
    ],
    jealous: [
      ['Elena:angry', 'A nurse on my floor saw you out with {other}. Nurses talk. You know that.'],
      ['Elena', 'I spend all night with people who lied to themselves until it was too late. I don\'t have the energy to be one of them.'],
      ['Elena:sad', 'So. Is there something I should know?'],
    ],
    breakup: [
      ['Elena:sad', 'I\'ve given a lot of bad news. I\'m good at it. It turns out I\'m bad at giving it to myself.'],
      ['Elena', 'This isn\'t working. I can see it on the monitor. I\'m calling it.'],
    ],
    dumped: [
      ['Elena:sad', 'Okay.'],
      ['Elena', 'No, really. Okay. I\'ve had worse nights. I just can\'t think of one right now.'],
      ['', 'She pays for both coffees before you can stop her, and goes back to work.'],
    ],
    breakupText: 'I\'m going to switch diners for a while. Nothing personal. Everything personal.',
    missText: 'Haven\'t seen you in ten days. Classic symptom of something. Come in for a checkup.',
    sweetTexts: ['Patient asked if I had someone. I said yes. First time I didn\'t have to think about it.', 'Biscuit stole my sandwich. He says hi. That\'s what the barking meant.', 'Long night. Saw the sunrise. Thought about you. Gross, I know.'],
    yesTexts: ['{spot}, {when}. Booked. Nobody\'s getting my shift.', 'A date, {when}. I\'ll be awake. Probably. Set an alarm for me too.'],
    stoodUpText: 'I sat there through two coffees. I usually only drink two coffees for patients.',
    cancelText: 'Rain check. I\'ll pick up a shift. Someone\'s always looking.',
    birthdayText: 'Birthday. I swapped my shift for the first time in eleven years. That\'s how much I want to see you.',
    secretDate: [['Elena', 'Aren\'t you with someone? I\'m not a nurse in my off hours. I don\'t clean up messes for free.']],
  },
  ending: 'Elena teaches now, and sees the sun. Her students still call her when it\'s 4am and they\'re scared, and she still picks up.',
});
