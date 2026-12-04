// June Whitaker: your downstairs neighbor in 2B, a retired botanist. Early on, she wants patience and listening.
// From Rank 6, when her memory starts to slip, she needs honesty more than comfort.
window.LS = window.LS || { data: {} };
(LS.data.people = LS.data.people || []).push({
  id: 'june', name: 'June Whitaker', short: 'June', title: 'The Gardener in 2B', color: '#c59bff',
  bio: 'Seventy-four. Retired botanist and illustrator. Keeps a plot at the community garden and a kettle on at all hours. Goes to bed by nine.',
  birthday: '2029-10-03',
  gateStat: 'creativity', gates: { 4: 2, 7: 3, 9: 4 },
  spots: [
    { days: [1, 3, 6], slots: ['morning'], place: 'Larkspur Community Garden', seasons: ['Spring', 'Summer', 'Fall'], cost: 0, gains: { discipline: 1 } },
    { days: [2, 4], slots: ['afternoon'], place: 'Tea in Apartment 2B', cost: 0, gains: { creativity: 1 } },
    { days: [1, 3, 6], slots: ['morning'], place: 'Tea in Apartment 2B', seasons: ['Winter'], cost: 0, gains: { creativity: 1 } },
  ],
  free: [{ days: [0, 1, 2, 3, 4, 5, 6], slots: ['morning', 'afternoon'] }],
  meetTeaser: 'An older woman on the stairs with four grocery bags and a look that dares you to offer help.',
  loves: ['garden', 'sketch', 'cook', 'museum', 'farmers'],
  likes: ['library', 'pottery', 'read', 'volunteer'],
  hates: ['karaoke', 'horror', 'climbing', 'scroll'],
  inviteTexts: ['Dear, would you join me for {act} {when}? I\'ll bring a thermos.', '{act}, {when}? My knees say no but my heart says go. -June'],
  readyText: 'Could you come by for tea soon, dear? There\'s something I\'d like to tell you.',
  gatedText: 'I\'d love to show you my old drawings, but I think you\'d want to have a pencil in your own hand first. (Needs Creativity {rank}.)',
  stallText: 'The kettle\'s been lonely. So have I, a little. No pressure, dear. -June',
  birthdayText: 'I\'m seventy-five today. I don\'t feel a day over seventy-four.',
  hangouts: [
    { min: 1, lines: [['June', 'This is a tomato called Cherokee Purple. It looks like a bruise and tastes like summer. Like most good things.']] },
    { min: 1, lines: [['', 'June pours tea and tells you about a fern she found in Oregon in 1983. She still has the pressed leaf.']] },
    { min: 1, lines: [['June', 'Walt, my husband, used to talk to the plants. I thought it was silly. Now I do it. Don\'t tell anyone.']] },
    { min: 4, lines: [['', 'You draw side by side at her kitchen table. She corrects your leaves without looking at them.']] },
    { min: 4, lines: [['June', 'You\'re getting better, you know. Your lines have stopped apologizing.']] },
    { min: 7, lines: [['June', 'I wrote your name on the calendar, see? Thursday. So I won\'t forget. I\'m allowed to need reminders.']] },
    { min: 7, lines: [['', 'She shows you a new illustration: the garden, and a small figure in the corner who looks a lot like you.']] },
  ],
  scenes: {
    1: {
      title: 'The Stairs',
      lines: [
        ['', 'An older woman is halfway up the stairs with four grocery bags, breathing hard, absolutely refusing to stop.'],
        ['June', 'Don\'t you dare offer to help. I\'ve been carrying groceries since before your parents were born.'],
        ['', 'One of the bags is starting to tear.'],
      ],
      choice: { options: [
        { text: 'Wouldn\'t dream of it. I\'ll just walk next to you, very slowly, holding this one bag.', score: 'great', reply: [['June', '...Cheeky. I like cheeky. June Whitaker, 2B. You can carry the bag with the eggs.']] },
        { text: 'Let me get those for you.', score: 'okay', reply: [['June', 'Fine. Fine! Just the heavy ones. June. 2B.']] },
        { text: 'Okay, good luck!', score: 'bad', reply: [['', 'The bag tears on the next step. Oranges everywhere. She picks them up alone.']] },
      ] },
    },
    2: {
      title: 'Tea in 2B',
      lines: [
        ['', 'Apartment 2B is full of plants, pressed flowers in frames, and one very old armchair.'],
        ['June', 'That chair was Walt\'s. My husband. Forty-one years. He\'s been gone six.'],
        ['June', 'I still make two cups of tea sometimes. Here, you can have his.'],
      ],
      choice: { options: [
        { text: 'Tell me about him.', score: 'great', reply: [['June', 'Oh, he was terrible at gardening. Wonderful at everything else.'], ['', 'She talks for an hour. You barely touch your tea.']] },
        { text: 'I\'m sorry for your loss.', score: 'okay', reply: [['June', 'Thank you, dear. It was a long time coming. Still came too soon.']] },
        { text: 'Six years is a long time. Have you thought about dating?', score: 'bad', reply: [['June', 'Hm. No. More tea?']] },
      ] },
    },
    3: {
      title: 'The Seed Story',
      lines: [
        ['', 'June is explaining how she saved seeds from the same bean plant for thirty years.'],
        ['June', '...and in \'94 the frost came early, so I wrapped every pod in newspaper, and... oh. Listen to me. I\'m boring you.'],
      ],
      choice: { options: [
        { text: 'You\'re not. Keep going. What happened to the beans?', score: 'great', reply: [['June', 'They LIVED, dear. Every one. I still have their great-great-great-grandchildren in the freezer.']] },
        { text: 'A little, but I like it.', score: 'okay', reply: [['June', 'Ha! Honest. Walt used to say the same thing.']] },
        { text: 'Maybe a little. Anyway…', score: 'bad', reply: [['June', 'Of course. Another time.']] },
      ] },
    },
    4: {
      title: 'The Drawings',
      lines: [
        ['', 'June pulls a wide, flat box from under the bed. Inside: hundreds of botanical illustrations, ink and watercolor.'],
        ['June', 'I drew for field guides for twenty years. My hands aren\'t what they were.'],
        ['June', 'Would you... draw with me? It\'s nicer with two.'],
      ],
      choice: { options: [
        { text: 'I\'d love to. Teach me how you do leaves.', score: 'great', reply: [['June', 'Leaves are easy. You just have to look at them longer than feels polite.']] },
        { text: 'I\'m not very good, but sure.', score: 'okay', reply: [['June', 'Good is overrated. Looking is everything.']] },
        { text: 'These are amazing. You should sell them!', score: 'bad', reply: [['June', 'Sell them? Oh, no. These are mine.'], ['', 'She closes the box a little sooner than you expected.']] },
      ] },
    },
    5: {
      title: 'Again',
      lines: [
        ['', 'June tells you about the fern she found in Oregon in 1983. Word for word, the same as two weeks ago.'],
        ['', 'She doesn\'t seem to know she\'s told you before. She\'s glowing, telling it.'],
      ],
      choice: { options: [
        { text: 'Listen to the whole story again, and ask about the part you liked.', score: 'great', reply: [['June', '...Oh, you remember the moss? You\'ve a good memory, dear.'], ['', 'You don\'t mention why.']] },
        { text: 'Gently: "I think you told me this one. I love it, though."', score: 'okay', reply: [['June', 'Did I? Oh. Well. It\'s a good one.'], ['', 'She laughs, but she\'s quiet for a while after.']] },
        { text: '"You already told me this."', score: 'bad', reply: [['June', '...Did I.'], ['', 'She doesn\'t tell any more stories that afternoon.']] },
      ] },
    },
    6: {
      title: 'The Name',
      lines: [
        ['', 'You knock on 2B. June opens the door and looks at you for a long, careful moment.'],
        ['June', 'Hello, dear, come in, come in, it\'s... oh.'],
        ['June', 'I know you. I know you. I just can\'t… your name isn\'t there.'],
        ['', 'Then it comes back to her, and she sits down hard in Walt\'s chair.'],
        ['June', 'That\'s the third time this month. With different things. Please don\'t pretend it isn\'t.'],
      ],
      choice: { options: [
        { text: 'It happened. I\'m not going to pretend. Have you talked to a doctor?', score: 'great', reply: [['June', '...No. I\'ve been too frightened. Thank you for saying it plainly.'], ['June', 'Would you come with me? To the appointment?']] },
        { text: 'Everyone forgets names sometimes.', score: 'okay', reply: [['June', 'You\'re kind. But not like this, dear.']] },
        { text: 'Don\'t worry about it, it was nothing.', score: 'bad', reply: [['June', 'It wasn\'t nothing. I asked you not to pretend.']] },
      ] },
    },
    7: {
      title: 'The Letter',
      lines: [
        ['', 'A blank card on June\'s table. A pen she hasn\'t uncapped.'],
        ['June', 'My son, Daniel. We haven\'t spoken in six years. We fought at Walt\'s funeral, about nothing, about everything.'],
        ['June', 'If my memory\'s going, I\'d like to write to him while I still remember why I love him. Will you help me find the words?'],
      ],
      choice: { options: [
        { text: 'Start with the beans. The ones you saved for thirty years. He\'ll remember them.', score: 'great', reply: [['June', '...He planted the first ones with me. He was five. Oh, he\'ll remember.'], ['', 'She writes for an hour. You only help with the spelling.']] },
        { text: 'Just tell him you miss him.', score: 'okay', reply: [['June', 'That\'s true. It\'s not enough, but it\'s true.']] },
        { text: 'Six years is a long time. Maybe he\'s moved on.', score: 'bad', reply: [['June', 'Maybe. I\'d still like to try. I thought you\'d understand.']] },
      ] },
    },
    8: {
      title: 'The Diagnosis',
      lines: [
        ['', 'The doctor\'s word is "early." Early-stage. June repeats it on the bus home like she\'s trying to memorize it.'],
        ['June', 'They said I should "consider my living situation." They mean the stairs. And the garden. And the stove.'],
        ['June', 'I\'m not ready to give up my plot. Is that foolish?'],
      ],
      choice: { options: [
        { text: 'Not foolish. But you\'ll need help with it. Let me be the help.', score: 'great', reply: [['June', 'You\'d do that? Every week?'], ['', 'You would. She holds your hand the rest of the ride.']] },
        { text: 'You should do whatever makes you happy.', score: 'okay', reply: [['June', 'That\'s a lovely thing to say and not a plan, dear.']] },
        { text: 'Maybe it\'s time to let it go.', score: 'bad', reply: [['June', 'Perhaps. Not today.']] },
      ] },
    },
    9: {
      title: 'Daniel Writes Back',
      lines: [
        ['', 'June meets you at her door, holding an envelope like it might fly away.'],
        ['June', 'He wrote back. He\'s coming. Next month. With his daughter. I have a granddaughter, {name}. She\'s four.'],
        ['June', 'I want to give him something. A drawing of the garden, like I used to make. But my hands shake now. Will you draw it, and I\'ll tell you every leaf?'],
      ],
      choice: { options: [
        { text: 'Yes. Tell me every leaf.', score: 'great', reply: [['', 'It takes three afternoons. She knows where every plant is with her eyes closed. You draw what she sees.']] },
        { text: 'I\'ll try, but I\'m not as good as you.', score: 'okay', reply: [['June', 'You don\'t have to be. You just have to look longer than feels polite.']] },
        { text: 'Maybe a photo would be easier?', score: 'bad', reply: [['June', 'A photo. Yes. That would be easier.'], ['', 'She sounds very tired.']] },
      ] },
    },
    10: {
      title: 'The Plot',
      lines: [
        ['', 'Daniel is taller than you expected and cries more than you expected. His daughter, Lily, immediately eats a tomato off the vine.'],
        ['', 'The drawing hangs in 2B, framed. Daniel stares at it for a long time.'],
        ['June', 'Daniel\'s found a place near him with a garden and no stairs. I\'ll go in the fall. It\'s the right thing.'],
        ['June', 'Which means plot 14 needs a new gardener. I\'ve already put your name on the waiting list. Well, I crossed off my name and wrote yours.'],
        ['', 'She presses her box of drawings into your hands.'],
      ],
      choice: { options: [
        { text: 'I\'ll take care of it. I promise.', score: 'great', reply: [['June', 'I know you will. You always looked longer than was polite.']] },
        { text: 'I\'m going to miss you so much.', score: 'great', reply: [['June', 'Then come visit. And bring me a Cherokee Purple. I\'ll pretend I don\'t cry.']] },
        { text: 'I don\'t know if I\'m ready.', score: 'great', reply: [['June', 'Nobody ever is, dear. The tomatoes don\'t care. They grow anyway.']] },
      ] },
    },
  },
  moments: [
    { id: 'june_harvest', date: '2029-09-15', slot: 'morning', minRank: 3, name: 'Garden harvest festival', place: 'Larkspur Community Garden', points: 8,
      lines: [
        ['', 'Long tables full of squash, peppers, and jars of jam with handwritten labels. June\'s plot wins "Most Unusual Tomato."'],
        ['June', 'Cherokee Purple. They said it looked "diseased." It won anyway. Most good things do.'],
      ] },
  ],
  ending: 'June found her son again, and left her garden in your hands.',
});
