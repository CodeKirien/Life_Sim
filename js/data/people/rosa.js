// Rosa Delgado: owner of Juniper Café. Wants honesty, even when it stings. Flattery costs you.
window.LS = window.LS || { data: {} };
(LS.data.people = LS.data.people || []).push({
  id: 'rosa', name: 'Rosa Delgado', short: 'Rosa', title: 'The Café Owner', color: '#ff8a3d',
  bio: 'Runs Juniper Café, which her mother opened in 1989. Works too much. Has no patience for people who tell her what she wants to hear.',
  birthday: '2029-08-14',
  gateStat: 'discipline', gates: { 4: 2, 7: 3, 9: 4 },
  spots: [
    { days: [2, 3, 4, 5, 6], slots: ['afternoon'], place: 'Juniper Café', cost: 5, gains: { charm: 1 } },
    { days: [1], slots: ['evening'], place: 'Rosa\'s kitchen (Monday supper)', cost: 0, gains: { creativity: 1 } },
    { days: [0], slots: ['morning'], place: 'Larkspur Square (market)', seasons: ['Spring', 'Summer', 'Fall'], cost: 0, gains: { fitness: 1 } },
  ],
  free: [{ days: [0, 1], slots: ['afternoon', 'evening'] }, { days: [5], slots: ['evening'] }],
  meetTeaser: 'The café down the block. The woman behind the counter looks like she hasn\'t slept since 1989.',
  loves: ['cook', 'farmers', 'pottery', 'mealprep'],
  likes: ['thrift', 'museum', 'records', 'budget'],
  hates: ['karaoke', 'horror', 'scroll'],
  inviteTexts: ['Day off {when}. Want to come to {act} with me? Don\'t make it weird.', 'I need to get out of the café. {act}, {when}?'],
  readyText: 'Hey. Can you come by the café soon? I want to talk about something.',
  gatedText: 'I want to show you something, but you\'d have to be good with numbers. Like, actually good. (Needs Discipline {rank}.)',
  stallText: 'Haven\'t seen you at the counter in a while. Your usual misses you. I don\'t. (I do.)',
  birthdayText: 'It\'s my birthday. Nobody at the café knows. Keep it that way.',
  hangouts: [
    { min: 1, lines: [['Rosa', 'Sit. You\'re taste-testing. If you say "it\'s good" I\'m kicking you out. Tell me what\'s wrong with it.']] },
    { min: 1, lines: [['', 'Rosa wipes down the same table three times while telling you about a supplier who "thinks I was born yesterday."']] },
    { min: 1, lines: [['Rosa', 'My mother used to say a café is a living room for people who don\'t have one. Then she\'d charge them four dollars.']] },
    { min: 4, lines: [['Rosa', 'I did the numbers again last night. Like you showed me. They\'re still bad, but they\'re bad in a way I understand now.']] },
    { min: 4, lines: [['', 'She slides a coffee across the counter before you order. Then a second one, for later. She doesn\'t charge you for either.']] },
    { min: 7, lines: [['Rosa', 'Mateo called. I didn\'t pick up. Is that childish? Don\'t answer. Yes. It\'s fine.']] },
    { min: 7, lines: [['', 'You close up together. She hums one of her mother\'s songs and doesn\'t seem to notice she\'s doing it.']] },
  ],
  scenes: {
    1: {
      title: 'Juniper Café',
      lines: [
        ['', 'Juniper Café is all brick, mismatched mugs, and the smell of something slightly burned.'],
        ['Rosa', 'Sorry, sorry. One second. The oven has opinions today.'],
        ['', 'She pulls out a tray of cinnamon rolls. The edges are definitely black.'],
        ['Rosa', 'New face. Here, you\'re a stranger, you have no reason to lie to me. How is it?'],
      ],
      choice: { options: [
        { text: 'Honestly? The middle\'s amazing. The edges are burnt.', score: 'great', reply: [['Rosa', 'THANK you. Everyone here just says "mmm." I\'m Rosa. You\'re hired as my official liar-detector.']] },
        { text: 'It\'s good! Really good.', score: 'okay', reply: [['Rosa', 'Mm. That\'s what they all say. I\'m Rosa. Come back when you\'re ready to be mean to me.']] },
        { text: 'Best cinnamon roll I\'ve ever had, easily.', score: 'bad', reply: [['Rosa', '...It\'s burnt. You can see it\'s burnt. Okay. I\'m Rosa. Enjoy your charcoal.']] },
      ] },
    },
    2: {
      title: 'The Lavender Problem',
      lines: [
        ['Rosa', 'New menu item. Lavender honey latte. Young people like lavender, yes? It\'s on the internet.'],
        ['', 'You sip it. It tastes like a scented candle.'],
        ['Rosa', 'Be honest. You owe me for the cinnamon roll.'],
      ],
      choice: { options: [
        { text: 'It tastes like soap. Cut the lavender in half.', score: 'great', reply: [['Rosa', 'Soap. Okay. Soap is fixable. You\'re a terrible customer and an excellent friend.']] },
        { text: 'It\'s interesting? Maybe not for everyone.', score: 'okay', reply: [['Rosa', '"Interesting." You sound like my brother. Fine, I\'ll tone it down.']] },
        { text: 'Put it on the menu, it\'s perfect.', score: 'bad', reply: [['', 'A week later, you see a lavender latte poured down the sink by a customer. Rosa sees you see it.']] },
      ] },
    },
    3: {
      title: 'The Notebook',
      lines: [
        ['', 'Rosa pulls a stained notebook from under the register. The handwriting inside is small and slanted.'],
        ['Rosa', 'My mother\'s recipes. Every one. She opened this place with nine hundred dollars and a bad landlord.'],
        ['Rosa', 'She died three years ago. Everyone says I\'m "carrying on her legacy." I don\'t know what I\'m doing. I just open the doors every morning.'],
      ],
      choice: { options: [
        { text: 'Opening the doors every morning IS the legacy. But you\'re allowed to want more.', score: 'great', reply: [['Rosa', '...Yeah. Yeah, okay. Nobody\'s said the second part to me before.']] },
        { text: 'She\'d be so proud of you.', score: 'okay', reply: [['Rosa', 'Maybe. She\'d also say the coffee\'s too weak.']] },
        { text: 'Have you thought about just selling it?', score: 'bad', reply: [['Rosa', '...I need to get back to the counter.']] },
      ] },
    },
    4: {
      title: 'The Books',
      lines: [
        ['', 'After close. Rosa sets a shoebox of receipts and a laptop on the table.'],
        ['Rosa', 'You\'re the organized one now, apparently. I need someone to look at this and not lie to me.'],
        ['', 'You go through it for an hour. The café loses a little money every month. It has for two years.'],
        ['Rosa', 'Well?'],
      ],
      choice: { options: [
        { text: 'You\'re underpricing everything. Your mom\'s prices from 2015 are still on the board.', score: 'great', reply: [['Rosa', '...Oh my god. They are. I didn\'t want to be the one to change them.']] },
        { text: 'It\'s not great, but it\'s fixable.', score: 'okay', reply: [['Rosa', 'How fixable? Don\'t be vague. Vague is how I got here.']] },
        { text: 'It\'s fine, honestly. Lots of businesses run like this.', score: 'bad', reply: [['Rosa', 'I asked you not to do that.']] },
      ] },
    },
    5: {
      title: 'The Offer',
      lines: [
        ['Rosa', 'A man from Grindhouse Coffee came in today. In a vest.'],
        ['Rosa', 'They want to buy the building lease. Turn this into location number two hundred something. It\'s a lot of money.'],
        ['', 'She\'s not looking at you. She\'s looking at the notebook.'],
        ['Rosa', 'Tell me what you think. Not what I want to hear.'],
      ],
      choice: { options: [
        { text: 'Do you want to sell, or are you just tired?', score: 'great', reply: [['Rosa', '...Tired. God. I\'m so tired. That\'s not the same thing, is it.']] },
        { text: 'Whatever you choose, I\'ll support it.', score: 'okay', reply: [['Rosa', 'That\'s sweet. It\'s also not an answer.']] },
        { text: 'Take the money. You deserve a break.', score: 'bad', reply: [['Rosa', 'Easy for you to say. You didn\'t grow up behind this counter.']] },
        { text: '💗 For what it\'s worth, I\'d miss coming in here. I\'d miss you.', score: 'okay', flirt: true, reply: [['Rosa:blush', '...Don\'t do that. Not when I\'m trying to think.'], ['', 'She\'s smiling at the notebook, though.']] },
      ] },
    },
    6: {
      title: 'Bad Day',
      lines: [
        ['', 'The espresso machine broke at 7am. A health inspector came at noon. Rosa snaps at you for standing in the way.'],
        ['', 'Later, she finds you outside.'],
        ['Rosa', 'I\'m sorry. That wasn\'t about you. I just... you were there.'],
      ],
      choice: { options: [
        { text: 'Thanks. It stung, though. I\'m glad you said something.', score: 'great', reply: [['Rosa', 'Good. Tell me when I do that. My mother never did and I hated it.']] },
        { text: 'Don\'t worry about it, seriously.', score: 'okay', reply: [['Rosa', 'You\'re too nice. It\'s going to get you in trouble.']] },
        { text: 'Yeah, you were kind of a nightmare today.', score: 'bad', reply: [['Rosa', '...I said sorry. I\'m going back in.']] },
      ] },
    },
    7: {
      title: 'The Plan',
      lines: [
        ['', 'Midnight, Rosa\'s kitchen table. Three ideas on a napkin.'],
        ['Rosa', 'One: raise prices, close Mondays. Two: a night bakery pop-up on weekends. Three: sell the lease and open something small somewhere cheaper.'],
        ['Rosa', 'You\'ve seen the numbers. Which one?'],
      ],
      choice: { options: [
        { text: 'One, now. Two in the fall, once the numbers settle. Three is fear talking.', score: 'great', reply: [['Rosa', 'You sound like a business plan. I hate it. I\'m writing it down.']] },
        { text: 'The bakery. It\'s the most exciting one.', score: 'okay', reply: [['Rosa', 'Exciting doesn\'t pay rent. But... maybe later.']] },
        { text: 'Honestly, number three. Start fresh.', score: 'bad', reply: [['Rosa', 'Fresh. Right. Like you did.']] },
        { text: '💗 One. And I\'m staying up till 2 helping you price it, so you owe me dinner.', score: 'great', flirt: true, reply: [['Rosa:blush', 'Dinner. Fine. I\'ll cook. You\'ll be honest about it.'], ['', 'She writes DINNER, {name} under option one, then underlines it.']] },
      ] },
    },
    8: {
      title: 'Mateo',
      lines: [
        ['', 'Rosa\'s brother Mateo is in the café when you arrive. The conversation stops when you walk in.'],
        ['Mateo', 'You\'re the friend. Tell her. Half that money is mine, and she\'s keeping it in a café that loses money.'],
        ['Rosa', 'Don\'t drag them into this.'],
        ['Mateo', 'Why not? She listens to them.'],
      ],
      choice: { options: [
        { text: 'It\'s her call. But Mateo has a point about the money. You two should actually talk.', score: 'great', reply: [['', 'Rosa glares at you. Then, slowly, she pulls out a chair for her brother.'], ['Rosa', 'Fine. Sit.']] },
        { text: 'This isn\'t my business.', score: 'okay', reply: [['Mateo', 'Coward.'], ['Rosa', 'They\'re not a coward. They\'re polite. Unlike you.']] },
        { text: 'Rosa\'s right. You should back off.', score: 'bad', reply: [['Rosa', 'I don\'t need you to defend me. I need you to be honest. Those aren\'t the same.']] },
      ] },
    },
    9: {
      title: 'The Phone Call',
      lines: [
        ['', 'Rosa\'s hands are shaking. She just hung up on the man from Grindhouse.'],
        ['Rosa', 'I said no. I worked it out with Mateo, I\'m buying him out over three years. I said no.'],
        ['Rosa', 'Tell me I didn\'t just ruin everything.'],
      ],
      choice: { options: [
        { text: 'I can\'t promise that. But you chose it with your eyes open. That\'s new.', score: 'great', reply: [['Rosa', '...Eyes open. Yeah. My mother never once had her eyes open. She just jumped.'], ['Rosa', 'I think I\'m allowed to do it differently.']] },
        { text: 'You didn\'t. It\'s going to be great.', score: 'okay', reply: [['Rosa', 'You don\'t know that. But thank you.']] },
        { text: 'Maybe call him back, just in case?', score: 'bad', reply: [['Rosa', '...Get out. Kidding. Mostly.']] },
      ] },
    },
    10: {
      title: 'Juniper, Year One',
      lines: [
        ['', 'A Sunday after close. The board has new prices, the Monday sign says CLOSED, and the café made money last month. Not a lot. Some.'],
        ['Rosa', 'I have something for you.'],
        ['', 'A key on a juniper-green ribbon. And on the menu board, in chalk: "The {name}: whatever they\'re having, but honest."'],
        ['Rosa', 'My mother had the café. I have the café and a person who tells me the truth. I think I got the better deal.'],
      ],
      choice: { options: [
        { text: 'The truth is I love this place. And you.', score: 'great', reply: [['Rosa', 'Ugh. Don\'t make me cry in front of the pastry case.'], ['', 'She cries in front of the pastry case.']] },
        { text: 'You\'re the one who did all of it.', score: 'great', reply: [['Rosa', 'I know. I\'m just saying it was nice not to do it alone.']] },
        { text: 'Does this mean free coffee forever?', score: 'great', reply: [['Rosa', 'Absolutely not. ...Fifty percent off. Don\'t tell anyone.']] },
      ] },
    },
  },
  moments: [
    { id: 'rosa_anniv', date: '2029-06-09', slot: 'evening', minRank: 3, name: 'Juniper Café anniversary party', place: 'Juniper Café', points: 8,
      lines: [
        ['', 'Forty years of Juniper Café. Rosa strung lights across the ceiling and made her mother\'s tres leches from the notebook.'],
        ['Rosa', 'You came. Good. You\'re the only one here who\'ll tell me if the cake is dry.'],
        ['', 'It isn\'t. You tell her that, too.'],
      ] },
  ],
  romanceable: true,
  interestedIn: ['man', 'nonbinary'],
  romance: {
    busy: [{ days: [2, 3, 4, 5, 6], slots: ['morning', 'afternoon'] }],
    confess: {
      text: '💗 Rosa. I don\'t want to be your liar-detector. I want to be with you.',
      reply: [
        ['Rosa:surprised', '...'],
        ['Rosa', 'You picked tonight. The night I hung up on a man in a vest and my hands are still shaking.'],
        ['Rosa:blush', 'Okay. Yes. Obviously yes. I\'ve been saving you the corner table for four months, did you think that was an accident?'],
      ],
      warm: [['Rosa:happy', 'For the record, I knew. You\'re a terrible liar. It\'s my favorite thing about you.']],
    },
    confessLater: [
      ['', 'After close. Chairs up on the tables. Rosa counts the drawer twice and gets two different numbers.'],
      ['Rosa', 'You\'re hovering. You never hover. What is it?'],
    ],
    scene10: {
      title: 'Juniper, Year One',
      lines: [
        ['@cg', 'rosa-rank10'],
        ['', 'A Sunday after close. The board has new prices, the Monday sign says CLOSED, and the café made money last month. Not a lot. Some.'],
        ['Rosa', 'I have something for you.'],
        ['', 'A key on a juniper-green ribbon. Not the café key. Her apartment, upstairs.'],
        ['Rosa:blush', 'My mother had the café and a husband who was never home. I have the café and someone who comes home. I think I got the better deal.'],
        ['Rosa', 'You don\'t have to move in. You just have to keep showing up. You\'re good at that.'],
      ],
      choice: { options: [
        { text: 'I love you, Rosa. That\'s the honest answer.', score: 'great', reply: [['Rosa:happy', 'Ugh. In front of the pastry case. Again.'], ['', 'She kisses you in front of the pastry case.']] },
        { text: 'I\'ll keep showing up. Every day.', score: 'great', reply: [['Rosa:happy', 'Every day is a lot. ...Every day sounds right.']] },
        { text: 'Does this mean free coffee forever?', score: 'great', reply: [['Rosa', 'Absolutely not. You live here now. You make the coffee.']] },
      ] },
    },
    ending: 'Rosa kept Juniper Café and made it her own, and the apartment upstairs has two names on the mailbox now.',
    dateLoves: ['dinner_home', 'nightmarket', 'museum_night'],
    dateHates: ['lantern'],
    dateLoveLine: ['Rosa:happy', 'This. This is the date. You picked well.'],
    dateHateLine: ['Rosa', 'It\'s loud. I spend all day in loud. Next time, somewhere I can hear you.'],
    dateLines: {
      dinner_home: [['Rosa', 'You\'re cooking. For a woman who owns a café. Brave. Stupid, but brave.']],
      nightmarket: [['Rosa', 'Research. I\'m stealing this bao. Not the recipe. The vibe.']],
      stargaze: [['Rosa', 'I haven\'t looked up in a year. There\'s just always something on the counter.']],
    },
    dateGeneric: [
      [['Rosa', 'I left Mateo in charge of closing. If the café\'s on fire when we get back, it\'s your fault.']],
      [['Rosa:happy', 'I don\'t do this. Leave early. Sit down. It\'s nice. Don\'t tell anyone it\'s nice.']],
    ],
    first: [['Rosa:blush', 'That was... a good first date. I\'m saying that out loud so you know I mean it. I don\'t say things I don\'t mean.']],
    kiss: [
      ['', 'At her door, Rosa stops with the keys in her hand.'],
      ['Rosa:blush', 'I\'m going to kiss you now. Tell me if that\'s a bad idea.'],
      ['@cg', 'rosa-kiss'],
      ['', 'It isn\'t. She tastes like cinnamon and a long day.'],
    ],
    night: [
      ['Rosa:blush', 'Stay. The café doesn\'t open till seven. I\'ll make you breakfast. Honest breakfast.'],
      ['@fade'],
      ['@cg', 'rosa-morning'],
      ['', 'In the morning there are cinnamon rolls. The edges are a little burnt. You tell her so. She laughs into your shoulder.'],
    ],
    jealous: [
      ['Rosa:angry', 'Someone saw you with {other}. In my neighborhood. Where everyone knows me.'],
      ['Rosa', 'I asked you one thing, from the very first day. Don\'t tell me what I want to hear.'],
      ['Rosa:sad', 'So tell me the truth now. Or don\'t, and we both know.'],
    ],
    breakup: [
      ['Rosa:sad', 'I\'ve been honest with you since the cinnamon rolls. So here it is.'],
      ['Rosa', 'I can\'t do this. I don\'t have the time to wonder where you are. I barely have time to sleep.'],
      ['Rosa', 'You can still come in. Your usual is still your usual. Just... give me a few weeks.'],
    ],
    dumped: [
      ['Rosa:sad', '...Okay.'],
      ['Rosa', 'No, it\'s okay. You\'re being honest. That\'s the thing I asked for. I just didn\'t think I\'d hate it this much.'],
      ['', 'She refills your coffee anyway. Old habits.'],
    ],
    breakupText: 'Your usual is still your usual. That\'s all I can do right now.',
    missText: 'Haven\'t seen you in over a week. I\'m not mad. I\'m just counting. I count everything.',
    sweetTexts: ['Saved you the corner table. Don\'t let it go to your head.', 'Mateo asked who I keep smiling at my phone for. I said the supplier. He doesn\'t believe me.', 'Burnt a whole tray thinking about you. Unacceptable. Come by.'],
    yesTexts: ['{spot}, {when}. Yes. Don\'t be late, I hate late.', 'A date. {when}. I\'m putting it in the book in pen.'],
    stoodUpText: 'I closed early. For you. I don\'t close early for anybody.',
    cancelText: 'Fine. Rain check. I hate rain checks.',
    birthdayText: 'It\'s my birthday. You\'re the only one who knows. Keep it that way. (Come by tonight.)',
    secretDate: [['Rosa', 'Someone said you\'re seeing someone. I told them it\'s none of my business. Is it?']],
  },
  ending: 'Rosa kept Juniper Café, and she made it her own.',
});
