// Marcus Bell: gym regular, bus mechanic, single dad. Early on, he deflects with jokes and wants you to joke back.
// Once he trusts you (Rank 4+), he needs you to call him out. When it's about his daughter (Rank 8), he needs support.
window.LS = window.LS || { data: {} };
(LS.data.people = LS.data.people || []).push({
  id: 'marcus', name: 'Marcus Bell', short: 'Marcus', title: 'The Gym Regular', color: '#7aa8ff',
  bio: 'Bus mechanic by day, gym fixture by dawn. Played semi-pro ball overseas until his knee said no. Has a nine-year-old named Kiara and a joke for every feeling.',
  birthday: '2029-05-19',
  gateStat: 'fitness', gates: { 4: 2, 7: 3, 9: 4 },
  spots: [
    { days: [1, 3, 5], slots: ['morning'], place: 'Ironside Gym', cost: 6, gains: { fitness: 1 } },
    { days: [2, 4], slots: ['evening'], place: 'Dellwood Rec Center (open gym)', cost: 0, gains: { fitness: 1 } },
    { days: [6], slots: ['afternoon'], place: 'Dellwood Courts', cost: 0, gains: { fitness: 1 }, seasons: ['Spring', 'Summer', 'Fall'] },
    { days: [6], slots: ['afternoon'], place: 'Dellwood Rec Center gym', cost: 0, gains: { fitness: 1 }, seasons: ['Winter'] },
  ],
  free: [{ days: [2, 4], slots: ['evening'] }, { days: [0], slots: ['afternoon', 'evening'] }],
  meetTeaser: 'Ironside Gym. A big guy in a knee brace is coaching strangers who didn\'t ask to be coached.',
  loves: ['gym', 'basketball', 'run', 'cook', 'skate'],
  likes: ['newfood', 'climbing', 'horror', 'swim'],
  hates: ['thrift', 'pottery', 'museum'],
  inviteTexts: ['{act} {when}. Kiara\'s with her mom. Don\'t leave me alone with my thoughts.', 'Yo. {act}? {when}? I\'ll even let you win.'],
  readyText: 'You got a minute soon? Need to talk to somebody. Not a joke this time.',
  gatedText: 'I\'d ask you to train with me but you\'d get hurt. Not playing. Get your legs under you first. (Needs Fitness {rank}.)',
  stallText: 'Gym\'s been missing you. And by gym I mean me. And by me I mean the squat rack.',
  birthdayText: '35 today. Kiara made me a card that says "happy birthday old man." She\'s not wrong.',
  hangouts: [
    { min: 1, lines: [['Marcus', 'Knees over toes. No. Over. There you go. Look at you, almost an athlete.']] },
    { min: 1, lines: [['', 'Marcus tells you about a bus engine that caught fire "in a very personal way." You laugh until you have to stop lifting.']] },
    { min: 1, lines: [['Marcus', 'Kiara wants a dog. I said when you can do ten push-ups. She\'s at eight. I\'m scared.']] },
    { min: 4, lines: [['Marcus', 'Did my PT exercises. All of them. Don\'t look at me like that, I\'m serious.']] },
    { min: 4, lines: [['', 'You shoot free throws until the court lights flicker on. He talks about Kiara\'s science fair the whole time.']] },
    { min: 7, lines: [['Marcus', 'Coach Bell. Say it out loud. ...Yeah, it sounds weird to me too.']] },
    { min: 7, lines: [['', 'He shows you a video of Kiara\'s team running a play he drew on a napkin. He\'s watched it fifty times.']] },
  ],
  scenes: {
    1: {
      title: 'Spotter',
      lines: [
        ['', 'You\'re mid-rep and losing. A big hand catches the bar.'],
        ['Marcus', 'Whoa, whoa. You were about to fold up like a lawn chair, friend.'],
        ['Marcus', 'Marcus. I\'m here every Monday, Wednesday, Friday. I\'m like a gym ghost. With better knees. Well. One better knee.'],
      ],
      choice: { options: [
        { text: 'Lawn chairs are very sturdy, actually. Thanks for the save.', score: 'great', reply: [['Marcus', 'HA. Okay. Okay, I like you. Same time Wednesday, lawn chair.']] },
        { text: 'Thanks. I didn\'t really need help, though.', score: 'okay', reply: [['Marcus', 'Sure, sure. Bar was just resting on your neck for fun.']] },
        { text: 'I had it. Don\'t touch my bar.', score: 'bad', reply: [['Marcus', 'My bad. Won\'t happen again.'], ['', 'He walks off. It is very obvious you did not have it.']] },
      ] },
    },
    2: {
      title: 'Kiara',
      lines: [
        ['', 'Marcus shows you his phone lock screen: a girl in a basketball jersey four sizes too big.'],
        ['Marcus', 'Kiara. Nine. Smarter than me, faster than me, meaner than me. I\'m so proud.'],
        ['Marcus', 'I fix buses during the day. She thinks that\'s the coolest job in the world. I\'m not correcting her.'],
      ],
      choice: { options: [
        { text: 'Fixing buses IS the coolest job. You keep the whole city moving.', score: 'great', reply: [['Marcus', 'Oh, you get it. You get it. Okay, I\'m telling her you said that.']] },
        { text: 'She\'s adorable.', score: 'okay', reply: [['Marcus', 'Don\'t tell her that. She\'ll make you pay for it.']] },
        { text: 'You never wanted to do something bigger?', score: 'bad', reply: [['Marcus', 'Bigger than buses? Nah. ...Gotta finish my set.']] },
      ] },
    },
    3: {
      title: 'The Brace',
      lines: [
        ['', 'You finally ask about the knee brace.'],
        ['Marcus', 'This? Oh, I got in a fight with a staircase in Lisbon. The staircase won.'],
        ['', 'There\'s a story under the joke. He\'s waiting to see if you push.'],
      ],
      choice: { options: [
        { text: 'Lisbon\'s got aggressive staircases. Famous for it.', score: 'great', reply: [['Marcus', '...Ha. Yeah. Played over there for a bit. Semi-pro. Another time, yeah?'], ['', 'He means it. Another time.']] },
        { text: 'Does it still hurt?', score: 'okay', reply: [['Marcus', 'Only when it rains. Or when I think about it. Mostly when it rains.']] },
        { text: 'Come on. What really happened?', score: 'bad', reply: [['Marcus', 'That IS what happened. Drop it, man.']] },
      ] },
    },
    4: {
      title: 'Hard Foul',
      lines: [
        ['', 'Pickup game. A teenager fouls Marcus hard. Marcus gets right in the kid\'s face, yelling.'],
        ['', 'The kid looks scared. The whole court goes quiet. Marcus walks off and sits on the bench, breathing hard.'],
        ['Marcus', 'What? He fouled me.'],
      ],
      choice: { options: [
        { text: 'That was a lot, man. He\'s like sixteen.', score: 'great', reply: [['Marcus', '...Yeah. Yeah, it was.'], ['', 'He gets up and goes to apologize. He\'s back ten minutes later, quiet.'], ['Marcus', 'Thanks for not letting me off the hook.']] },
        { text: 'Lighten up, it\'s just pickup.', score: 'okay', reply: [['Marcus', 'Yeah. Just pickup.']] },
        { text: 'Yeah, that kid had it coming.', score: 'bad', reply: [['Marcus', '...Did he, though?'], ['', 'He doesn\'t sound convinced, and now he doesn\'t sound like he trusts you either.']] },
      ] },
    },
    5: {
      title: 'Lisbon',
      lines: [
        ['', 'Late, after the gym closes. Marcus sits on the curb outside.'],
        ['Marcus', 'Lisbon. I was 27. Playoff game, came down on a guy\'s foot. ACL, meniscus, the whole menu.'],
        ['Marcus', 'One second I had a career. Next second I had a bus garage. And I\'ve been mad about it for eight years.'],
      ],
      choice: { options: [
        { text: 'Eight years is a long time to be mad. So what now?', score: 'great', reply: [['Marcus', '"So what now." ...Nobody\'s asked me that. Everyone just says "sorry."'], ['Marcus', 'I don\'t know. But I want to.']] },
        { text: 'I\'m really sorry, Marcus.', score: 'okay', reply: [['Marcus', 'Thanks. Everybody\'s sorry. Me too.']] },
        { text: 'At least you got to play pro at all.', score: 'bad', reply: [['Marcus', 'Wow. Yeah. "At least." Thanks.']] },
        { text: '💗 For what it\'s worth, I\'m glad you ended up here instead.', score: 'okay', flirt: true, reply: [['Marcus:blush', '...Here. On a curb. With you.'], ['Marcus', 'Yeah. Okay. Maybe I am too.']] },
      ] },
    },
    6: {
      title: 'The Flyer',
      lines: [
        ['', 'Marcus hands you a crumpled flyer: KIARA\'S SCHOOL NEEDS A VOLUNTEER BASKETBALL COACH.'],
        ['Marcus', 'Kiara keeps leaving these in my lunchbox. Not my thing. I\'m not a coach. I\'m a mechanic.'],
      ],
      choice: { options: [
        { text: 'You light up every time you talk about the game. Every single time.', score: 'great', reply: [['Marcus', '...Man. Don\'t do that. Don\'t say the true thing.'], ['', 'He flattens the flyer out on his knee. He doesn\'t throw it away.']] },
        { text: 'You\'d be a good coach, I think.', score: 'okay', reply: [['Marcus', 'Maybe. Maybe not.']] },
        { text: 'Fair enough. It\'s a lot of work.', score: 'bad', reply: [['Marcus', 'Right. Yeah. A lot of work.'], ['', 'He crumples the flyer back up.']] },
      ] },
    },
    7: {
      title: 'Homework',
      lines: [
        ['', 'You\'re training together. Marcus winces on every lunge.'],
        ['Marcus', 'It\'s fine. PT gave me exercises but they\'re boring. Rubber bands. I\'m a grown man.'],
      ],
      choice: { options: [
        { text: 'You want to coach kids to do their drills, but you skip yours?', score: 'great', reply: [['Marcus', '...Okay, that\'s cold. That\'s cold and correct.'], ['', 'The next week, he shows you the rubber band. Proudly.']] },
        { text: 'Just be careful with it.', score: 'okay', reply: [['Marcus', 'Always am.'], ['', 'He isn\'t.']] },
        { text: 'You know your body best.', score: 'bad', reply: [['Marcus', 'Exactly.'], ['', 'He limps for a week.']] },
        { text: '💗 Do your rubber bands, Coach. I\'d like you in one piece.', score: 'great', flirt: true, reply: [['Marcus:blush', 'Oh, you\'d LIKE that, huh?'], ['', 'He does the rubber bands. Every single day. He sends you a video of each one.']] },
      ] },
    },
    8: {
      title: 'Moving',
      lines: [
        ['', 'Marcus doesn\'t do a single set. He\'s just sitting on the bench, phone in hand.'],
        ['Marcus', 'Kiara\'s mom got a job in Columbus. She wants to take Kiara. Next year.'],
        ['Marcus', 'I just signed up to coach. I just... I finally had a thing.'],
        ['', 'He\'s not joking. There\'s no joke under this one.'],
      ],
      choice: { options: [
        { text: 'Sit with him. "That\'s awful. I\'m here. We\'ll figure it out."', score: 'great', reply: [['', 'He leans his shoulder into yours. Neither of you says anything for a long time.'], ['Marcus', '...Thanks. For not making it a lesson.']] },
        { text: 'Have you talked to her about it?', score: 'okay', reply: [['Marcus', 'Not yet. I will. I need a minute first.']] },
        { text: 'Okay, but you need to fight for this.', score: 'bad', reply: [['Marcus', 'I know what I need to do. Right now I just need a second.']] },
      ] },
    },
    9: {
      title: 'First Practice',
      lines: [
        ['', 'The rec center gym. Twelve nine-year-olds, twelve basketballs, zero discipline.'],
        ['Marcus', 'Okay, Coach {name}, you\'re on rebound drills. I\'m on... whatever that is.'],
        ['', '"That" is a kid trying to dunk on a ladder. Halfway through, Marcus freezes. A kid is crying. He looks at you.'],
      ],
      choice: { options: [
        { text: 'Run the next drill so he can go sit with the kid.', score: 'great', reply: [['', 'You blow the whistle. Marcus kneels down by the crying kid. Five minutes later, they\'re both laughing.'], ['Marcus', 'We make a good team, lawn chair.']] },
        { text: 'Call out "you got this, coach!"', score: 'okay', reply: [['Marcus', 'Do I, though?! ...Yeah. Okay. Yeah.']] },
        { text: 'Tell the kid to walk it off.', score: 'bad', reply: [['Marcus', 'Whoa. No. We don\'t do that here.']] },
      ] },
    },
    10: {
      title: 'Coach Bell',
      lines: [
        ['', 'Final buzzer. The Dellwood Hornets win their first game ever, 18 to 16. Kiara hit the last basket.'],
        ['', 'Marcus is crying openly in the middle of the court. Kiara is pretending she doesn\'t know him.'],
        ['Marcus', 'Her mom\'s job got pushed back a year. And Columbus has a league. I already looked. I\'ll drive. I\'ll drive every weekend.'],
        ['Marcus', 'Eight years mad. Then you showed up at my gym and folded like a lawn chair.'],
      ],
      choice: { options: [
        { text: 'Coach Bell. It suits you.', score: 'great', reply: [['Marcus', 'Say it again. Nah, don\'t, I\'ll start crying again. Too late.']] },
        { text: 'Kiara\'s going to be unstoppable.', score: 'great', reply: [['Kiara', 'I already AM unstoppable.'], ['Marcus', 'She is. God help us.']] },
        { text: 'You did this. I just showed up.', score: 'great', reply: [['Marcus', 'Showing up was the whole thing, friend. You know that.']] },
      ] },
    },
  },
  moments: [
    { id: 'marcus_kiara', date: '2030-03-09', slot: 'morning', minRank: 6, name: 'Kiara\'s all-star game', place: 'Dellwood Rec Center', points: 10,
      lines: [
        ['', 'The bleachers are full of parents. Marcus is in the front row, standing the whole time.'],
        ['', 'Kiara scores twice and points at the bleachers both times. At her dad. Then, the second time, at you.'],
        ['Marcus', 'You came. Man. You came.'],
      ] },
  ],
  romanceable: true,
  interestedIn: ['woman'],
  romance: {
    busy: [{ days: [1, 2, 3, 4, 5], slots: ['morning'] }, { days: [6], slots: ['morning'] }],
    confess: {
      text: '💗 Coach. After the season, I want to take you out. Just us. No whistle.',
      reply: [
        ['Marcus:surprised', 'Wait. Wait wait wait. Out out? Like a date out?'],
        ['Marcus:blush', 'Man, I\'ve been trying to figure out how to ask you since you folded like a lawn chair. I had a whole speech.'],
        ['Marcus:happy', 'Yes. Yeah. Kiara\'s gonna be unbearable about this.'],
      ],
      warm: [['Marcus:happy', 'Rubber bands every day. For you. You think I do that for anybody?']],
    },
    confessLater: [
      ['', 'The gym after closing. Marcus is wiping down a bench that\'s already clean.'],
      ['Marcus', 'You\'ve got a look. That\'s a "we need to talk" look. Am I benched?'],
    ],
    scene10: {
      title: 'Coach Bell',
      lines: [
        ['@cg', 'marcus-rank10'],
        ['', 'Final buzzer. The Dellwood Hornets win their first game ever, 18 to 16. Kiara hit the last basket.'],
        ['', 'Marcus is crying openly in the middle of the court. Kiara is pretending she doesn\'t know him.'],
        ['Kiara', 'Dad. DAD. Your girlfriend is right there, stop crying.'],
        ['Marcus:blush', 'She\'s allowed to see me cry, Kiara, that\'s the deal.'],
        ['Marcus', 'Her mom\'s job got pushed back a year. Columbus has a league. I already looked. I\'ll drive. And I was thinking, maybe, some weekends... you\'d ride with us.'],
      ],
      choice: { options: [
        { text: 'Every weekend. I\'ll bring the snacks.', score: 'great', reply: [['Marcus:happy', 'The good snacks. Not the healthy ones. Kiara has rules.']] },
        { text: 'I love you, Coach Bell.', score: 'great', reply: [['Marcus:happy', 'Say it again. Nah, don\'t, I\'ll start crying again. Too late.'], ['Kiara', 'GROSS.']] },
        { text: 'Kiara\'s going to be unstoppable.', score: 'great', reply: [['Kiara', 'I already AM unstoppable.'], ['Marcus', 'She is. God help us. Both of you.']] },
      ] },
    },
    ending: 'Marcus stopped being mad and started coaching. Some weekends there are three people in the car to Columbus, and the snacks are the good ones.',
    dateLoves: ['skating', 'bonfire', 'nightmarket'],
    dateHates: ['museum_night'],
    dateLoveLine: ['Marcus:happy', 'See, THIS is a date. Moving around. Being dumb. Love it.'],
    dateHateLine: ['Marcus', 'It\'s nice. It\'s nice! I just keep wanting to touch stuff and there\'s a guard.'],
    dateLines: {
      skating: [['Marcus', 'Pro athlete, folks. Watch this. Watch me. Don\'t watch me.']],
      bonfire: [['Marcus:happy', 'Kiara\'s at her mom\'s this weekend. Which means I\'m allowed to have fun past nine.']],
      nightmarket: [['Marcus', 'I\'m gonna eat one of everything and you can\'t stop me. Knee\'s fine. Stomach\'s ready.']],
    },
    dateGeneric: [
      [['Marcus', 'I put on cologne. Kiara said I smell like a department store. Is that bad? Be honest.']],
      [['Marcus:blush', 'Haven\'t been on a real date in, like, nine years. If I\'m rusty, that\'s why.']],
    ],
    first: [['Marcus:blush', 'Okay, report card: A-plus. I\'m giving you the plus. Don\'t tell Kiara I gave out a plus.']],
    kiss: [
      ['', 'He walks you to your door like it\'s 1955.'],
      ['Marcus:blush', 'I\'m gonna be honest, I\'ve been thinking about this since the rec center.'],
      ['@cg', 'marcus-kiss'],
      ['', 'He kisses you carefully, like a man who knows exactly how much he can lift and is being very gentle about it.'],
    ],
    night: [
      ['Marcus:blush', 'Kiara\'s at her mom\'s till Monday. House is quiet. Too quiet, honestly. Wanna fix that?'],
      ['@fade'],
      ['@cg', 'marcus-morning'],
      ['', 'In the morning he makes pancakes in the shape of basketballs. They\'re just circles. He insists.'],
    ],
    jealous: [
      ['Marcus:angry', 'Hey. Heard you were out with {other}. Heard it from three different people. Dellwood\'s small.'],
      ['Marcus', 'I got a kid who watches everything I do. I can\'t bring someone into her life who\'s halfway out the door.'],
      ['Marcus:sad', 'So are you in or not?'],
    ],
    breakup: [
      ['Marcus:sad', 'I sat on that curb again last night. Thinking.'],
      ['Marcus', 'I\'m done being benched in my own life. And I feel benched with you. I don\'t think you mean to. But I do.'],
      ['Marcus', 'We\'re good. We\'re friends. I just can\'t be your maybe.'],
    ],
    dumped: [
      ['Marcus:sad', '...Yeah. Okay.'],
      ['Marcus', 'Nah, it\'s cool. It\'s cool. I\'ve had worse news. I had a knee explode in Lisbon.'],
      ['', 'He laughs. It doesn\'t quite land. He gives you a fist bump anyway, because he\'s Marcus.'],
    ],
    breakupText: 'Gonna need a little time. Still see you at the gym. Do your squats.',
    missText: 'Been a minute. Kiara asked where you went. I said "busy." Are you busy?',
    sweetTexts: ['Kiara says hi. Actually she said "tell your girlfriend I\'m better at free throws." Same thing.', 'Did my rubber bands. Proud of me? Be proud of me.', 'Thinking about you between sets. Lost count of reps. Your fault.'],
    yesTexts: ['{spot}, {when}. I\'m there. Ironing a shirt. I own an iron.', 'A date! {when}. Getting a babysitter. Kiara says she doesn\'t need one. She does.'],
    stoodUpText: 'Got a sitter and everything. Kiara asked where you were. I didn\'t know what to say.',
    cancelText: 'All good. Life happens. Kiara\'s happy, she gets pizza night.',
    birthdayText: 'Birthday today. Kiara made me a card that says "WORLD\'S OKAYEST DAD." Come see it.',
    secretDate: [['Marcus', 'Hold up. Aren\'t you seeing somebody? I don\'t want to be that guy.']],
  },
  ending: 'Marcus stopped being mad and started coaching.',
});
