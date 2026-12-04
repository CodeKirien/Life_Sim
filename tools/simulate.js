// Plays full years headless with simple strategies to catch errors and check the economy.
// Usage: node tools/simulate.js [games=20] [strategy=mixed|worker|social|slacker]
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const scripts = [...html.matchAll(/<script src="([^"]+)"><\/script>/g)].map(m => m[1]).filter(src => !src.includes('ui'));

function load() {
  const ctx = { console, Math, Date, JSON, Object, Array, String, Number, Error };
  ctx.window = ctx;
  vm.createContext(ctx);
  scripts.forEach(src => vm.runInContext(fs.readFileSync(path.join(root, src), 'utf8'), ctx, { filename: src }));
  return ctx.LS;
}

function play(strategy, seed) {
  const LS = load();
  let x = seed * 9301 + 49297;
  LS.rand = () => ((x = (x * 9301 + 49297) % 233280) / 233280);
  const E = LS.engine;
  const s = E.newGame('Tester');
  const r = LS.rand;
  let guard = 0;
  while (!s.ended && guard++ < 2000) {
    // apply for the best job we qualify for
    E.jobListings(s).filter(j => !j.held && !j.applied && j.reqOk).forEach(j => {
      const pay = j.def.pay;
      if (s.jobs.length === 0 || (strategy === 'worker' && s.jobs.length < 2) || (pay > 90 && s.jobs.every(h => E.JOBS[h.id].pay < pay))) {
        if (s.jobs.length >= 2) E.quitJob(s, s.jobs.sort((a, b) => E.JOBS[a.id].pay - E.JOBS[b.id].pay)[0].id);
        E.applyJob(s, j.def.id);
      }
    });
    s.texts.forEach(t => { if (t.action && t.action.type === 'offer' && !t.action.done) E.answerOffer(s, t.action.offer, strategy === 'worker'); });
    const opts = E.options(s).filter(o => !o.locked);
    if (!opts.length) throw new Error(`No options on day ${s.day} slot ${s.slot}`);
    const by = k => opts.filter(o => o.kind === k);
    let choice;
    if (strategy === 'slacker') choice = by('scroll')[0] || opts[Math.floor(r() * opts.length)];
    else if (by('shift').length && (strategy !== 'social' || r() < 0.9)) choice = by('shift')[0];
    else if (by('interview').length) choice = by('interview')[0];
    else if (by('moment').length) choice = by('moment')[0];
    else if (strategy !== 'worker' && by('invite').length) choice = by('invite')[0];
    else if (strategy === 'social' && (by('hangout').length || by('meet').length)) choice = (by('meet')[0] || by('hangout')[Math.floor(r() * by('hangout').length)]);
    else if (s.cash < 400 && opts.find(o => o.key === 'act:delivery')) choice = opts.find(o => o.key === 'act:delivery');
    else {
      const pool = opts.filter(o => o.kind !== 'scroll');
      choice = pool[Math.floor(r() * pool.length)];
    }
    const comp = choice.companions && choice.companions.length && r() < 0.5 ? choice.companions[0] : undefined;
    const res = E.choose(s, choice.key, comp);
    if (s.pending) {
      const sc = E.sceneFor(s.pending.pid, s.pending.rank);
      const n = sc.choice ? sc.choice.options.length : 0;
      const pickIdx = strategy === 'social' ? sc.choice.options.findIndex(o => o.score === 'great') : Math.floor(r() * n);
      E.resolveScene(s, Math.max(0, pickIdx));
    }
    void res;
  }
  return E.review(s);
}

const games = +process.argv[2] || 20;
const strategies = process.argv[3] ? [process.argv[3]] : ['mixed', 'worker', 'social', 'slacker'];
for (const st of strategies) {
  const results = [];
  for (let i = 1; i <= games; i++) results.push(play(st, i));
  const avg = f => Math.round(results.reduce((a, r) => a + f(r), 0) / results.length);
  const evicted = results.filter(r => r.ended === 'evicted').length;
  console.log(`\n== ${st} (${games} games) ==`);
  console.log(`evicted: ${evicted}, avg days: ${avg(r => r.daysPlayed)}, final cash: ${avg(r => r.cash)}, earned: ${avg(r => r.earned)}, spent: ${avg(r => r.spent)}`);
  console.log(`stat ranks: ${results[0].stats.map(s => s.name.slice(0, 4)).join(' ')} = ${results[0].stats.map((_, i) => (results.reduce((a, r) => a + r.stats[i].rank, 0) / games).toFixed(1)).join(' ')}`);
  console.log(`people met: ${avg(r => r.people.length)}, avg top rank: ${avg(r => (r.best ? r.best.rank : 0))}, rank-10s: ${avg(r => r.endings.length * 100) / 100}`);
  console.log(`slots: ${JSON.stringify(results[0].kinds)}, tempted: ${avg(r => r.tempted)}, fired: ${avg(r => r.fired.length * 100) / 100}, missed moments: ${avg(r => r.missed.length * 100) / 100}`);
  console.log(`jobs: ${results.slice(0, 3).map(r => r.jobsHeld.join('+')).join(' | ')}`);
}
