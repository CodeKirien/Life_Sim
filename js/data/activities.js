// Everyday activities. Content only: the engine reads these and never names an activity itself.
//   slots: when it can happen. days: weekdays (0 = Sun). seasons: Spring/Summer/Fall/Winter.
//   cost: dollars. gains: stat points. req: stat ranks needed (shown locked until met).
//   tags: 'outdoor' (rained/snowed out), 'focus' (can turn into phone scrolling at low Discipline).
//   heavy: you oversleep and lose the next Morning.
//   invite: you can bring someone along.  closed: 'federal' closes on federal holidays.
//   earn: money made, base + perRank × (stat rank − 1).  gift: buys a gift.
//   scroll: the phone itself.
//   text: lines shown afterwards, one picked at random.
window.LS = window.LS || { data: {} };
LS.data.activities = [
  // ── Knowledge ─────────────────────────────────────────
  {
    id: 'library', name: 'Study at the library', place: 'Eastside Public Library', cat: 'stat',
    slots: ['morning', 'afternoon', 'evening'], closed: 'federal', cost: 0,
    gains: { knowledge: 3 }, tags: ['focus'], invite: true,
    text: ['The radiator ticks. You fill four pages of notes and actually understand three of them.',
      'Someone at the next table is reading the same book. You both pretend not to notice.'],
  },
  {
    id: 'read', name: 'Read at home', place: 'Apartment 4B', cat: 'stat',
    slots: ['morning', 'afternoon', 'evening', 'late'], cost: 0,
    gains: { knowledge: 2 }, tags: ['focus'],
    text: ['You finish a chapter, then another. The boxes can wait.', 'A used paperback, someone else\'s notes in the margins. You argue with them in your head.'],
  },
  {
    id: 'nightclass', name: 'Night class: Intro to Economics', place: 'Harbor Community College', cat: 'stat',
    slots: ['evening'], days: [2, 4], closed: 'federal', cost: 15,
    gains: { knowledge: 5, discipline: 1 }, req: { discipline: 2 }, tags: ['focus'],
    text: ['Supply, demand, and a professor who draws curves like they personally wronged him.', 'You raise your hand once. You were right.'],
  },
  {
    id: 'documentary', name: 'Documentary night', place: 'Apartment 4B', cat: 'stat',
    slots: ['evening', 'late'], cost: 0,
    gains: { knowledge: 2, creativity: 1 }, invite: true,
    text: ['Ninety minutes about deep-sea fish. You will think about the anglerfish for days.'],
  },
  {
    id: 'cram', name: 'All-nighter cram session', place: 'Apartment 4B', cat: 'stat',
    slots: ['late'], cost: 0, heavy: true,
    gains: { knowledge: 5, discipline: 1 }, tags: ['focus'],
    text: ['3am. The words stop being words. You push through anyway. Tomorrow morning is gone.'],
  },
  {
    id: 'museum', name: 'Visit the city museum', place: 'Harbor City Museum', cat: 'stat',
    slots: ['afternoon'], days: [0, 3, 6], cost: 12,
    gains: { knowledge: 2, creativity: 2 }, invite: true,
    text: ['A room of maps from before the harbor was filled in. The city used to be half water.'],
  },

  // ── Charm ─────────────────────────────────────────────
  {
    id: 'haircut', name: 'Get a real haircut', place: 'Sable & Shears', cat: 'stat',
    slots: ['afternoon'], days: [2, 3, 4, 5, 6], cost: 35,
    gains: { charm: 4 },
    text: ['The stylist asks what you want. You say "something that looks like I have my life together." She nods gravely.'],
  },
  {
    id: 'thrift', name: 'Thrift store run', place: 'Second Act Thrift', cat: 'stat',
    slots: ['afternoon'], days: [0, 6], cost: 20,
    gains: { charm: 3, creativity: 1 }, invite: true,
    text: ['A jacket that fits like it was waiting for you. Eighteen dollars.'],
  },
  {
    id: 'cafe_people', name: 'Work from the café, chat with regulars', place: 'Juniper Café', cat: 'stat',
    slots: ['afternoon'], days: [1, 2, 3, 4, 5, 6], cost: 6,
    gains: { charm: 2, knowledge: 1 },
    text: ['An old man explains the entire history of the bus line to you. You let him. He tips his hat on the way out.'],
  },
  {
    id: 'volunteer', name: 'Volunteer at the food bank', place: 'Harbor Food Bank', cat: 'stat',
    slots: ['morning'], days: [6], cost: 0,
    gains: { charm: 2, discipline: 2 }, invite: true,
    text: ['Four hours of sorting cans. The other volunteers learn your name by noon.'],
  },

  // ── Courage ───────────────────────────────────────────
  {
    id: 'horror', name: 'Scary movie marathon', place: 'Apartment 4B', cat: 'stat',
    slots: ['late'], cost: 0,
    gains: { courage: 3 }, invite: true,
    text: ['You watch all three with the lights off. You check the closet twice afterward. Progress.'],
  },
  {
    id: 'openmic', name: 'Open mic night', place: 'The Lantern', cat: 'stat',
    slots: ['evening'], days: [4], cost: 5,
    gains: { courage: 3, creativity: 3 }, req: { courage: 2 }, invite: true,
    text: ['Your hands shake through the first verse and then, somehow, they stop.', 'Three minutes on stage. Someone in the back yells "yeah!" at the right moment.'],
  },
  {
    id: 'climbing', name: 'Bouldering gym', place: 'Vertical Harbor', cat: 'stat',
    slots: ['afternoon', 'evening'], cost: 22,
    gains: { courage: 3, fitness: 2 }, invite: true,
    text: ['You get stuck at the top of a V2 and have to decide to jump. You decide.'],
  },
  {
    id: 'karaoke', name: 'Karaoke night', place: 'Lucky Seven Karaoke', cat: 'stat',
    slots: ['evening', 'late'], days: [5, 6], cost: 15,
    gains: { courage: 3, charm: 1 }, invite: true,
    text: ['You pick a song you only half know. The room sings the other half.'],
  },
  {
    id: 'newfood', name: 'Try the strangest thing on a menu', place: 'Night Market Row', cat: 'stat',
    slots: ['evening'], days: [5, 6, 0], cost: 18,
    gains: { courage: 2, charm: 1 }, invite: true,
    text: ['Fermented, fried, and served on a stick. Honestly? Good.'],
  },

  // ── Fitness ───────────────────────────────────────────
  {
    id: 'gym', name: 'Work out at the gym', place: 'Ironside Gym', cat: 'stat',
    slots: ['morning', 'afternoon', 'evening'], cost: 6,
    gains: { fitness: 3, charm: 1 }, invite: true,
    text: ['Sets, reps, a playlist you\'re slightly embarrassed by. You leave feeling taller.'],
  },
  {
    id: 'run', name: 'Run along the river', place: 'Riverside Path', cat: 'stat',
    slots: ['morning', 'afternoon'], cost: 0,
    gains: { fitness: 3, courage: 1 }, tags: ['outdoor'], invite: true,
    text: ['The river smells like rain and diesel. You run past the bridge for the first time.'],
  },
  {
    id: 'basketball', name: 'Pickup basketball', place: 'Dellwood Courts', cat: 'stat',
    slots: ['afternoon'], days: [0, 6], cost: 0,
    gains: { fitness: 3, charm: 1 }, tags: ['outdoor'], invite: true,
    seasons: ['Spring', 'Summer', 'Fall'],
    text: ['You get picked fourth. You hit one shot that everybody saw.'],
  },
  {
    id: 'cook', name: 'Cook a real dinner', place: 'Apartment 4B', cat: 'stat',
    slots: ['evening'], cost: 9,
    gains: { fitness: 2, discipline: 1, creativity: 1 }, invite: true,
    text: ['Garlic, onions, whatever was left in the fridge. It works.'],
  },
  {
    id: 'yoga', name: 'Yoga in the park', place: 'Hollins Park', cat: 'stat',
    slots: ['morning'], days: [6, 0], seasons: ['Spring', 'Summer'], cost: 5,
    gains: { fitness: 2, discipline: 2 }, tags: ['outdoor'], invite: true,
    text: ['Downward dog with a view of the fountain. A real dog wanders over to supervise.'],
  },
  {
    id: 'swim', name: 'Swim at the public pool', place: 'Dellwood Pool', cat: 'stat',
    slots: ['morning', 'afternoon'], seasons: ['Summer'], cost: 4,
    gains: { fitness: 3, courage: 1 }, invite: true,
    text: ['Thirty laps, chlorine eyes, a lifeguard who whistles at someone else.'],
  },
  {
    id: 'skate', name: 'Ice skating at the rink', place: 'Hollins Park Rink', cat: 'stat',
    slots: ['afternoon', 'evening'], seasons: ['Winter'], cost: 12,
    gains: { fitness: 2, courage: 2 }, invite: true,
    text: ['You fall exactly once, dramatically, and get up to applause from a nine-year-old.'],
  },

  // ── Creativity ────────────────────────────────────────
  {
    id: 'sketch', name: 'Sketch in the park', place: 'Hollins Park', cat: 'stat',
    slots: ['morning', 'afternoon'], cost: 0,
    gains: { creativity: 3 }, tags: ['outdoor'], invite: true,
    text: ['Pigeons are harder to draw than you thought. They keep moving on purpose.'],
  },
  {
    id: 'guitar', name: 'Practice guitar', place: 'Apartment 4B', cat: 'stat',
    slots: ['afternoon', 'evening', 'late'], cost: 0,
    gains: { creativity: 3 }, tags: ['focus'],
    text: ['The same four chords until they stop sounding like four chords.'],
  },
  {
    id: 'journal', name: 'Write in a journal', place: 'Apartment 4B', cat: 'stat',
    slots: ['late'], cost: 0,
    gains: { creativity: 2, discipline: 1 }, tags: ['focus'],
    text: ['You write down what happened today. It sounds more interesting on paper.'],
  },
  {
    id: 'pottery', name: 'Pottery class', place: 'Kiln & Co.', cat: 'stat',
    slots: ['afternoon'], days: [6], cost: 30,
    gains: { creativity: 5 }, invite: true,
    text: ['Your bowl is lopsided. The instructor calls it "intentional." You\'ll take it.'],
  },
  {
    id: 'records', name: 'Dig through records', place: 'Spin Cycle Records', cat: 'stat',
    slots: ['afternoon', 'evening'], days: [3, 4, 5, 6, 0], cost: 8,
    gains: { creativity: 2, knowledge: 1 }, invite: true,
    text: ['A 1970s jazz record with a coffee ring on the sleeve. Eight bucks. Yours.'],
  },
  {
    id: 'photowalk', name: 'Photo walk downtown', place: 'Old Harbor District', cat: 'stat',
    slots: ['afternoon'], days: [0, 6], cost: 0,
    gains: { creativity: 3, courage: 1 }, tags: ['outdoor'], invite: true,
    text: ['You ask a stranger if you can photograph their dog. They say yes. The dog says nothing.'],
  },
  {
    id: 'garden', name: 'Volunteer at the community garden', place: 'Larkspur Community Garden', cat: 'stat',
    slots: ['morning'], days: [1, 3, 6], seasons: ['Spring', 'Summer', 'Fall'], cost: 0,
    gains: { creativity: 2, discipline: 2 }, tags: ['outdoor'], invite: true,
    text: ['Dirt under your nails, tomatoes that smell like summer.'],
  },

  // ── Discipline ────────────────────────────────────────
  {
    id: 'chores', name: 'Clean and do chores', place: 'Apartment 4B', cat: 'stat',
    slots: ['morning', 'afternoon', 'evening'], cost: 0,
    gains: { discipline: 3 },
    text: ['Laundry, dishes, the bathroom. The apartment feels like it belongs to an adult.'],
  },
  {
    id: 'budget', name: 'Sit down and do your budget', place: 'Apartment 4B', cat: 'stat',
    slots: ['evening', 'late'], cost: 0,
    gains: { discipline: 3, knowledge: 1 }, tags: ['focus'],
    text: ['A spreadsheet, a calculator, a long sigh. You know exactly where the money goes now.'],
  },
  {
    id: 'mealprep', name: 'Meal prep for the week', place: 'Apartment 4B', cat: 'stat',
    slots: ['afternoon'], days: [0], cost: 10,
    gains: { discipline: 2, fitness: 2 },
    text: ['Five containers of rice and beans in a row. Future you says thanks.'],
  },
  {
    id: 'routine', name: 'Full morning routine', place: 'Apartment 4B', cat: 'stat',
    slots: ['morning'], cost: 0,
    gains: { discipline: 2, charm: 1 },
    text: ['Up early, made the bed, stretched, ate something green. Who is this person?'],
  },

  // ── Money and errands ─────────────────────────────────
  {
    id: 'delivery', name: 'Deliver food (gig app)', place: 'All over town', cat: 'money',
    slots: ['afternoon', 'evening', 'late'], cost: 0,
    gains: { fitness: 1 }, earn: { base: 42, perRank: 4, stat: 'fitness' },
    text: ['Eleven deliveries, one dog that hates you specifically.', 'Up six flights for a two-dollar tip. The next one is a ten.'],
  },
  {
    id: 'artmarket', name: 'Sell art at the weekend market', place: 'Harbor Makers Market', cat: 'money',
    slots: ['morning'], days: [6, 0], seasons: ['Spring', 'Summer', 'Fall'], cost: 10,
    gains: { creativity: 2, charm: 1 }, req: { creativity: 3 }, earn: { base: 20, perRank: 35, stat: 'creativity' },
    tags: ['outdoor'],
    text: ['Someone buys a print and asks you to sign it. You do it like you\'ve done it before.'],
  },
  {
    id: 'farmers', name: 'Farmers market', place: 'Larkspur Square', cat: 'stat',
    slots: ['morning'], days: [6, 0], seasons: ['Spring', 'Summer', 'Fall'], cost: 12,
    gains: { fitness: 1, charm: 1, discipline: 1 }, tags: ['outdoor'], invite: true,
    text: ['Peaches, a loaf of bread the size of your head, and a free sample of everything.'],
  },
  {
    id: 'gift', name: 'Shop for a gift', place: 'Larkspur Street shops', cat: 'other',
    slots: ['afternoon'], cost: 25, gift: true, gains: {},
    text: ['You find something small that feels like a person. You wrap it badly.'],
  },

  // ── The phone ─────────────────────────────────────────
  {
    id: 'scroll', name: 'Scroll on your phone', place: 'Apartment 4B', cat: 'scroll',
    slots: ['morning', 'afternoon', 'evening', 'late'], cost: 0, gains: {}, scroll: true,
    text: ['Three hours gone. You learned a celebrity\'s opinion on soup.', 'Video, video, ad, video. You can\'t name a single one.', 'You watched someone restore a rusty knife for forty minutes. It was beautiful. It changed nothing.'],
  },
];
