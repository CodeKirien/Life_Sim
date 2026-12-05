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
  const r = LS.rand;
  const romantic = strategy === 'romance' || strategy === 'cheater';
  const gender = E.GENDERS[seed % 3];
  const s = E.newGame('Tester', gender);
  // Romance strategies pick one person who could be into the player and focus on them.
  const cands = LS.data.people.filter(p => E.interested(s, p.id)).map(p => p.id);
  const target = romantic ? cands[seed % cands.length] : null;
  // The stat the target's next rank is waiting on, if any.
  const gated = st => { const p = E.peopleSummary(st).find(q => q.id === target); return p && p.gated ? LS.data.people.find(d => d.id === target).gateStat : null; };
  const raises = (o, stat) => { const a = E.ACTS[o.key.split(':')[1]]; return a && a.gains ? (a.gains[stat] || 0) : 0; };
  const firstOf = (os, ...preds) => { for (const f of preds) { const i = os.findIndex(f); if (i >= 0) return i; } return 0; };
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
    if (romantic) {
      const ro = E.romanceSummary(s);
      if (!ro.partner && E.canConfess(s, target)) E.confess(s, target);
      if (ro.partner && !ro.planned) {
        const other = strategy === 'cheater' ? ro.people.find(p => p.canSecretDate) : null;
        const who = other && r() < 0.4 ? other.id : ro.partner;
        const ds = E.dateOptions(s, who).filter(d => d.cost <= s.cash - 200);
        const d = ds.find(x => x.loved) || ds[0];
        if (d && r() < 0.5) E.planDate(s, who, d.spot, d.day, d.slot);
      }
    }
    const opts = E.options(s).filter(o => !o.locked);
    if (!opts.length) throw new Error(`No options on day ${s.day} slot ${s.slot}`);
    const by = k => opts.filter(o => o.kind === k);
    let choice;
    if (strategy === 'slacker') choice = by('scroll')[0] || opts[Math.floor(r() * opts.length)];
    else if (by('shift').length && (strategy !== 'social' || r() < 0.9)) choice = by('shift')[0];
    else if (by('interview').length) choice = by('interview')[0];
    else if (by('date').length) choice = by('date')[0];
    else if (by('moment').length) choice = by('moment')[0];
    else if (romantic && gated(s) && opts.find(o => o.kind === 'activity' && raises(o, gated(s)))) choice = opts.filter(o => o.kind === 'activity' && raises(o, gated(s))).sort((a, b) => raises(b, gated(s)) - raises(a, gated(s)))[0];
    else if (romantic && opts.find(o => o.pid === target && (o.kind === 'hangout' || o.kind === 'meet' || o.kind === 'invite'))) choice = opts.find(o => o.pid === target && (o.kind === 'hangout' || o.kind === 'meet' || o.kind === 'invite'));
    else if (romantic && opts.find(o => o.companions && o.companions.includes(target)) && r() < 0.8) choice = opts.find(o => o.companions && o.companions.includes(target));
    else if (strategy !== 'worker' && by('invite').length) choice = by('invite')[0];
    else if ((strategy === 'social' || romantic) && (by('hangout').length || by('meet').length)) choice = (by('meet')[0] || by('hangout')[Math.floor(r() * by('hangout').length)]);
    else if (s.cash < 400 && opts.find(o => o.key === 'act:delivery')) choice = opts.find(o => o.key === 'act:delivery');
    else {
      const pool = opts.filter(o => o.kind !== 'scroll');
      choice = pool[Math.floor(r() * pool.length)];
    }
    const comp = choice.companions && choice.companions.length && (romantic && choice.companions.includes(target) ? target : r() < 0.5 ? choice.companions[0] : undefined);
    const res = E.choose(s, choice.key, comp);
    if (s.pending) {
      const sc = E.pendingScene(s);
      const os = sc.choice ? sc.choice.options : [];
      let pickIdx = Math.floor(r() * os.length);
      if (strategy === 'social') pickIdx = os.findIndex(o => o.score === 'great' && !o.flirt);
      if (romantic) pickIdx = firstOf(os, o => o.confess && sc.pid === target, o => o.flirt && !o.confess && (sc.pid === target || strategy === 'cheater'), o => o.score === 'great' && !o.flirt);
      E.resolveScene(s, Math.max(0, pickIdx));
    }
    if (process.env.TRACE && s.romance.partner && s.slot === 0) console.log(`  seed ${seed} day ${s.day} ${s.romance.partner} closeness ${s.romance.closeness} apart ${s.day - s.romance.lastSeen} dates ${s.romance.dates} caught ${s.romance.caught}`);
    if (process.env.TRACE) s.queue.forEach(q => console.log(`  seed ${seed} day ${s.day} SCENE ${q.banner.k} ${q.pid}`));
    s.queue.length = 0;
    void res;
  }
  return E.review(s);
}

const games = +process.argv[2] || 20;
const strategies = process.argv[3] ? [process.argv[3]] : ['mixed', 'worker', 'social', 'slacker', 'romance', 'cheater'];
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
  const ro = results.map(r => r.romance);
  const firstDay = ro.filter(x => x.history.length).map(x => x.history[0].from);
  console.log(`romance: dating at end ${ro.filter(x => x.partner).length}/${games}, ever dated ${firstDay.length}, avg first day ${firstDay.length ? Math.round(firstDay.reduce((a, b) => a + b, 0) / firstDay.length) : '-'}, breakups ${ro.reduce((a, x) => a + x.history.filter(h => h.ended).length, 0)} (${ro.reduce((a, x) => a + x.history.filter(h => h.ended === 'them').length, 0)} by them), dates ${avg(r => r.romance.dates)}, milestones ${ro.filter(x => x.partner).map(x => x.partner.milestones.length).join(',')}`);
}
