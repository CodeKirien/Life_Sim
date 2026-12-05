// Nia Okafor: PhD candidate, the landlord's daughter. Early on, she wants wit and respect.
// Once she trusts you (Rank 4+), she wants to be challenged. Near the end (Rank 8), she needs support.
window.LS = window.LS || { data: {} };
(LS.data.people = LS.data.people || []).push({
  id: 'nia', name: 'Nia Okafor', short: 'Nia', title: 'The Scholar', color: '#ffd84a',
  bio: 'PhD candidate in urban ecology, studying why some streets are ten degrees hotter than others. The landlord\'s daughter. Sharp, dry, and running on fumes.',
  birthday: '2030-01-09',
  gateStat: 'knowledge', gates: { 4: 2, 7: 3, 9: 4 },
  spots: [
    { days: [1, 2, 3, 4, 5], slots: ['afternoon'], place: 'Eastside Public Library', cost: 0, gains: { knowledge: 1 }, closed: 'federal' },
    { days: [3], slots: ['evening'], place: 'Golden Fold Dumpling House', cost: 9, gains: { knowledge: 1 } },
    { days: [0], slots: ['evening'], place: 'Suds & Spins Laundromat', cost: 4, gains: { discipline: 1 } },
  ],
  free: [{ days: [1, 2, 3, 4, 5], slots: ['evening'] }, { days: [6], slots: ['afternoon'] }],
  meetTeaser: 'The library\'s best table, by the window. Someone has claimed it with an alarming number of books.',
  loves: ['library', 'museum', 'documentary', 'run', 'nightclass'],
  likes: ['newfood', 'records', 'cook', 'garden'],
  hates: ['karaoke', 'scroll', 'thrift'],
  inviteTexts: ['I need to not be at my desk. {act}, {when}. Say yes before I change my mind.', '{act} {when}? I\'ll bring the snacks. You bring the conversation.'],
  readyText: 'Are you free soon? I need to think out loud at someone who won\'t just nod.',
  gatedText: 'I\'d ask you to read my chapter, but you\'d need to actually follow it. No offense. (Needs Knowledge {rank}.)',
  stallText: 'The window table has been suspiciously available. Just noting it.',
  birthdayText: 'Turning 30 today. My dad got me a stethoscope "as a joke." It was not a joke.',
  hangouts: [
    { min: 1, lines: [['Nia', 'Did you know asphalt can hit 140 degrees in July? That\'s my whole personality now. Sorry.']] },
    { min: 1, lines: [['', 'You study side by side in silence. Every so often Nia sighs at her laptop like it betrayed her personally.']] },
    { min: 1, lines: [['Nia', 'My dad asks every week if you\'re paying rent on time. I tell him you\'re "fine." That\'s high praise from me.']] },
    { min: 4, lines: [['Nia', 'Ask me a hard question about my research. Go. No, harder.']] },
    { min: 4, lines: [['', 'She falls asleep on her notes. You move her coffee so she doesn\'t knock it over. She pretends she didn\'t notice.']] },
    { min: 7, lines: [['Nia', 'I wrote four pages today. Four good pages. I don\'t know who I am anymore.']] },
    { min: 7, lines: [['', 'She reads you a paragraph and watches your face the whole time. When you nod, she exhales.']] },
  ],
  scenes: {
    1: {
      title: 'The Window Table',
      lines: [
        ['', 'The only free seat in the library is across from a woman behind a fortress of books.'],
        ['Nia', 'That seat is taken.'],
        ['', 'It is very clearly not taken.'],
        ['Nia', '...By my books. They need space. They\'re emotionally fragile.'],
      ],
      choice: { options: [
        { text: 'I\'ll be quiet. Mostly. I can\'t promise about my stomach.', score: 'great', reply: [['Nia', '...Fine. Nia. If you chew loudly, I\'ll know.']] },
        { text: 'Sorry, I\'ll find somewhere else.', score: 'okay', reply: [['Nia', '...You can sit. I was being dramatic. Nia.']] },
        { text: 'It\'s a public library.', score: 'bad', reply: [['Nia', 'Yes. Thank you. I\'d heard.'], ['', 'She doesn\'t look up again.']] },
      ] },
    },
    2: {
      title: 'Okafor',
      lines: [
        ['', 'Nia\'s phone buzzes. "DAD" fills the screen. She declines it.'],
        ['Nia', 'You\'re in 4B, right? Okafor Properties? Yeah. That\'s him. I\'m the landlord\'s daughter.'],
        ['Nia', 'Before you ask: no, I can\'t get you a discount.'],
      ],
      choice: { options: [
        { text: 'Does he know you\'re this scary?', score: 'great', reply: [['Nia', 'Where do you think I learned it?'], ['', 'It\'s the first time you\'ve seen her laugh.']] },
        { text: 'I wasn\'t going to ask.', score: 'okay', reply: [['Nia', 'Everyone asks. Okay. Point to you.']] },
        { text: 'Not even a small one?', score: 'bad', reply: [['Nia', 'And there it is.']] },
      ] },
    },
    3: {
      title: 'Heat Islands',
      lines: [
        ['Nia', 'You actually want to know what I study? People usually ask to be polite.'],
        ['Nia', 'Some blocks in this city are ten degrees hotter than others. No trees, more asphalt. Guess which blocks are poorer.'],
        ['Nia', 'People die in heat waves because of where a city planner put a parking lot in 1962.'],
      ],
      choice: { options: [
        { text: 'So the fix is trees? Who decides where they go?', score: 'great', reply: [['Nia', 'THAT is the right question. Nobody asks that. Okay, sit down, this is going to take an hour.']] },
        { text: 'That\'s really important work.', score: 'okay', reply: [['Nia', 'Thanks. It\'s also really slow work.']] },
        { text: 'Huh. Wild. Anyway, want to get food?', score: 'bad', reply: [['Nia', 'Sure. ...Polite question, then. Got it.']] },
      ] },
    },
    4: {
      title: 'Fine',
      lines: [
        ['', 'Nia has been on the same page for an hour. She\'s highlighted the entire thing.'],
        ['Nia', 'I\'m fine. Don\'t look at me like that. I\'m fine.'],
      ],
      choice: { options: [
        { text: 'You\'re not fine. You\'ve highlighted the whole page. Close the laptop.', score: 'great', reply: [['Nia', '...Rude. Accurate. Okay.'], ['', 'She closes it. You walk. She talks for an hour about everything except her thesis.']] },
        { text: 'You\'ve got this! You\'re so smart.', score: 'okay', reply: [['Nia', 'Being smart isn\'t the problem. But thanks.']] },
        { text: 'Okay, if you say so.', score: 'bad', reply: [['Nia', '...Right. Yeah.']] },
      ] },
    },
    5: {
      title: 'The Other Version',
      lines: [
        ['Nia', 'My dad wanted me to be a doctor. Real doctor. "A doctor of trees is not a doctor, Nia."'],
        ['Nia', 'Sometimes I think about quitting. Getting a job with the parks department. Actually planting the trees instead of writing about them.'],
      ],
      choice: { options: [
        { text: 'Are you quitting the PhD, or quitting your dad\'s version of it?', score: 'great', reply: [['Nia', '...Okay. That\'s annoying. That\'s a really annoying question.'], ['Nia', 'I need to think about it. Don\'t look smug.']] },
        { text: 'Do whatever makes you happy.', score: 'okay', reply: [['Nia', 'If I knew what that was, I wouldn\'t be here.']] },
        { text: 'You\'re so close, though. Don\'t quit now.', score: 'bad', reply: [['Nia', 'Wow. You sound exactly like him.']] },
        { text: '💗 For the record, I like this version of you. The one who plants trees.', score: 'okay', flirt: true, reply: [['Nia:blush', 'That\'s... not a footnote. That\'s a whole thesis statement.'], ['Nia', 'Noted. Shut up. Noted.']] },
      ] },
    },
    6: {
      title: 'Red Ink',
      lines: [
        ['', 'Nia slaps a printout on the table. Every page is covered in red ink.'],
        ['Nia', 'My advisor says chapter three "lacks a clear argument." Four months of work. I\'m going to the parks department. I\'m done.'],
      ],
      choice: { options: [
        { text: 'So prove him wrong. Chapter three. Tonight. I\'ll bring food.', score: 'great', reply: [['Nia', '...Tonight?'], ['Nia', 'Fine. But you\'re bringing the good dumplings, not the sad ones.']] },
        { text: 'That\'s awful. I\'m sorry.', score: 'okay', reply: [['Nia', 'Yeah. It is.']] },
        { text: 'Maybe the parks job is the right call.', score: 'bad', reply: [['Nia', 'I didn\'t mean it. You were supposed to know I didn\'t mean it.']] },
      ] },
    },
    7: {
      title: 'Chapter Three',
      lines: [
        ['Nia', 'Read it. All of it. Tell me what\'s wrong with it. If you tell me it\'s good I\'ll know you didn\'t read it.'],
        ['', 'You read it twice. It\'s smart. It\'s also three different arguments wearing a trench coat.'],
      ],
      choice: { options: [
        { text: 'You\'re making three arguments. The strongest is the one in the footnote on page 12.', score: 'great', reply: [['Nia', '...'], ['Nia', 'Oh no. Oh, you\'re right. It\'s the footnote. It was always the footnote.']] },
        { text: 'It\'s a bit long, maybe?', score: 'okay', reply: [['Nia', 'Everything\'s a bit long. That\'s academia. What else?']] },
        { text: 'Honestly, I think it\'s great.', score: 'bad', reply: [['Nia', 'You didn\'t read it.']] },
        { text: '💗 The footnote on page 12. Also, you look good when you\'re furious at your own chapter.', score: 'great', flirt: true, reply: [['Nia:surprised', '...It\'s the footnote. Oh no. And also: what?'], ['Nia:blush', 'Focus. One crisis at a time.']] },
      ] },
    },
    8: {
      title: 'The Sensors',
      lines: [
        ['', 'Nia takes you to a block in Dellwood. Small white boxes are strapped to the lampposts.'],
        ['Nia', 'My sensors. Two years of data. Every one of these streets, every hour.'],
        ['Nia', 'What if it\'s not enough? What if I\'m just a person who was good at school and that\'s all there is?'],
        ['', 'For once, she doesn\'t look like she wants to be argued with.'],
      ],
      choice: { options: [
        { text: 'You\'re the smartest person I know. And you\'re exhausted. Both things are true.', score: 'great', reply: [['Nia', '...Okay. Okay. I needed someone to say the second part out loud.']] },
        { text: 'Two years of data is a lot of data.', score: 'okay', reply: [['Nia', 'It is. Thanks. That helps a little.']] },
        { text: 'Then work harder. Prove it.', score: 'bad', reply: [['Nia', 'Not now. I can\'t do challenge mode right now.']] },
      ] },
    },
    9: {
      title: 'The Mock Defense',
      lines: [
        ['Nia', 'Defense is in three weeks. I need you to grill me. Like a committee. No mercy.'],
        ['', 'She stands at the whiteboard. You have her draft and a highlighter.'],
      ],
      choice: { options: [
        { text: '"Your data is from one summer. How do you know it isn\'t just a weird year?"', score: 'great', reply: [['Nia', '...Oh, that\'s mean. That\'s exactly what Dr. Hale will ask.'], ['', 'She answers it. Then answers it better. By midnight she\'s unshakable.']] },
        { text: '"What inspired you to study this?"', score: 'okay', reply: [['Nia', 'That\'s a softball. Committees don\'t throw softballs. Again.']] },
        { text: '"You\'ll be great, you don\'t need practice."', score: 'bad', reply: [['Nia', 'I asked you for one thing.']] },
      ] },
    },
    10: {
      title: 'Dr. Okafor',
      lines: [
        ['', 'The door opens. Nia walks out of the defense room and just stands there.'],
        ['Nia', 'They said "Congratulations, Dr. Okafor."'],
        ['', 'Mr. Okafor, your landlord, is in the hallway with flowers. He\'s crying harder than she is.'],
        ['Mr. Okafor', 'A doctor! Of trees! My daughter!'],
        ['Nia', 'The acknowledgments page has your name on it, by the way. Second paragraph. Right after "the footnote on page 12."'],
      ],
      choice: { options: [
        { text: 'Congratulations, Dr. Okafor.', score: 'great', reply: [['Nia', 'Say it again. No, actually, don\'t. I\'ll get insufferable.']] },
        { text: 'I\'m so proud of you.', score: 'great', reply: [['Nia', 'I know. ...Me too. That\'s new.']] },
        { text: 'Does this mean you\'ll finally sleep?', score: 'great', reply: [['Nia', 'For a week. Then the parks department starts. I took the job. And kept the degree.']] },
      ] },
    },
  },
  moments: [
    { id: 'nia_talk', date: '2029-10-18', slot: 'afternoon', minRank: 5, name: 'Nia\'s conference talk', place: 'Harbor University, Hall B', points: 9,
      lines: [
        ['', 'Twenty minutes, sixty slides, one laser pointer she keeps accidentally aiming at the ceiling.'],
        ['', 'The question session runs over. Someone from the city planning office asks for her email.'],
        ['Nia', 'You came. You sat through sixty slides. That\'s basically a blood oath.'],
      ] },
  ],
  romanceable: true,
  interestedIn: ['woman', 'nonbinary'],
  romance: {
    busy: [{ days: [1, 2, 3, 4, 5], slots: ['morning'] }],
    confess: {
      text: '💗 One more question for the committee: can I take you out after the defense? As a date.',
      reply: [
        ['Nia:surprised', '...That is not a committee question.'],
        ['Nia', 'That is a hypothesis. And I\'ve been collecting data on it since the library.'],
        ['Nia:blush', 'The data says yes. Strongly. Statistically significant. Stop smiling.'],
      ],
      warm: [['Nia:happy', 'Also, you flirt like a peer reviewer. Annoyingly well-cited. I noticed every time.']],
    },
    confessLater: [
      ['', 'The library, closing time. Nia is pretending to read the same page for the third time.'],
      ['Nia', 'You\'re staring. You have a question face. Ask it.'],
    ],
    scene10: {
      title: 'Dr. Okafor',
      lines: [
        ['@cg', 'nia-rank10'],
        ['', 'The door opens. Nia walks out of the defense room and just stands there.'],
        ['Nia', 'They said "Congratulations, Dr. Okafor."'],
        ['', 'Mr. Okafor is in the hallway with flowers. He\'s crying harder than she is. Then he hands half the flowers to you.'],
        ['Mr. Okafor', 'For you also. She says you are the reason for page 12. I do not know what is on page 12, but thank you.'],
        ['Nia:blush', 'The acknowledgments, second paragraph. It doesn\'t say "a friend." It says your name. And then it says "who I love," which my committee found very unprofessional.'],
      ],
      choice: { options: [
        { text: 'I love you, Dr. Okafor.', score: 'great', reply: [['Nia:happy', 'Say it again. No, actually, do. I\'ve earned it.']] },
        { text: 'I\'m so proud of you.', score: 'great', reply: [['Nia:happy', 'I know. ...Me too. Kiss me before my dad starts crying again.']] },
        { text: 'Your dad likes me.', score: 'great', reply: [['Nia', 'He\'s been dropping hints about a wedding since October. Ignore him. ...For now.']] },
      ] },
    },
    ending: 'Nia became Dr. Okafor, and then went out and planted the trees. One of them, on the corner of your street, has a little plaque with both your names.',
    dateLoves: ['museum_night', 'riverwalk', 'nightmarket'],
    dateHates: ['skating'],
    dateLoveLine: ['Nia:happy', 'Okay. This one goes in the acknowledgments too.'],
    dateHateLine: ['Nia', 'For the record, ice is just water being rude. Next time, a library.'],
    dateLines: {
      museum_night: [['Nia', 'I\'ve been here forty times. I\'ve never been here with someone who reads the plaques.']],
      riverwalk: [['Nia', 'Those are London planes. Very tolerant of pollution. Like me, with you.']],
      nightmarket: [['Nia:happy', 'Golden Fold, but outside. My two favorite things: dumplings and not being in the lab.']],
    },
    dateGeneric: [
      [['Nia', 'I closed my laptop for this. Physically closed it. You should feel honored.']],
      [['Nia:blush', 'I made a list of things to talk about. Then I lost the list. So you\'re getting the real me.']],
    ],
    first: [['Nia:blush', 'Preliminary findings: that was a very good date. More research is needed.']],
    kiss: [
      ['', 'Outside the library, under the one streetlight that works.'],
      ['Nia', 'I have a theory. I\'d like to test it.'],
      ['', 'She kisses you, then pulls back, considering.'],
      ['@cg', 'nia-kiss'],
      ['Nia:blush', 'Theory confirmed. Repeat the experiment.'],
    ],
    night: [
      ['Nia:blush', 'My dad\'s at his cousin\'s in Jersey until Sunday. I\'m just. Stating a fact. A relevant fact.'],
      ['@fade'],
      ['@cg', 'nia-morning'],
      ['', 'You wake up to her already working, laptop on her knees, wearing your shirt. She doesn\'t look up. She does hold your hand.'],
    ],
    jealous: [
      ['Nia:angry', 'Observation: you were with {other}. Observation: you didn\'t mention it.'],
      ['Nia', 'I build models for a living. I know what pattern this looks like. I would very much like to be wrong.'],
      ['Nia:sad', 'Am I wrong?'],
    ],
    breakup: [
      ['Nia:sad', 'I\'ve run this every way I can. The result doesn\'t change.'],
      ['Nia', 'I can\'t finish a dissertation and also wonder where you are every night. One of them has to go.'],
      ['Nia', 'It\'s not going to be the dissertation. I\'m sorry.'],
    ],
    dumped: [
      ['Nia:sad', 'Right. Okay.'],
      ['Nia', 'That\'s... a clean result, at least. I hate a messy result.'],
      ['', 'She gathers her books very carefully, one at a time, and doesn\'t look at you.'],
    ],
    breakupText: 'Please don\'t come by the library for a while. I need to be able to concentrate there.',
    missText: 'You\'ve been gone ten days. I counted. I\'m a scientist. I count things.',
    sweetTexts: ['Wrote 1,200 words today. 40 of them were your name in the margin. Deleting those.', 'There\'s a tree on 4th Street I think you\'d like. That\'s not a metaphor. It\'s a really good tree.', 'Golden Fold on Wednesday? I\'ll let you have the last dumpling. Probably.'],
    yesTexts: ['{spot}, {when}. Accepted with minor revisions: you\'re paying.', 'A date. {when}. Calendar invite sent. I\'m joking. I did send one.'],
    stoodUpText: 'I sat there for an hour and graded papers. Very romantic. Thank you.',
    cancelText: 'Fine. More time for chapter four. (I\'m disappointed, that was a statement of fact.)',
    birthdayText: 'Birthday. Don\'t get me anything. Unless it\'s you, showing up. That I\'d accept.',
    secretDate: [['Nia', 'Hypothetically. If someone were already seeing someone. What would this be?']],
  },
  ending: 'Nia became Dr. Okafor, and then went out and planted the trees.',
});
