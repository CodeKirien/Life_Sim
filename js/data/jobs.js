// Jobs run on fixed shifts. Days: 0 = Sunday ... 6 = Saturday.
// Slots: morning, afternoon, evening, late.
//   pay: per shift, before tips. tips: base + perRank × (stat rank − 1).
//   holidays: 'open' (works federal holidays at holiday pay), 'closed' (no shift, no pay), 'paid' (no shift, still paid).
//   heavy: a shift that makes you oversleep and lose the next Morning.
//   crunch: extra mandatory shifts on given dates (seasonal rush).
//   offers: slots a coworker may text you to cover.
//   promotion: after N shifts, if the stat rank is met, pay goes up.
window.LS = window.LS || { data: {} };
LS.data.jobs = [
  {
    id: 'cafe', title: 'Barista', employer: 'Juniper Café', icon: '☕',
    blurb: 'Early mornings, regulars who tip in exact change, and the best coffee on the block.',
    shifts: [{ days: [2, 3, 4, 5, 6], slot: 'morning' }],
    pay: 64, tips: { base: 8, perRank: 6, stat: 'charm' },
    holidays: 'open', req: {}, interviewCourage: 0,
    coworker: 'rosa', boss: 'Rosa',
    offers: [{ days: [0, 1], slot: 'morning' }, { days: [2, 3, 4, 5, 6], slot: 'afternoon' }],
    promotion: { shifts: 40, stat: 'charm', rank: 3, raise: 20, title: 'Shift Lead' },
    gains: { charm: 1 },
  },
  {
    id: 'retail', title: 'Sales Associate (closing)', employer: 'Brightline Outlet', icon: '🛍️',
    blurb: 'Folding the same sweater forty times. Weekends required. Pays the bills, eats your evenings.',
    shifts: [
      { days: [3, 5], slot: 'evening' },
      { days: [6, 0], slot: 'afternoon' },
      { days: [6, 0], slot: 'evening' },
    ],
    pay: 78, tips: null,
    holidays: 'open', req: {}, interviewCourage: 0,
    boss: 'Dana (store manager)',
    crunch: [
      { date: '2029-11-22', slots: ['late'] },
      { date: '2029-11-23', slots: ['morning', 'afternoon', 'evening'] },
      { date: '2029-11-24', slots: ['morning'] },
      { date: '2029-12-22', slots: ['morning'] },
      { date: '2029-12-24', slots: ['morning', 'afternoon'] },
    ],
    offers: [{ days: [1, 2, 4], slot: 'evening' }],
    promotion: { shifts: 45, stat: 'charm', rank: 3, raise: 18, title: 'Key Holder' },
    gains: { charm: 1 },
  },
  {
    id: 'night', title: 'Night Stocker', employer: 'Midtown Grocer', icon: '📦',
    blurb: 'Late Night shifts, good pay, quiet aisles. You sleep through the next morning.',
    shifts: [{ days: [1, 3, 5], slot: 'late', heavy: true }],
    pay: 110, tips: null,
    holidays: 'open', req: {}, interviewCourage: 0,
    boss: 'Gus (night manager)',
    offers: [{ days: [0, 2, 4], slot: 'late', heavy: true }],
    gains: { fitness: 1 },
  },
  {
    id: 'office', title: 'Front Desk Assistant', employer: 'Calder & Webb Law', icon: '🗂️',
    blurb: 'Full-time, salaried-feeling, holidays paid. Takes every weekday morning and afternoon.',
    shifts: [{ days: [1, 2, 3, 4, 5], slot: 'morning' }, { days: [1, 2, 3, 4, 5], slot: 'afternoon' }],
    pay: 85, tips: null,
    holidays: 'paid', req: { knowledge: 2, discipline: 2 }, interviewCourage: 2,
    boss: 'Ms. Calder',
    promotion: { shifts: 80, stat: 'knowledge', rank: 4, raise: 25, title: 'Paralegal Trainee' },
    gains: { discipline: 1 },
  },
  {
    id: 'tutor', title: 'Tutor', employer: 'Brightpath Learning', icon: '📚',
    blurb: 'Two evenings a week helping high schoolers survive algebra. Pays well for the hours.',
    shifts: [{ days: [2, 4], slot: 'evening' }],
    pay: 100, tips: null,
    holidays: 'closed', req: { knowledge: 3 }, interviewCourage: 2,
    boss: 'Mr. Adeyemi',
    gains: { knowledge: 1, charm: 1 },
  },
  {
    id: 'trainer', title: 'Personal Trainer', employer: 'Ironside Gym', icon: '🏋️',
    blurb: 'Mornings on the gym floor. Clients tip when they hit their goals.',
    shifts: [{ days: [1, 3, 5, 6], slot: 'morning' }],
    pay: 90, tips: { base: 5, perRank: 8, stat: 'charm' },
    holidays: 'open', req: { fitness: 3 }, interviewCourage: 2,
    coworker: 'marcus', boss: 'Big Lou',
    offers: [{ days: [2, 4], slot: 'morning' }],
    gains: { fitness: 1 },
  },
  {
    id: 'bartender', title: 'Bartender', employer: 'The Lantern', icon: '🍸',
    blurb: 'Thursday to Saturday nights. Low base pay, big tips if people like you.',
    shifts: [{ days: [4, 5, 6], slot: 'evening' }, { days: [5, 6], slot: 'late', heavy: true }],
    pay: 50, tips: { base: 15, perRank: 16, stat: 'charm' },
    holidays: 'open', req: { charm: 3, courage: 2 }, interviewCourage: 2,
    coworker: 'kai', boss: 'Ines',
    offers: [{ days: [3], slot: 'evening' }],
    gains: { charm: 1 },
  },
  {
    id: 'designer', title: 'Junior Designer', employer: 'Fieldnote Studio', icon: '🎨',
    blurb: 'Real creative work, four afternoons a week. Good pay, and it looks good on you.',
    shifts: [{ days: [1, 2, 3, 4], slot: 'afternoon' }],
    pay: 125, tips: null,
    holidays: 'paid', req: { creativity: 4, knowledge: 2 }, interviewCourage: 3,
    boss: 'Priya',
    gains: { creativity: 1 },
  },
];
