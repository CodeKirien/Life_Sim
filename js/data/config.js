// Economy and tuning numbers. Change balance here, never in the engine.
window.LS = window.LS || { data: {} };
LS.data.config = {
  title: 'LIFE SIM',
  startCash: 1600,

  rent: 1100,             // charged at the end of the 1st of every month
  lateFee: 75,            // added when rent can't be covered
  evictAfterMissedRents: 3, // missed rent payments in a row before eviction ends the year
  bills: [                // charged at the end of the given day of the month
    { id: 'transit', name: 'Transit pass', amount: 60, dayOfMonth: 1 },
    { id: 'utilities', name: 'Utilities', amount: 70, dayOfMonth: 15 },
    { id: 'phone', name: 'Phone bill', amount: 45, dayOfMonth: 15 },
  ],
  groceries: { amount: 55, weekday: 1 }, // charged every Monday morning

  // Jobs
  maxJobs: 2,
  holidayPay: 1.5,        // multiplier on federal holidays
  strikesToFire: 3,
  strikeDecayDays: 30,    // one strike falls off after this many days without a new one
  daysOffPerMonth: 2,     // per job, requested at least 3 days ahead
  daysOffNotice: 3,

  // Stats: points needed for each rank (index 0 = rank 1)
  statThresholds: [0, 50, 150, 300, 500],
  // Chance a focus activity turns into phone scrolling, by Discipline rank 1..5
  phoneTemptation: [0.3, 0.2, 0.12, 0.05, 0],

  // Affection: total points needed to reach each rank (index = rank)
  affectionThresholds: [0, 0, 15, 35, 60, 95, 135, 185, 245, 315, 400],
  hangoutPoints: 3,
  invitePoints: { loves: 7, likes: 4, neutral: 2, hates: -3 },
  invitedByThemBonus: 3,  // extra for accepting their invitation
  holidayTogetherBonus: 2,
  birthdayBonus: 6,
  giftPoints: 6,          // giving a gift on a birthday or Christmas
  coworkerShiftPoints: 1,
  choicePoints: { great: 8, okay: 3, bad: -2 },
  stallDays: 21,          // a person stops inviting you after this many days apart
  weeklyInviteChance: 0.3,
  shiftOfferChance: 0.1,

  // Bonus days: like rainy days, some days boost certain gains.
  bonusRules: [
    { when: { weather: 'rain' }, stats: ['knowledge'], mult: 2, label: 'RAINY DAY · KNOWLEDGE ×2' },
    { when: { weather: 'snow' }, stats: ['creativity'], mult: 2, label: 'SNOW DAY · CREATIVITY ×2' },
    { when: { weather: 'clear', weekend: true }, tags: ['outdoor'], stats: ['fitness'], mult: 2, label: 'SUNNY WEEKEND · OUTDOOR FITNESS ×2' },
    { when: { federal: true }, stats: ['charm', 'courage'], mult: 2, label: 'HOLIDAY · CHARM & COURAGE ×2' },
    { when: { event: "New Year's Day" }, stats: ['discipline'], mult: 2, label: 'NEW YEAR · DISCIPLINE ×2' },
    { when: { event: 'Daylight Saving Time ends' }, slots: ['late'], mult: 2, label: 'EXTRA HOUR · LATE NIGHT GAINS ×2' },
    { when: { event: 'Tax Day' }, stats: ['discipline'], mult: 2, label: 'TAX DAY · DISCIPLINE ×2' },
  ],
};
