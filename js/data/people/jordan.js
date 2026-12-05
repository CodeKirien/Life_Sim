// Jordan Hale: nonbinary street photographer (they/them). Notices everything. Wants you to look up from your phone and actually see.
window.LS = window.LS || { data: {} };
(LS.data.people = LS.data.people || []).push({
  id: 'jordan', name: 'Jordan Hale', short: 'Jordan', title: 'The Photographer', color: '#5fd3ff',
  bio: 'Shoots strangers on the street with a film camera older than they are. Has had nine gallery rejections this year and framed every one of them. Their mom still thinks it\'s a phase.',
  birthday: '2029-10-05',
  gateStat: 'creativity', gates: { 4: 2, 7: 3, 9: 4 },
  spots: [
    { days: [3, 6, 0], slots: ['afternoon'], place: 'Old Harbor District', cost: 0, gains: { creativity: 1 } },
    { days: [5], slots: ['evening'], place: 'Night Market Row', cost: 6, gains: { courage: 1 } },
    { days: [2], slots: ['morning'], place: 'Riverside Path', cost: 0, gains: { fitness: 1 } },
  ],
  free: [{ days: [1, 2], slots: ['evening', 'late'] }, { days: [6, 0], slots: ['evening'] }],
  meetTeaser: 'Old Harbor, cobblestones and warehouse light. Someone is lying flat on the street with a camera, photographing a puddle.',
  loves: ['photowalk', 'thrift', 'museum', 'sketch'],
  likes: ['records', 'newfood', 'pottery', 'run'],
  hates: ['scroll', 'gym', 'budget'],
  inviteTexts: ['The light\'s going to be good {when}. {act}? Bring your eyes.', '{act}, {when}? I need someone to stand in my shots and look confused. You\'re a natural.'],
  readyText: 'Come find me in Old Harbor. I developed a roll. You\'re in it. You should see.',
  gatedText: 'I want to show you something, but you\'d have to see it the way I do. (Needs Creativity {rank}.)',
  stallText: 'I\'ve been shooting a lot of empty corners lately. They used to have you in them.',
  birthdayText: 'Birthday. I\'m 28. My mom texted "maybe this is the year you get a real job." Come take my mind off it?',
  hangouts: [
    { min: 1, lines: [['Jordan', 'See that guy? Third window up. He waters his plants at exactly 4:15 every day. I have forty pictures of him. He has no idea he\'s famous.']] },
    { min: 1, lines: [['', 'Jordan hands you the camera. "Just one frame. Don\'t think. Shoot." You shoot. They grin like you\'ve passed a test.']] },
    { min: 1, lines: [['Jordan', 'Phones are fine. But film makes you choose. Thirty-six frames. You have to actually mean it.']] },
    { min: 4, lines: [['', 'They show you contact sheets on the hood of a car. You find yourself in three of them, laughing at something off frame.']] },
    { min: 4, lines: [['Jordan', 'Gallery number ten said no today. I\'m buying a bigger frame for it. That one deserves a big frame.']] },
    { min: 7, lines: [['', 'You walk Old Harbor at dusk without the camera, for once. Jordan keeps framing things with their fingers anyway.']] },
    { min: 7, lines: [['Jordan', 'My mom called. We talked for twenty minutes. Nobody said "phase." I\'m counting it as a win.']] },
  ],
  scenes: {
    1: {
      title: 'The Puddle',
      lines: [
        ['', 'Old Harbor District. Someone in a paint-splattered jacket is lying face-down on the cobblestones, camera an inch from a puddle.'],
        ['Jordan', 'Don\'t step in it. Please. You\'re in the reflection. Hold still.'],
        ['', 'Click. They roll over and look up at you.'],
        ['Jordan', 'Sorry. You were standing in exactly the right spot. That never happens.'],
      ],
      choice: { options: [
        { text: 'Lie down next to them and look at the puddle too.', score: 'great', reply: [['', 'The puddle has the whole sky in it, and a gull, and the two of you, upside down.'], ['Jordan:happy', 'Oh, you\'re one of THOSE. I\'m Jordan. They/them. Welcome to the puddle.']] },
        { text: 'Ask what the photo is of.', score: 'okay', reply: [['Jordan', 'You, I guess. Upside down. Jordan, they/them. I\'ll show you when it\'s developed.']] },
        { text: 'You know you\'re lying in the street, right?', score: 'bad', reply: [['Jordan', 'Yep. That\'s where the street is.'], ['', 'They go back to the puddle.']] },
      ] },
    },
    2: {
      title: 'Permission',
      lines: [
        ['', 'Jordan photographs a woman laughing at a bus stop. She doesn\'t notice. Jordan lowers the camera, conflicted.'],
        ['Jordan', 'Here\'s the thing I never figured out. The best ones are the ones where they don\'t know. But that\'s also kind of stealing.'],
        ['Jordan', 'What do you think?'],
      ],
      choice: { options: [
        { text: 'Go show her. Ask if she wants it.', score: 'great', reply: [['', 'Jordan goes. The woman looks at the screen, then at Jordan, then bursts into tears. Good tears. They exchange emails.'], ['Jordan', '...She hasn\'t seen herself laugh in years. She said that. Out loud.']] },
        { text: 'It\'s art. That\'s what street photography is.', score: 'okay', reply: [['Jordan', 'Maybe. That\'s what the books say. The books didn\'t meet her.']] },
        { text: 'Delete it. It\'s creepy.', score: 'bad', reply: [['Jordan', 'Wow. Okay. I mean, I asked.'], ['', 'They don\'t delete it.']] },
      ] },
    },
    3: {
      title: 'Thirty-Six Frames',
      lines: [
        ['', 'Jordan puts a cheap film camera in your hands. One roll. Thirty-six frames.'],
        ['Jordan', 'Your assignment: the city, but only things nobody else would photograph. Go.'],
        ['', 'Three hours later, you\'ve shot thirty-five. One left. Jordan is waiting.'],
      ],
      choice: { options: [
        { text: 'Turn around and take the last one of Jordan.', score: 'great', reply: [['Jordan:surprised', 'Oh. Oh, that\'s cheating. That\'s... really good cheating.'], ['', 'When it\'s developed, it\'s the best photo on the roll. They make you sign it.']] },
        { text: 'A pigeon eating a whole croissant.', score: 'okay', reply: [['Jordan', 'Classic. Strong pigeon energy. Solid B.']] },
        { text: 'The skyline at sunset.', score: 'bad', reply: [['Jordan', 'Every person in this city has that photo. You had one frame left and you used it on a postcard.']] },
      ] },
    },
    4: {
      title: 'Nine Rejections',
      lines: [
        ['', 'Jordan\'s apartment. One wall is covered in framed rejection letters. Nine of them.'],
        ['Jordan', 'Number ten came today. I don\'t know if I\'m going to frame this one.'],
        ['Jordan', 'Maybe my mom\'s right. Maybe this is just an expensive hobby with a sad wall.'],
      ],
      choice: { options: [
        { text: 'Ask to see the photos they submitted. All of them.', score: 'great', reply: [['', 'You go through them one by one. Halfway through you stop and point at a picture of the plant guy in the window.'], ['Jordan', '...That one\'s not in the submission. That one\'s just mine.'], ['Jordan', 'Huh. Maybe that\'s the problem. I\'m sending them the ones I think they want.']] },
        { text: 'Ten is nothing. Famous artists got hundreds.', score: 'okay', reply: [['Jordan', 'Yeah, yeah. Survivor bias. I know. Thanks, though.']] },
        { text: 'Maybe take a break from submitting for a while.', score: 'bad', reply: [['Jordan', 'You sound like my mom.']] },
      ] },
    },
    5: {
      title: 'Mom',
      lines: [
        ['', 'Night Market Row. Jordan has been looking at their phone for ten minutes without shooting anything.'],
        ['Jordan', 'My mom\'s visiting. Next week. She wants to "see what I do all day." I think she wants to see if I\'ve given up yet.'],
        ['Jordan', 'Should I just... pretend I have a normal job for a week?'],
      ],
      choice: { options: [
        { text: 'Take her on a photo walk. Make her hold the camera.', score: 'great', reply: [['Jordan', '...Make her hold the camera. Make her see what I see.'], ['Jordan:happy', 'That\'s either the best idea anyone\'s had or a disaster. Either way it\'s a good photo.']] },
        { text: 'Just be honest with her about what you do.', score: 'okay', reply: [['Jordan', 'I have been. For six years. It\'s the hearing part she has trouble with.']] },
        { text: 'A week of pretending isn\'t the worst idea.', score: 'bad', reply: [['Jordan', 'I\'ve been pretending for her since I was twelve. I thought you\'d be on my side.']] },
        { text: '💗 If you need a distraction, I\'m very distracting. Ask anyone.', score: 'okay', flirt: true, reply: [['Jordan:blush', 'I don\'t need to ask anyone. I\'ve got forty frames of evidence.'], ['', 'They take your photo. You\'re laughing in it. They don\'t show it to you.']] },
      ] },
    },
    6: {
      title: 'Golden Hour',
      lines: [
        ['', 'The roof of an abandoned warehouse in Old Harbor. Jordan knows the guy who has the key. Of course they do.'],
        ['Jordan', 'Golden hour. Fifteen minutes where everything in the city looks like it\'s been forgiven.'],
        ['', 'They\'re shooting fast. Then they stop, and just hand you the camera.'],
        ['Jordan', 'You. You take the last ten minutes. I want to see what you see.'],
      ],
      choice: { options: [
        { text: 'Take photos of the city, and one of Jordan in the light.', score: 'great', reply: [['Jordan', 'You keep doing that. Turning the camera around.'], ['Jordan', 'Nobody turns the camera around on me. I don\'t know what I look like when I\'m happy.']] },
        { text: 'Take the classic skyline shots. They\'re classic for a reason.', score: 'okay', reply: [['Jordan', 'Fair. The city earned it tonight.']] },
        { text: 'Hand it back. You\'d rather just watch.', score: 'bad', reply: [['Jordan', 'Oh. Okay. Sure.'], ['', 'They shoot the rest alone. It\'s quieter than before.']] },
      ] },
    },
    7: {
      title: 'The Proposal',
      lines: [
        ['Jordan', 'Kiln & Co. wants to give me their back room for a show. One month. My show. My photos. Not the ones I think people want.'],
        ['Jordan', 'Problem: I have to pick thirty. Out of four thousand. And write an artist statement. I hate artist statements. They\'re lies with fonts.'],
      ],
      choice: { options: [
        { text: 'Don\'t write a statement. Write a list of the people in the photos.', score: 'great', reply: [['Jordan', '...Names. Where it was taken. What they were doing. Nothing else.'], ['Jordan:happy', 'That\'s not a statement. That\'s a guest list. That\'s perfect.']] },
        { text: 'Pick your thirty favorites and stop overthinking.', score: 'okay', reply: [['Jordan', 'My thirty favorites are all the plant guy. That\'s not a show. That\'s a restraining order.']] },
        { text: 'Just use AI to write the statement.', score: 'bad', reply: [['Jordan', 'I\'m going to pretend you didn\'t say that. Out of love.']] },
        { text: '💗 Thirty photos. Can one of them be the one you won\'t show me?', score: 'great', flirt: true, reply: [['Jordan:blush', '...You noticed that. Of course you noticed that.'], ['Jordan', 'Maybe. If it\'s the last one on the wall. Where you have to walk the whole show to get to it.']] },
      ] },
    },
    8: {
      title: 'The Walk',
      lines: [
        ['', 'Jordan\'s mom is visiting. You\'re all three in Old Harbor. Jordan\'s mom is holding the camera, horrified.'],
        ['Jordan\'s mom', 'I don\'t know what to take a picture OF. There\'s nothing here. It\'s a street.'],
        ['', 'Jordan looks at you. Help.'],
      ],
      choice: { options: [
        { text: 'Point out the plant guy in the window. Tell her to wait for 4:15.', score: 'great', reply: [['', '4:15. The plant guy appears with his watering can. Jordan\'s mom takes the photo. Then she gasps.'], ['Jordan\'s mom', 'He does that every day? ...Jordan. Is this what you do? You wait for people to be beautiful?'], ['Jordan', '...Yeah, Mom. That\'s what I do.']] },
        { text: 'Tell her to photograph Jordan.', score: 'okay', reply: [['', 'She does. Jordan squirms. It\'s a sweet photo, slightly blurry.']] },
        { text: 'Tell her Jordan\'s really talented, she should be proud.', score: 'bad', reply: [['Jordan\'s mom', 'I know they\'re talented. Talented doesn\'t pay rent.'], ['', 'Jordan stops talking for the rest of the walk.']] },
      ] },
    },
    9: {
      title: 'Hanging the Show',
      lines: [
        ['', 'Kiln & Co., the night before the opening. Twenty-nine photos are on the wall. One spot is empty.'],
        ['Jordan', 'I can\'t pick the last one. I\'ve got two. One\'s the best photo I\'ve ever taken. One\'s the most honest.'],
        ['', 'They hold up both. The first is the woman laughing at the bus stop. The second is you, on the warehouse roof, in the light.'],
      ],
      choice: { options: [
        { text: 'The honest one. Whatever it costs.', score: 'great', reply: [['Jordan', '...Yeah. Yeah, it was always going to be that one.'], ['', 'They hang it. They step back. They don\'t say anything for a long time.']] },
        { text: 'The best one. It\'s a show. Lead with your strongest.', score: 'okay', reply: [['Jordan', 'Strongest. Sure. That\'s what a professional would do.']] },
        { text: 'Why not neither? Leave the space empty. Artsy.', score: 'bad', reply: [['Jordan', 'An empty space is a cop-out. I know. I\'ve used it before.']] },
      ] },
    },
    10: {
      title: 'Harbor Light',
      lines: [
        ['', 'Opening night of "Harbor Light: Thirty People Who Didn\'t Know." The back room of Kiln & Co. is packed.'],
        ['', 'The plant guy came. He brought his whole family. He\'s pointing at his photo and telling everyone "that\'s me."'],
        ['', 'Jordan\'s mom is in the corner, holding a wine glass, looking at every single photo. Twice.'],
        ['Jordan', 'Someone from the Harbor City Museum asked about acquiring three of them. Three. For the permanent collection.'],
      ],
      choice: { options: [
        { text: 'Turn the camera around one more time. Take Jordan\'s picture right now.', score: 'great', reply: [['', 'Click. They\'re laughing, crying a little, wine in hand, surrounded by everyone they ever noticed.'], ['Jordan:happy', 'Oh. That\'s what I look like happy. Huh.']] },
        { text: 'Go tell your mom.', score: 'great', reply: [['', 'Jordan goes. Their mom hugs them for a long time. Over Jordan\'s shoulder, she mouths "thank you" at you.']] },
        { text: 'You did it.', score: 'great', reply: [['Jordan', 'Thirty-six frames. I used them all. One of them was you.']] },
      ] },
    },
  },
  moments: [
    { id: 'jordan_zine', date: '2029-07-21', slot: 'evening', minRank: 4, name: 'Jordan\'s zine launch', place: 'Old Harbor District', points: 9,
      lines: [
        ['', 'A photocopied zine called PUDDLES, stapled by hand. Jordan is selling them out of a milk crate for three dollars.'],
        ['Jordan', 'You came! Page 14. Don\'t look at page 14. Okay, look.'],
        ['', 'Page 14 is you, upside down, in a puddle, the day you met. The caption says "the right spot."'],
      ] },
  ],
  romanceable: true,
  interestedIn: ['woman', 'man', 'nonbinary'],
  romance: {
    busy: [{ days: [3, 6, 0], slots: ['afternoon'] }],
    confess: {
      text: '💗 Hang the honest one. And let me stand next to it at the opening. As yours.',
      reply: [
        ['Jordan:surprised', '...'],
        ['Jordan', 'I\'ve been taking pictures of you for eight months because I couldn\'t figure out how to say it.'],
        ['Jordan:blush', 'Yes. As mine. I\'m going to need to retitle the show.'],
      ],
      warm: [['Jordan:happy', 'You kept turning the camera around. Nobody does that unless they want to be seen back.']],
    },
    confessLater: [
      ['', 'The darkroom in Jordan\'s closet. Red light. A photo of you floating in the tray, slowly appearing.'],
      ['Jordan', 'You\'re quiet. You\'re never quiet in here. What\'s up?'],
    ],
    scene10: {
      title: 'Harbor Light',
      lines: [
        ['@cg', 'jordan-rank10'],
        ['', 'Opening night of "Harbor Light: Thirty People Who Didn\'t Know, and One Who Did." The back room of Kiln & Co. is packed.'],
        ['', 'The plant guy came, with his whole family. Jordan\'s mom is in the corner, looking at every single photo. Twice.'],
        ['', 'At the end of the room, the last photo: you, on the warehouse roof, in the light. The card next to it just says your name.'],
        ['Jordan:blush', 'People keep asking who you are. I keep saying "mine." I\'m sorry. I\'m not sorry.'],
      ],
      choice: { options: [
        { text: 'Take Jordan\'s hand. "Yours."', score: 'great', reply: [['Jordan:happy', 'Okay. Okay. Somebody take a picture of this. No. Nobody. This one\'s just ours.']] },
        { text: 'I love you, you know that?', score: 'great', reply: [['Jordan:happy', 'I know. It\'s in thirty-six frames. I love you too. That\'s in about four hundred.']] },
        { text: 'Turn the camera around. One more.', score: 'great', reply: [['', 'Click. Two of you this time. It\'s blurry. It\'s perfect. It goes on the fridge, not the wall.']] },
      ] },
    },
    ending: 'Jordan\'s photos hang in the Harbor City Museum now. The one on their fridge at home is better.',
    dateLoves: ['museum_night', 'riverwalk', 'records_booth'],
    dateHates: ['dinner_home'],
    dateLoveLine: ['Jordan:happy', 'I didn\'t take a single photo. I didn\'t want to miss any of it.'],
    dateHateLine: ['Jordan', 'Inside, all night? I\'m twitchy. There\'s a sunset happening somewhere without me.'],
    dateLines: {
      museum_night: [['Jordan', 'My photos are going to be in here one day. I\'m saying it out loud so it counts.']],
      riverwalk: [['Jordan', 'The light off the water does a thing at this time. Look. No, look at it, not at me. Okay, look at me.']],
      records_booth: [['Jordan:happy', 'Album covers are the best photography nobody talks about.']],
    },
    dateGeneric: [
      [['Jordan', 'I left the camera at home. On purpose. This is a big deal for me. Notice it.']],
      [['Jordan:blush', 'I brought the camera. I\'m only going to take one photo. You\'ll know when.']],
    ],
    first: [['Jordan:blush', 'I took one photo tonight. You weren\'t looking. You\'ll see it when it\'s developed. It\'s good.']],
    kiss: [
      ['', 'Under the one streetlight in Old Harbor that flickers.'],
      ['Jordan', 'I\'ve been framing this shot in my head for months. Bad composition. Too close.'],
      ['@cg', 'jordan-kiss'],
      ['', 'They close the gap anyway. Nobody photographs it. That\'s the point.'],
    ],
    night: [
      ['Jordan:blush', 'My place has a darkroom in the closet and the best light in the morning. Stay and see it.'],
      ['@fade'],
      ['@cg', 'jordan-morning'],
      ['', 'The morning light comes through the window exactly the way they promised. They don\'t reach for the camera. They reach for you.'],
    ],
    jealous: [
      ['Jordan:angry', 'I take pictures for a living. I see things. I saw you with {other}.'],
      ['Jordan', 'I\'ve spent my whole life noticing what people aren\'t saying. Don\'t make me notice it with you.'],
      ['Jordan:sad', 'Just tell me what I\'m looking at.'],
    ],
    breakup: [
      ['Jordan:sad', 'I went through every photo of us. I can see it. Somewhere in the summer you stopped looking back at the camera.'],
      ['Jordan', 'I think I\'m done waiting for you to look up.'],
    ],
    dumped: [
      ['Jordan:sad', 'Oh. Right.'],
      ['Jordan', 'I\'m going to go for a walk. A long one. I\'ll probably take some really good photos. Sad ones are always better.'],
      ['', 'They don\'t raise the camera once while you can see them.'],
    ],
    breakupText: 'I took down the photo of you from the wall. I didn\'t throw it out. I just can\'t look at it yet.',
    missText: 'Haven\'t shot you in ten days. My roll\'s all strangers now. I miss my favorite subject.',
    sweetTexts: ['Developed a roll. You\'re in eleven of them. That\'s a statistically worrying number.', 'Saw a dog wearing boots and thought of you. Not because you\'re a dog. Because you\'d have loved it.', 'The plant guy waved at me today. Six years. I almost cried. I wanted you to know first.'],
    yesTexts: ['{spot}, {when}. I\'ll be there. Camera or no camera. Probably camera.', 'Date. {when}. Wearing the jacket without the paint on it. Okay, less paint.'],
    stoodUpText: 'I waited. Got some good shots of an empty chair. Not the series I wanted.',
    cancelText: 'Okay. I\'ll go shoot the sunset alone. It\'s fine. It\'s a good sunset.',
    birthdayText: 'Birthday. Mom sent a card. It said "proud of you." First time. Come see it.',
    secretDate: [['Jordan', 'You\'re with someone, right? I\'ve seen you two. I don\'t want to be the thing outside the frame.']],
  },
  ending: 'Jordan\'s photos hang in the Harbor City Museum now. Their mom tells everyone at church.',
});
