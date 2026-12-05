// Theo Park: your neighbor in 4A. A songwriter who hosts the open mic but never plays it. Needs support, not pressure.
window.LS = window.LS || { data: {} };
(LS.data.people = LS.data.people || []).push({
  id: 'theo', name: 'Theo Park', short: 'Theo', title: 'The Neighbor in 4A', color: '#3ef0c0',
  bio: 'Lives across the hall. Works days at Spin Cycle Records. Hosts the Thursday open mic at The Lantern and has never once played it himself.',
  birthday: '2029-11-02',
  gateStat: 'courage', gates: { 4: 2, 7: 3, 9: 4 },
  spots: [
    { days: [0, 1, 2, 3], slots: ['late'], place: 'The building rooftop', cost: 0, gains: { creativity: 1 } },
    { days: [4], slots: ['evening'], place: 'The Lantern (open mic)', cost: 5, gains: { courage: 1 } },
    { days: [5], slots: ['evening'], place: 'Spin Cycle Records (listening night)', cost: 0, gains: { creativity: 1 } },
  ],
  free: [{ days: [5, 6, 0], slots: ['evening', 'late'] }],
  meetTeaser: 'Someone is playing guitar on the roof. Badly, then suddenly very well.',
  loves: ['openmic', 'records', 'karaoke', 'guitar', 'photowalk'],
  likes: ['horror', 'documentary', 'newfood', 'thrift'],
  hates: ['gym', 'budget', 'chores'],
  inviteTexts: ['{act} {when}? I need someone to make me leave the apartment.', 'ok hear me out: {act}. {when}. you and me.'],
  readyText: 'hey. you around soon? I wrote something and I need to show someone before I chicken out',
  gatedText: 'I want to ask you something but it\'s kind of a big ask. Like stage-level brave. (Needs Courage {rank}.)',
  stallText: 'the roof\'s been quiet. not that I\'m keeping track',
  birthdayText: 'it\'s my birthday. I\'m 29. I\'m going to sit on the roof and be dramatic about it',
  hangouts: [
    { min: 1, lines: [['Theo', 'Name a band. Any band. I\'ll tell you their worst album and why it\'s secretly their best.']] },
    { min: 1, lines: [['', 'Theo plays the same four bars over and over, changes one note, and grins like he just solved something.']] },
    { min: 1, lines: [['Theo', 'Spin Cycle got a box of records from an estate sale. Someone in 1974 had incredible taste and terrible handwriting.']] },
    { min: 4, lines: [['Theo', 'I played the bridge out loud today. At work. A customer clapped. I almost died.']] },
    { min: 4, lines: [['', 'You lie on the roof and he names the airplanes, inventing where each one is going.']] },
    { min: 7, lines: [['Theo', 'Remember when I couldn\'t play in front of you? I still kind of can\'t. But I do it anyway now. That\'s your fault.']] },
    { min: 7, lines: [['', 'He hums a melody you\'ve never heard. "It\'s about the building," he says. "Don\'t tell anyone."']] },
  ],
  scenes: {
    1: {
      title: 'The Roof',
      lines: [
        ['', 'The roof door sticks, then gives. A guy in a hoodie is sitting on an upturned bucket with a guitar.'],
        ['', 'He stops mid-chord the second he sees you, like he\'s been caught stealing.'],
        ['Theo', 'Oh. Hi. I\'m, uh... Theo. 4A. You\'re the new 4B. I wasn\'t... that wasn\'t anything.'],
      ],
      choice: { options: [
        { text: 'Don\'t stop. That was really good.', score: 'great', reply: [['Theo', '...Really? Okay. Okay, maybe one more. Don\'t look at me while I play it.']] },
        { text: 'What was that song?', score: 'okay', reply: [['Theo', 'Nothing. A thing. It doesn\'t have a name yet. Anyway! Welcome to the building.']] },
        { text: 'Kind of late for guitar, no?', score: 'bad', reply: [['Theo', 'Right. Yeah. Sorry. I\'ll... go.']] },
      ] },
    },
    2: {
      title: 'The Notebook',
      lines: [
        ['', 'Theo hands you a beat-up composition notebook, then immediately tries to take it back.'],
        ['Theo', 'Lyrics. Don\'t read the early stuff. Or the middle stuff. Maybe just page forty.'],
        ['', 'Page forty is about leaving a hometown and not being sure if you left it or it left you.'],
      ],
      choice: { options: [
        { text: 'This one hit me. I just moved here. It\'s exactly that.', score: 'great', reply: [['Theo', 'Yeah? ...Yeah. I wrote it my first year here. I didn\'t think it worked for anyone else.']] },
        { text: 'It\'s good. Maybe the second verse is a bit long?', score: 'bad', reply: [['Theo', 'Right. No, totally. I knew that. I\'ll cut it.'], ['', 'He closes the notebook a little too fast.']] },
        { text: 'You wrote all of these?', score: 'okay', reply: [['Theo', 'Twelve years of them. Most are terrible. Some are only bad.']] },
      ] },
    },
    3: {
      title: 'The Radio',
      lines: [
        ['', 'A song comes on at Spin Cycle. Theo turns it off so fast he knocks over a display.'],
        ['Theo', 'That\'s Jules. We had a band. Six years. She moved to LA and now she\'s on the radio and I\'m... alphabetizing jazz.'],
        ['Theo', 'Sorry. I don\'t usually talk about it.'],
      ],
      choice: { options: [
        { text: 'You don\'t have to be over it. I\'m here if you want to talk.', score: 'great', reply: [['Theo', '...She wrote that song in my kitchen. I\'m not mad she made it. I\'m mad I stayed.'], ['Theo', 'Thanks for not telling me to "use it." Everyone says that.']] },
        { text: 'Her song is kind of mid, honestly.', score: 'okay', reply: [['Theo', 'Ha. It\'s not. But thank you. That\'s a very loyal lie.']] },
        { text: 'You should\'ve gone with her.', score: 'bad', reply: [['Theo', 'Yeah. I know. Thanks.']] },
      ] },
    },
    4: {
      title: 'Thursday',
      lines: [
        ['', 'Open mic night. Theo announces every act. When the list runs out, someone yells "Theo, you play!"'],
        ['', 'He laughs it off, but his hand is shaking on the mic. He finds you in the crowd.'],
        ['', 'He doesn\'t play. Afterwards, outside:'],
        ['Theo', 'I chickened out. Again. Eight years. Go ahead, say it.'],
      ],
      choice: { options: [
        { text: 'You\'ll do it when you\'re ready. And I\'ll be there when you do.', score: 'great', reply: [['Theo', '...You keep saying stuff like that. I\'m starting to believe it.']] },
        { text: 'Next week, for sure.', score: 'okay', reply: [['Theo', 'Sure. Next week. Like the last four hundred.']] },
        { text: 'Dude, you said you\'d play tonight.', score: 'bad', reply: [['Theo', 'Yeah. I know what I said.']] },
      ] },
    },
    5: {
      title: 'The Stairwell',
      lines: [
        ['', 'You find Theo sitting in the stairwell, head between his knees, breathing too fast.'],
        ['Theo', 'Lantern asked if I want a fifteen-minute slot. Real slot. With my name. I said yes and then my whole body said no.'],
      ],
      choice: { options: [
        { text: 'Sit down next to him. "Breathe with me. In for four."', score: 'great', reply: [['', 'Four in. Four out. It takes ten minutes. He doesn\'t let go of your sleeve the whole time.'], ['Theo', '...Okay. Okay. I can still say yes. Right?']] },
        { text: '"You don\'t have to do it if you don\'t want to."', score: 'okay', reply: [['Theo', 'I know. That\'s the problem. I do want to.']] },
        { text: '"It\'s just fifteen minutes. You\'ll be fine."', score: 'bad', reply: [['Theo', 'Please don\'t "just" this. Not right now.']] },
        { text: '💗 Take my hand. I\'m not going anywhere.', score: 'great', flirt: true, reply: [['', 'He takes it. He holds on long after his breathing settles.'], ['Theo:blush', '...Sorry. Your hand\'s just. Really steadying.']] },
      ] },
    },
    6: {
      title: 'One Song',
      lines: [
        ['', 'Thursday. Theo puts his own name at the bottom of the list. He plays one song. Page forty.'],
        ['', 'His voice cracks on the bridge. He keeps going. The room goes very quiet, then very loud.'],
        ['Theo', 'I did it. I did it, right? That happened?'],
      ],
      choice: { options: [
        { text: 'You did. I\'m so proud of you.', score: 'great', reply: [['Theo', 'Stop. Don\'t. I\'m going to cry at the bar. ...I\'m crying at the bar.']] },
        { text: 'Your voice cracked, but nobody cared.', score: 'okay', reply: [['Theo', 'It cracked?? Oh no. ...Wait, nobody cared? Okay. Okay!']] },
        { text: 'Now do a full set!', score: 'bad', reply: [['Theo', 'Can I... have like one night first?']] },
      ] },
    },
    7: {
      title: 'Harmony',
      lines: [
        ['Theo', 'Okay. Big ask. Huge. The song I\'m working on needs a second voice. A real one, on stage, Thursday.'],
        ['Theo', 'I don\'t want a professional. I want you. You\'re the reason I\'m doing any of this.'],
      ],
      choice: { options: [
        { text: 'Let\'s do it. If you can, I can.', score: 'great', reply: [['', 'You\'re terrible at rehearsal and great on the night. He keeps looking over at you mid-song, grinning.']] },
        { text: 'I\'ll try, but I might freeze.', score: 'okay', reply: [['Theo', 'Then we freeze together. That\'s still a duet.']] },
        { text: 'I don\'t think I\'m the right person.', score: 'bad', reply: [['Theo', 'Oh. Right. No, that\'s fine. Sorry I asked.']] },
        { text: '💗 For you? I\'d sing in front of the whole city.', score: 'great', flirt: true, reply: [['Theo:blush', 'Okay, don\'t say things like that right before I have to write a bridge.'], ['', 'The bridge he writes that night is the best part of the song.']] },
      ] },
    },
    8: {
      title: 'Jules Calls',
      lines: [
        ['', 'Theo shows you his phone. A text from Jules: "heard you\'re playing again. want to write something together? I\'m in town next month."'],
        ['Theo', 'Six years of nothing and now she wants to write. I don\'t know if I\'m flattered or furious.'],
      ],
      choice: { options: [
        { text: 'What do YOU want? Not what you think you should want.', score: 'great', reply: [['Theo', '...I want to say yes. And I want her to hear the songs I wrote without her. Both. Is that allowed?'], ['', 'It is. You tell him so.']] },
        { text: 'You should definitely say yes. Huge opportunity.', score: 'okay', reply: [['Theo', 'Maybe. It\'s just... complicated.']] },
        { text: 'Ignore her. She left you.', score: 'bad', reply: [['Theo', 'She didn\'t leave me. I stayed. That\'s the whole thing.']] },
      ] },
    },
    9: {
      title: 'The Headline',
      lines: [
        ['Theo', 'The Lantern offered me a full night. Headline. My name on the chalkboard outside. Forty-five minutes.'],
        ['Theo', 'I\'m going to say no. It\'s too soon. Right? It\'s too soon.'],
        ['', 'He\'s looking at you like he wants you to agree. Or like he desperately doesn\'t.'],
      ],
      choice: { options: [
        { text: 'I\'ll be in the front row. Whatever you decide.', score: 'great', reply: [['Theo', '...Front row. You promise?'], ['', 'You promise. He texts the Lantern back before you\'ve finished your drink.']] },
        { text: 'It\'s not too soon. You\'re ready.', score: 'okay', reply: [['Theo', 'You can\'t know that. ...But I like that you think so.']] },
        { text: 'If you say no, you\'ll regret it forever.', score: 'bad', reply: [['Theo', 'Wow. No pressure. Thanks.']] },
      ] },
    },
    10: {
      title: '4B',
      lines: [
        ['', 'The Lantern is packed. Theo\'s name is on the chalkboard outside, spelled right.'],
        ['', 'Forty-five minutes. Then the last song.'],
        ['Theo', 'This one\'s new. It\'s about a building with a broken roof door, and someone who moved in across the hall.'],
        ['Theo', 'It\'s called "4B."'],
        ['', 'After, on the roof, he hands you the notebook. The first page now says "for {name}."'],
      ],
      choice: { options: [
        { text: 'You were incredible.', score: 'great', reply: [['Theo', 'We were. I just played the guitar.']] },
        { text: 'Play it again. Just for me.', score: 'great', reply: [['', 'He does. Quieter this time. The city hums along.']] },
        { text: 'I can\'t believe you named a song after my apartment.', score: 'great', reply: [['Theo', 'Your apartment. Our hallway. Same thing, really.']] },
      ] },
    },
  },
  moments: [
    { id: 'theo_set', date: '2029-09-29', slot: 'evening', minRank: 5, name: 'Theo\'s first real set', place: 'The Lantern', points: 10,
      lines: [
        ['', 'Fifteen minutes, five songs, one broken string. Theo plays every one of them.'],
        ['Theo', 'You came! You actually came. I looked up and you were there and I just... kept going.'],
      ] },
  ],
  romanceable: true,
  interestedIn: ['woman', 'man', 'nonbinary'],
  romance: {
    busy: [],
    confess: {
      text: '💗 Theo, I\'ll be in the front row. And I\'d like to be more than your neighbor.',
      reply: [
        ['Theo:surprised', 'You... wait. You mean...'],
        ['Theo:blush', 'I wrote four songs about you. Four. I was going to take that to my grave.'],
        ['Theo:happy', 'Yes. Yes, okay, yes. Sorry. Yes.'],
      ],
      warm: [['Theo:happy', 'I mean. You held my hand in a stairwell for ten minutes. I had a feeling. I just didn\'t trust it.']],
    },
    confessLater: [
      ['', 'The roof. Theo\'s tuning the guitar he\'s already tuned twice.'],
      ['Theo', 'You\'ve been quiet all night. Did I do something?'],
    ],
    scene10: {
      title: '4B',
      lines: [
        ['@cg', 'theo-rank10'],
        ['', 'The Lantern is packed. Theo\'s name is on the chalkboard outside, spelled right.'],
        ['', 'Forty-five minutes. Then the last song.'],
        ['Theo', 'This one\'s new. It\'s about a building with a broken roof door, and someone who moved in across the hall.'],
        ['Theo:blush', 'They\'re in the front row. Hi. It\'s called "4B."'],
        ['', 'After, on the roof, he hands you the notebook. The first page now says "for {name}, who I love, obviously."'],
      ],
      choice: { options: [
        { text: 'I love you too. Obviously.', score: 'great', reply: [['Theo:happy', 'Okay. Okay. I\'m going to need to write about five more songs now.']] },
        { text: 'Play it again. Just for me.', score: 'great', reply: [['', 'He does. Quieter this time. Halfway through he stops playing and kisses you instead.']] },
        { text: 'You told a whole bar you love me.', score: 'great', reply: [['Theo:blush', 'I told a whole bar a SONG. The song told them. It\'s different. It\'s not different.']] },
      ] },
    },
    ending: 'Theo plays his own songs now, in front of people, on purpose. The last one every night is still "4B," and he still looks at you when he sings it.',
    dateLoves: ['records_booth', 'stargaze', 'lantern'],
    dateHates: ['nightmarket'],
    dateLoveLine: ['Theo:happy', 'This is my favorite thing we\'ve done. I\'m writing it down before I forget it.'],
    dateHateLine: ['Theo', 'Sorry. Crowds. I\'m okay. I\'m mostly okay. Can we find a corner?'],
    dateLines: {
      records_booth: [['Theo:happy', 'I\'ve wanted to bring someone in here for a year. Then I thought: not someone. You.']],
      stargaze: [['Theo', 'Our roof. I\'m saying "our" now. Is that okay? That\'s okay.']],
      lantern: [['Theo', 'It\'s weird being here and not on the stage. Good weird. I get to look at you instead of my shoes.']],
    },
    dateGeneric: [
      [['Theo', 'I made a playlist for this. Twenty songs. Don\'t look at the titles, they\'re very obvious.']],
      [['Theo:blush', 'I changed my shirt three times. This is the third one. I\'m committed to it now.']],
    ],
    first: [['Theo:blush', 'So that was a first date. I didn\'t throw up once. Personal best.']],
    kiss: [
      ['', 'Outside your door. His door is four feet away. Neither of you moves toward either.'],
      ['Theo:blush', 'I wrote, like, eight versions of this moment. None of them had me this nervous.'],
      ['@cg', 'theo-kiss'],
      ['', 'He kisses you like he\'s afraid you\'ll stop him. You don\'t.'],
    ],
    night: [
      ['Theo:blush', 'Do you... want to come over? Not for the guitar. I mean, the guitar\'s there. But not for the guitar.'],
      ['@fade'],
      ['@cg', 'theo-morning'],
      ['', 'He hums in the morning, making terrible coffee. You recognize the tune. It\'s new. It\'s about you.'],
    ],
    jealous: [
      ['Theo:sad', 'I saw you with {other}. I wasn\'t looking. I just. Saw.'],
      ['Theo', 'I know I\'m a lot. I know I\'m anxious. But I don\'t think I\'m making this one up.'],
      ['Theo:sad', 'Am I?'],
    ],
    breakup: [
      ['Theo:sad', 'I can\'t write anymore. Every song is about waiting for you to text back.'],
      ['Theo', 'I think I need to stop. Just for a while. I\'m sorry. I\'m always sorry.'],
      ['', 'His door clicks shut across the hall. You hear the guitar start, then stop.'],
    ],
    dumped: [
      ['Theo:sad', 'Oh.'],
      ['Theo', 'No, I. I get it. I\'m okay. I\'m going to be okay. I\'m going to go inside now.'],
      ['', 'Four feet of hallway has never felt so long.'],
    ],
    breakupText: 'I\'m going to keep my door shut for a bit. It\'s not you. It\'s mostly not you.',
    missText: 'Haven\'t heard your door in days. I\'m not listening for it. I am listening for it.',
    sweetTexts: ['Left something on your doormat. It\'s a song. On a napkin. Don\'t read it in front of me.', 'Can\'t sleep. Thinking about you. That\'s it, that\'s the text.', 'The roof door finally got fixed. I kind of miss it sticking.'],
    yesTexts: ['{spot}, {when}?? Yes. Okay. Yes. I\'m calm.', 'A date. With you. {when}. I\'m going to change my shirt three times.'],
    stoodUpText: 'I waited. It\'s fine. I wrote a song about it. It\'s not a good song.',
    cancelText: 'Oh. Okay. Totally fine. Next time.',
    birthdayText: 'It\'s my birthday. I\'m not doing anything. Except, maybe, you? Doing something with you, I mean. Not. You know what I mean.',
    secretDate: [['Theo', 'This is a little... I mean. Aren\'t you with someone? I don\'t want to be a song someone else writes.']],
  },
  ending: 'Theo plays his own songs now, in front of people, on purpose.',
});
