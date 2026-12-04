// Game logic. No DOM here: the UI calls these functions, and tools/simulate.js runs them headless.
// All content comes from LS.data; nothing here names a specific activity, job or person.
(function () {
  const LS = window.LS;
  const D = LS.data;
  const cfg = D.config;

  const SLOTS = ['morning', 'afternoon', 'evening', 'late'];
  const SLOT_NAME = { morning: 'Morning', afternoon: 'Afternoon', evening: 'Evening', late: 'Late Night' };
  const WEEKDAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  const STAT_IDS = D.stats.map(s => s.id);
  const STAT = Object.fromEntries(D.stats.map(s => [s.id, s]));
  const PEOPLE = Object.fromEntries(D.people.map(p => [p.id, p]));
  const JOBS = Object.fromEntries(D.jobs.map(j => [j.id, j]));
  const ACTS = Object.fromEntries(D.activities.map(a => [a.id, a]));
  const EVENTS = Object.fromEntries(D.events.map(e => [e.id, e]));

  const rand = () => (LS.rand || Math.random)();
  const pick = arr => arr[Math.floor(rand() * arr.length)];
  const money = n => (n < 0 ? '−$' : '$') + Math.abs(Math.round(n)).toLocaleString('en-US');
  const fill = (tpl, vars) => String(tpl).replace(/\{(\w+)\}/g, (m, k) => (vars[k] !== undefined ? vars[k] : m));

  // ── Calendar ───────────────────────────────────────────
  function hash(n) {
    let t = (n + 0x6d2b79f5) | 0;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  }

  const DAYS = (function build() {
    const C = D.calendar;
    const start = Date.parse(C.start + 'T00:00:00Z');
    const key = {};
    C.keyDates.forEach(([iso, what, type]) => {
      const names = what.split(';').map(s => s.trim());
      const types = type.split(';').map(s => s.trim());
      key[iso] = names.map((n, i) => ({ name: n, type: types[i] || types[0] }));
    });
    const out = [];
    for (let i = 0; i < C.length; i++) {
      const d = new Date(start + i * 864e5);
      const iso = d.toISOString().slice(0, 10);
      const wd = d.getUTCDay();
      const all = key[iso] || [];
      const events = all.filter(e => e.type !== 'Bills');
      let season = C.seasons[0].season;
      C.seasons.forEach(s => { if (iso >= s.from) season = s.season; });
      const wx = C.weather[season];
      let r = hash(i * 7919 + 101), acc = 0, weather = 'clear';
      for (const k in wx) { acc += wx[k]; if (r < acc) { weather = k; break; } }
      out.push({
        index: i, num: i + 1, iso, wd, weekday: WEEKDAYS[wd], month: d.getUTCMonth(), monthName: MONTHS[d.getUTCMonth()],
        dom: d.getUTCDate(), events, rent: d.getUTCDate() === 1, weekend: wd === 0 || wd === 6,
        federal: events.some(e => /Federal holiday/.test(e.type)), season, weather,
      });
    }
    return out;
  })();

  const dayLabel = i => { const d = DAYS[i]; return d ? `${d.weekday.slice(0, 3)} ${d.monthName.slice(0, 3)} ${d.dom}` : ''; };
  const hasEvent = (day, name) => day.events.some(e => e.name === name);

  function bonusRulesFor(day) {
    return cfg.bonusRules.filter(r => {
      const w = r.when;
      if (w.weather && w.weather !== day.weather) return false;
      if (w.weekend !== undefined && w.weekend !== day.weekend) return false;
      if (w.federal && !day.federal) return false;
      if (w.event && !hasEvent(day, w.event)) return false;
      return true;
    });
  }

  // ── State ──────────────────────────────────────────────
  function newGame(name) {
    const s = {
      v: 1, name: name || 'You', day: 0, slot: 0, cash: cfg.startCash,
      stats: Object.fromEntries(STAT_IDS.map(id => [id, 0])),
      people: Object.fromEntries(D.people.map(p => [p.id, { met: false, pts: 0, rank: 0, last: -1, signaled: false, gateSignaled: 0, stalled: false, choices: [], momentsDone: [] }])),
      jobs: [], applications: [], overslept: false, today: {},
      texts: [], textSeq: 0, invites: [], offers: [],
      inventory: { gifts: 0 }, ledger: [], flags: {}, missedRents: 0, ended: null, pending: null,
      log: {
        counts: {}, kinds: { work: 0, stat: 0, social: 0, money: 0, scroll: 0, other: 0, lost: 0 },
        earned: 0, spent: 0, spentBy: {}, events: [], moments: [], missed: [], tempted: 0, rankUps: [], statRanks: [],
        shifts: 0, jobsHeld: [], firedFrom: [], gifts: 0, bestDay: null,
      },
    };
    startDay(s, {});
    return s;
  }

  // ── Money ──────────────────────────────────────────────
  function earn(s, amt, label) {
    amt = Math.round(amt);
    s.cash += amt; s.log.earned += amt;
    s.ledger.unshift({ day: s.day, amount: amt, label });
    if (s.ledger.length > 120) s.ledger.length = 120;
    return amt;
  }
  function spend(s, amt, label, cat) {
    amt = Math.round(amt);
    if (!amt) return 0;
    s.cash -= amt; s.log.spent += amt;
    s.log.spentBy[cat || 'other'] = (s.log.spentBy[cat || 'other'] || 0) + amt;
    s.ledger.unshift({ day: s.day, amount: -amt, label });
    if (s.ledger.length > 120) s.ledger.length = 120;
    return amt;
  }

  // ── Texts ──────────────────────────────────────────────
  function contactName(id) {
    if (PEOPLE[id]) return PEOPLE[id].short;
    const c = D.texts.contacts[id];
    return c ? c.name : id;
  }
  function addText(s, from, body, action) {
    s.texts.push({ id: ++s.textSeq, from, body: fill(body, { name: s.name }), day: s.day, slot: s.slot, read: false, action: action || null });
    if (s.texts.length > 300) s.texts.shift();
  }

  // ── Stats ──────────────────────────────────────────────
  function statRank(s, id) {
    const p = s.stats[id];
    let r = 0;
    cfg.statThresholds.forEach(t => { if (p >= t) r++; });
    return r;
  }
  function statInfo(s, id) {
    const rank = statRank(s, id);
    const pts = s.stats[id];
    const next = cfg.statThresholds[rank];
    const prev = cfg.statThresholds[rank - 1];
    return { id, name: STAT[id].name, rank, title: STAT[id].ranks[rank - 1], pts, next: next === undefined ? null : next, progress: next === undefined ? 1 : (pts - prev) / (next - prev) };
  }
  function addStat(s, id, pts, res) {
    const before = statRank(s, id);
    s.stats[id] += pts;
    const after = statRank(s, id);
    const g = { stat: id, name: STAT[id].name, pts };
    if (after > before) {
      g.rankUp = after; g.title = STAT[id].ranks[after - 1];
      s.log.statRanks.push({ day: s.day, stat: id, rank: after });
    }
    if (res) res.gains.push(g);
    return g;
  }
  function reqMet(s, req) {
    for (const k in req || {}) if (statRank(s, k) < req[k]) return false;
    return true;
  }
  const reqText = req => Object.entries(req || {}).map(([k, v]) => `${STAT[k].name} ${v}`).join(', ');

  function computeGains(s, gains, ctx) {
    const day = DAYS[s.day];
    const out = {};
    const rules = bonusRulesFor(day).filter(r => (!r.slots || r.slots.includes(ctx.slot)) && (!r.tags || (ctx.tags || []).some(t => r.tags.includes(t))));
    for (const st in gains || {}) {
      let v = gains[st];
      rules.forEach(r => { if (!r.stats || r.stats.includes(st)) v *= r.mult; });
      out[st] = Math.round(v);
    }
    return out;
  }
  function applyGains(s, gains, ctx, res) {
    const g = computeGains(s, gains, ctx);
    for (const st in g) if (g[st]) addStat(s, st, g[st], res);
  }

  // ── People ─────────────────────────────────────────────
  const thr = r => cfg.affectionThresholds[r];
  function gateFor(def, rank) {
    const need = def.gates && def.gates[rank];
    return need ? { stat: def.gateStat, rank: need } : null;
  }
  function canRankUp(s, pid) {
    const p = s.people[pid], def = PEOPLE[pid];
    if (!p.met || p.rank >= 10) return false;
    if (p.pts < thr(p.rank + 1)) return false;
    const g = gateFor(def, p.rank + 1);
    return !g || statRank(s, g.stat) >= g.rank;
  }
  function signalCheck(s, pid) {
    const p = s.people[pid], def = PEOPLE[pid];
    if (!p.met || p.rank >= 10 || p.pts < thr(p.rank + 1)) return;
    const g = gateFor(def, p.rank + 1);
    if (g && statRank(s, g.stat) < g.rank) {
      if (p.gateSignaled !== p.rank + 1) { p.gateSignaled = p.rank + 1; addText(s, pid, fill(def.gatedText, { rank: g.rank })); }
    } else if (!p.signaled) {
      p.signaled = true; addText(s, pid, def.readyText);
    }
  }
  function addAffection(s, pid, pts) {
    const p = s.people[pid];
    p.pts = Math.max(thr(p.rank) || 0, p.pts + pts);
    signalCheck(s, pid);
  }
  function freeAt(def, day, slot) {
    const inList = list => (list || []).some(f => f.days.includes(day.wd) && f.slots.includes(slot) && (!f.seasons || f.seasons.includes(day.season)) && !(f.closed === 'federal' && day.federal));
    return inList(def.free) || inList(def.spots);
  }
  function spotAt(def, day, slot) {
    return (def.spots || []).find(f => f.days.includes(day.wd) && f.slots.includes(slot) && (!f.seasons || f.seasons.includes(day.season)) && !(f.closed === 'federal' && day.federal));
  }
  const isBirthday = (def, day) => def.birthday && def.birthday.slice(5) === day.iso.slice(5);

  // Spend a slot with someone: affection, then a rank-up scene if they're ready, otherwise a short hangout.
  function spendTime(s, pid, pts, res, why) {
    const p = s.people[pid], def = PEOPLE[pid], day = DAYS[s.day];
    let total = pts;
    const notes = [];
    if (isBirthday(def, day)) { total += cfg.birthdayBonus; notes.push(`It's ${def.short}'s birthday!`); }
    if ((isBirthday(def, day) || hasEvent(day, 'Christmas Eve') || hasEvent(day, 'Christmas Day') || hasEvent(day, "Valentine's Day")) && s.inventory.gifts > 0) {
      s.inventory.gifts--; s.log.gifts++; total += cfg.giftPoints;
      notes.push(fill(D.texts.giftGiven, { person: def.short }));
    }
    if (day.events.length) total += cfg.holidayTogetherBonus;
    p.last = s.day;
    if (p.stalled) p.stalled = false;
    const before = p.pts;
    p.pts = Math.max(thr(p.rank) || 0, p.pts + total);
    res.people.push({ pid, name: def.short, mood: why, delta: p.pts - before });
    notes.forEach(n => res.lines.push(['', n]));
    if (canRankUp(s, pid)) {
      s.pending = { type: 'rank', pid, rank: p.rank + 1 };
      res.scene = { type: 'rank', pid, rank: p.rank + 1 };
    } else {
      signalCheck(s, pid);
      const pool = def.hangouts.filter(h => h.min <= p.rank);
      if (pool.length && why === 'hangout') pick(pool).lines.forEach(l => res.lines.push(l));
    }
  }

  function startIntro(s, pid, res) {
    s.pending = { type: 'rank', pid, rank: 1 };
    res.scene = { type: 'rank', pid, rank: 1 };
  }

  // Called by the UI once a rank scene's choice is picked (or immediately, for a scene with no choice).
  function resolveScene(s, optionIndex) {
    const pend = s.pending;
    if (!pend) return null;
    s.pending = null;
    const def = PEOPLE[pend.pid], p = s.people[pend.pid];
    const scene = def.scenes[pend.rank];
    const opt = scene.choice ? scene.choice.options[optionIndex || 0] : null;
    const delta = opt ? cfg.choicePoints[opt.score] : 0;
    if (pend.rank === 1) { p.met = true; p.last = s.day; }
    p.rank = pend.rank;
    p.pts = Math.max(thr(p.rank), p.pts + delta);
    p.signaled = false;
    p.choices.push({ rank: pend.rank, score: opt ? opt.score : null, day: s.day });
    s.log.rankUps.push({ day: s.day, pid: pend.pid, rank: p.rank });
    signalCheck(s, pend.pid);
    return { reply: opt ? opt.reply : [], score: opt ? opt.score : null, rank: p.rank, name: def.short };
  }

  // ── Jobs ───────────────────────────────────────────────
  function shiftsAt(s, dayIdx, slot) {
    const day = DAYS[dayIdx];
    const out = [];
    s.jobs.forEach(j => {
      const def = JOBS[j.id];
      if (dayIdx <= j.hired || j.daysOff.includes(dayIdx)) return;
      const regular = def.shifts.find(sh => sh.slot === slot && sh.days.includes(day.wd));
      const crunch = (def.crunch || []).find(c => c.date === day.iso && c.slots.includes(slot));
      const extra = j.extra.find(e => e.day === dayIdx && e.slot === slot);
      if (day.federal && def.holidays !== 'open' && !crunch) return;
      if (regular || crunch || extra) out.push({ job: j, def, heavy: !!((regular && regular.heavy) || (extra && extra.heavy) || slot === 'late'), extra: !regular && !crunch, crunch: !!crunch });
    });
    return out;
  }
  function shiftPay(s, j, def) {
    const day = DAYS[s.day];
    let pay = def.pay + (j.raise || 0);
    let tips = 0;
    if (def.tips) tips = def.tips.base + def.tips.perRank * (statRank(s, def.tips.stat) - 1);
    tips = Math.round(tips * (0.8 + rand() * 0.4));
    const mult = day.federal ? cfg.holidayPay : 1;
    return { pay: Math.round(pay * mult), tips, holiday: mult > 1 };
  }
  function strike(s, j, res, why) {
    const def = JOBS[j.id];
    j.strikes++; j.lastStrike = s.day;
    res.notes.push(`${why} at ${def.employer}: strike ${j.strikes} of ${cfg.strikesToFire}.`);
    if (j.strikes >= cfg.strikesToFire) {
      s.jobs = s.jobs.filter(x => x !== j);
      s.log.firedFrom.push(def.id);
      addText(s, 'jobs', fill(D.texts.fired.body, { boss: def.boss }));
      res.notes.push(`You were fired from ${def.employer}.`);
    } else {
      addText(s, 'jobs', fill(D.texts.strike.body, { boss: def.boss, strikes: j.strikes, max: cfg.strikesToFire }));
    }
  }
  function doShift(s, sh, res) {
    const { job: j, def } = sh;
    const day = DAYS[s.day];
    const p = shiftPay(s, j, def);
    earn(s, p.pay + p.tips, `${def.employer} shift`);
    res.money.push({ label: p.holiday ? 'Holiday pay' : 'Pay', amount: p.pay });
    if (p.tips) res.money.push({ label: 'Tips', amount: p.tips });
    applyGains(s, def.gains, { slot: SLOTS[s.slot], tags: [] }, res);
    j.shifts++; s.log.shifts++; s.log.kinds.work++;
    if (sh.heavy) s.overslept = true;
    res.lines.push(['', pick(D.texts.shiftLines)]);
    if (def.coworker) {
      const cp = s.people[def.coworker];
      if (!cp.met) { if (!s.pending) startIntro(s, def.coworker, res); }
      else { addAffection(s, def.coworker, cfg.coworkerShiftPoints); res.people.push({ pid: def.coworker, name: PEOPLE[def.coworker].short, mood: 'coworker', delta: cfg.coworkerShiftPoints }); }
    }
    const pr = def.promotion;
    if (pr && !j.promoted && j.shifts >= pr.shifts && statRank(s, pr.stat) >= pr.rank) {
      j.promoted = true; j.raise = (j.raise || 0) + pr.raise; j.title = pr.title;
      addText(s, 'jobs', fill(D.texts.promoted.body, { boss: def.boss, title: pr.title, raise: money(pr.raise) }));
      res.notes.push(`Promoted to ${pr.title}! +${money(pr.raise)} a shift.`);
    }
    void day;
  }
  function applyJob(s, jobId) {
    const def = JOBS[jobId];
    if (s.jobs.some(j => j.id === jobId)) return 'You already work there.';
    if (s.applications.includes(jobId)) return 'Already applied.';
    if (s.jobs.length >= cfg.maxJobs) return `You can hold at most ${cfg.maxJobs} jobs.`;
    if (!reqMet(s, def.req)) return `Needs ${reqText(def.req)}.`;
    s.applications.push(jobId);
    addText(s, 'jobs', fill(D.texts.interviewReady, { employer: def.employer }));
    return null;
  }
  function quitJob(s, jobId) {
    s.jobs = s.jobs.filter(j => j.id !== jobId);
  }
  function hire(s, jobId) {
    const def = JOBS[jobId];
    s.applications = s.applications.filter(a => a !== jobId);
    s.jobs.push({ id: jobId, hired: s.day, strikes: 0, lastStrike: -1, shifts: 0, daysOff: [], extra: [], raise: 0, promoted: false, title: def.title });
    if (!s.log.jobsHeld.includes(jobId)) s.log.jobsHeld.push(jobId);
    addText(s, 'jobs', fill(D.texts.hired.body, { job: def.title, employer: def.employer }));
  }
  function requestDayOff(s, jobId, dayIdx) {
    const j = s.jobs.find(x => x.id === jobId);
    if (!j) return 'No such job.';
    if (dayIdx < s.day + cfg.daysOffNotice) return `Ask at least ${cfg.daysOffNotice} days ahead.`;
    if (!SLOTS.some(sl => shiftsAt(s, dayIdx, sl).some(x => x.job === j))) return 'No shift that day.';
    const m = DAYS[dayIdx].month;
    if (j.daysOff.filter(d => DAYS[d].month === m).length >= cfg.daysOffPerMonth) return `Only ${cfg.daysOffPerMonth} days off a month.`;
    j.daysOff.push(dayIdx);
    addText(s, 'jobs', fill(D.texts.dayOffOk.body, { boss: JOBS[jobId].boss, date: dayLabel(dayIdx) }));
    return null;
  }
  function answerOffer(s, offerId, accept) {
    const o = s.offers.find(x => x.id === offerId);
    s.texts.forEach(t => { if (t.action && t.action.offer === offerId) t.action.done = accept ? 'accepted' : 'declined'; });
    if (!o) return 'That offer has expired.';
    s.offers = s.offers.filter(x => x !== o);
    const j = s.jobs.find(x => x.id === o.job);
    if (accept && j) j.extra.push({ day: o.day, slot: o.slot, heavy: o.heavy });
    return null;
  }

  // ── What can happen in this slot ───────────────────────
  function activityStatus(s, act, day, slot, ignoreCash) {
    if (!act.slots.includes(slot)) return null;
    if (act.days && !act.days.includes(day.wd)) return null;
    if (act.seasons && !act.seasons.includes(day.season)) return null;
    if (act.tags && act.tags.includes('outdoor') && (day.weather === 'rain' || day.weather === 'snow')) return { locked: true, reason: day.weather === 'rain' ? 'Rained out' : 'Snowed out' };
    if (act.closed === 'federal' && day.federal) return { locked: true, reason: 'Closed for the holiday' };
    if (act.req && !reqMet(s, act.req)) return { locked: true, reason: `Needs ${reqText(act.req)}` };
    if (!ignoreCash && act.cost && act.cost > s.cash) return { locked: true, reason: 'Not enough cash' };
    return { locked: false };
  }
  function fxFor(s, gains, ctx) {
    const g = computeGains(s, gains, ctx);
    return Object.entries(g).filter(([, v]) => v).map(([k, v]) => ({ t: `${STAT[k].name.toUpperCase()} +${v}${v > (gains[k] || 0) ? ' ★' : ''}`, c: 'stat' }));
  }
  function companionsFor(s, day, slot) {
    return D.people.filter(def => s.people[def.id].met && freeAt(def, day, slot)).map(def => def.id);
  }
  function earnEstimate(s, e) { return e.base + e.perRank * (statRank(s, e.stat) - 1); }

  function options(s) {
    if (s.ended) return [];
    const day = DAYS[s.day], slot = SLOTS[s.slot];
    const opts = [];
    const shifts = shiftsAt(s, s.day, slot);
    if (slot === 'morning' && s.overslept) {
      return [{ key: 'oversleep', kind: 'oversleep', label: 'Sleep through the morning', place: 'Apartment 4B', desc: shifts.length ? 'You were out late, and you have a shift this morning. You\'re going to miss it.' : 'Last night took this morning with it.', fx: shifts.length ? [{ t: 'MISSES SHIFT', c: 'cost' }] : [] }];
    }
    shifts.forEach(sh => {
      const p = sh.def.pay + (sh.job.raise || 0);
      const fx = [{ t: `+${money(Math.round(p * (day.federal ? cfg.holidayPay : 1)))}${sh.def.tips ? ' + TIPS' : ''}`, c: 'cash' }];
      if (day.federal) fx.push({ t: 'HOLIDAY PAY', c: 'gold' });
      if (sh.heavy) fx.push({ t: 'LOSE NEXT MORNING', c: 'cost' });
      opts.push({ key: 'shift:' + sh.job.id, kind: 'shift', label: `Work: ${sh.def.title}`, place: sh.def.employer, desc: sh.crunch ? 'Holiday rush. Mandatory.' : sh.extra ? 'The extra shift you agreed to cover.' : 'Your scheduled shift.', fx });
    });
    D.people.forEach(def => {
      const p = s.people[def.id];
      (def.moments || []).forEach(m => {
        if (m.date === day.iso && m.slot === slot && p.met && p.rank >= m.minRank && !p.momentsDone.includes(m.id)) {
          opts.push({ key: 'moment:' + def.id + ':' + m.id, kind: 'moment', label: m.name, place: m.place, desc: 'One night only.', fx: [{ t: `${def.short.toUpperCase()} ♥♥`, c: 'love' }] });
        }
      });
    });
    s.invites.filter(i => i.day === s.day && i.slot === slot).forEach(inv => {
      const act = ACTS[inv.act], def = PEOPLE[inv.pid];
      const st = activityStatus(s, act, day, slot);
      if (!st) return;
      const fx = [{ t: `${def.short.toUpperCase()} ♥`, c: 'love' }];
      if (act.cost) fx.unshift({ t: `−${money(act.cost)}`, c: 'cost' });
      opts.push({ key: 'invite:' + inv.pid, kind: 'invite', label: `${act.name} with ${def.short}`, place: act.place, desc: `${def.short} invited you.`, fx: fx.concat(fxFor(s, act.gains, { slot, tags: act.tags })), locked: st.locked, reason: st.reason });
    });
    if ((slot === 'morning' || slot === 'afternoon') && !day.weekend && !day.federal) {
      s.applications.forEach(id => {
        const def = JOBS[id];
        const ok = statRank(s, 'courage') >= def.interviewCourage;
        opts.push({ key: 'interview:' + id, kind: 'interview', label: `Job interview: ${def.title}`, place: def.employer, desc: 'Get hired today if it goes well.', fx: [{ t: 'COURAGE +1', c: 'stat' }, { t: 'JOB', c: 'gold' }], locked: !ok, reason: ok ? null : `Too nervous. Needs Courage ${def.interviewCourage}` });
      });
    }
    D.events.forEach(ev => {
      if (!hasEvent(day, ev.on) || !ev.slots.includes(slot)) return;
      const locked = !!ev.cost && ev.cost > s.cash;
      const fx = [];
      if (ev.cost) fx.push({ t: `−${money(ev.cost)}`, c: 'cost' });
      fx.push(...fxFor(s, ev.gains, { slot, tags: ev.tags }));
      if (ev.earn) fx.push({ t: `+${money(earnEstimate(s, ev.earn))}`, c: 'cash' });
      if (ev.gift) fx.push({ t: 'GIFT +1', c: 'gold' });
      if (ev.meet && !s.people[ev.meet].met) fx.push({ t: 'NEW FACE', c: 'gold' });
      if (ev.group && D.people.some(p => s.people[p.id].met)) fx.push({ t: 'EVERYONE ♥', c: 'love' });
      const comps = ev.invite ? companionsFor(s, day, slot) : [];
      if (comps.length) fx.push({ t: '+ FRIEND', c: 'love' });
      opts.push({ key: 'event:' + ev.id, kind: 'event', label: ev.name, place: ev.place, desc: day.events.map(e => e.name).find(n => n === ev.on), fx, locked, reason: locked ? 'Not enough cash' : null, companions: comps });
    });
    D.people.forEach(def => {
      const sp = spotAt(def, day, slot);
      if (!sp) return;
      const p = s.people[def.id];
      const locked = !!sp.cost && sp.cost > s.cash;
      const fx = [];
      if (sp.cost) fx.push({ t: `−${money(sp.cost)}`, c: 'cost' });
      fx.push(...fxFor(s, sp.gains, { slot, tags: [] }));
      if (!p.met) {
        fx.push({ t: 'NEW FACE', c: 'gold' });
        opts.push({ key: 'meet:' + def.id, kind: 'meet', label: `Go to ${sp.place}`, place: sp.place, desc: def.meetTeaser, fx, locked, reason: locked ? 'Not enough cash' : null });
      } else {
        const ready = canRankUp(s, def.id) || (p.pts + cfg.hangoutPoints >= thr(p.rank + 1) && canRankUpIf(s, def.id));
        fx.push({ t: ready ? `${def.short.toUpperCase()} ♥ RANK UP` : `${def.short.toUpperCase()} ♥`, c: 'love' });
        opts.push({ key: 'hangout:' + def.id, kind: 'hangout', label: `Hang out with ${def.short}`, place: sp.place, desc: `Rank ${p.rank} · ${def.title}`, fx, locked, reason: locked ? 'Not enough cash' : null, ready });
      }
    });
    D.activities.forEach(act => {
      const st = activityStatus(s, act, day, slot);
      if (!st) return;
      const fx = [];
      if (act.cost) fx.push({ t: `−${money(act.cost)}`, c: 'cost' });
      fx.push(...fxFor(s, act.gains, { slot, tags: act.tags }));
      if (act.earn) fx.push({ t: `+${money(earnEstimate(s, act.earn))}`, c: 'cash' });
      if (act.gift) fx.push({ t: 'GIFT +1', c: 'gold' });
      if (act.heavy) fx.push({ t: 'LOSE NEXT MORNING', c: 'cost' });
      const comps = act.invite ? companionsFor(s, day, slot) : [];
      if (comps.length && !st.locked) fx.push({ t: '+ FRIEND', c: 'love' });
      opts.push({ key: 'act:' + act.id, kind: act.scroll ? 'scroll' : 'activity', cat: act.cat, label: act.name, place: act.place, desc: '', fx, locked: st.locked, reason: st.reason, companions: comps });
    });
    if (shifts.length) opts.forEach(o => { if (o.kind !== 'shift') o.fx = [{ t: 'CALL OUT', c: 'cost' }].concat(o.fx); });
    const order = { shift: 0, moment: 1, invite: 2, interview: 3, event: 4, meet: 5, hangout: 6, activity: 7, scroll: 9 };
    const catOrder = { stat: 0, money: 1, other: 2 };
    return opts.map((o, i) => ({ o, i })).sort((a, b) => (!!a.o.locked - !!b.o.locked) || (order[a.o.kind] - order[b.o.kind]) || ((catOrder[a.o.cat] || 0) - (catOrder[b.o.cat] || 0)) || (a.i - b.i)).map(x => x.o);
  }
  function canRankUpIf(s, pid) {
    const p = s.people[pid], def = PEOPLE[pid];
    if (p.rank >= 10) return false;
    const g = gateFor(def, p.rank + 1);
    return !g || statRank(s, g.stat) >= g.rank;
  }

  // ── Doing things ───────────────────────────────────────
  function prefFor(def, actId) {
    if (def.loves.includes(actId)) return 'loves';
    if (def.likes.includes(actId)) return 'likes';
    if (def.hates.includes(actId)) return 'hates';
    return 'neutral';
  }
  function doActivity(s, act, res, companion, extraPts) {
    const slot = SLOTS[s.slot];
    if (act.tags && act.tags.includes('focus') && !companion) {
      const p = cfg.phoneTemptation[statRank(s, 'discipline') - 1] || 0;
      if (rand() < p) {
        res.tempted = true; s.log.tempted++; s.log.kinds.scroll++;
        res.lines.push(['', pick(D.texts.phoneTemptation)]);
        res.notes.push(`The phone won. (Higher Discipline makes this rarer.)`);
        return;
      }
    }
    if (act.cost) { spend(s, act.cost, act.name, 'activities'); res.money.push({ label: 'Spent', amount: -act.cost }); }
    applyGains(s, act.gains, { slot, tags: act.tags }, res);
    if (act.earn) { const amt = Math.round(earnEstimate(s, act.earn) * (0.85 + rand() * 0.3)); earn(s, amt, act.name); res.money.push({ label: 'Earned', amount: amt }); }
    if (act.gift) { s.inventory.gifts++; res.notes.push(`You now have ${s.inventory.gifts} gift${s.inventory.gifts > 1 ? 's' : ''} to give (on a birthday, Christmas or Valentine's Day).`); }
    if (act.heavy) s.overslept = true;
    if (act.text) res.lines.push(['', pick(act.text)]);
    s.log.counts[act.name] = (s.log.counts[act.name] || 0) + 1;
    const kind = act.scroll ? 'scroll' : (companion ? 'social' : (act.cat === 'money' ? 'money' : act.cat === 'other' ? 'other' : 'stat'));
    s.log.kinds[kind]++;
    if (companion) {
      const def = PEOPLE[companion];
      const pref = prefFor(def, act.id);
      spendTime(s, companion, cfg.invitePoints[pref] + (extraPts || 0), res, pref);
    }
  }

  function choose(s, key, companion) {
    if (s.pending) throw new Error('Resolve the current scene first.');
    const opts = options(s);
    const opt = opts.find(o => o.key === key);
    if (!opt) throw new Error('Not an option right now: ' + key);
    if (opt.locked) throw new Error('Locked: ' + opt.reason);
    const day = DAYS[s.day], slot = SLOTS[s.slot];
    const res = { key, title: opt.label, place: opt.place, kind: opt.kind, lines: [], gains: [], money: [], notes: [], people: [], scene: null, dayEnd: null };
    const cashBefore = s.cash;

    const shifts = shiftsAt(s, s.day, slot);
    const worked = opt.kind === 'shift' ? opt.key.slice(6) : null;
    shifts.forEach(sh => { if (sh.job.id !== worked) strike(s, sh.job, res, opt.kind === 'oversleep' ? 'Overslept through a shift' : 'Called out'); });

    const [kind, id, sub] = key.split(':');
    if (kind === 'oversleep') {
      s.overslept = false; s.log.kinds.lost++;
      res.lines.push(['', 'You wake up at noon with your face in the pillow. The morning is gone.']);
    } else if (kind === 'shift') {
      doShift(s, shifts.find(sh => sh.job.id === id), res);
    } else if (kind === 'act') {
      doActivity(s, ACTS[id], res, companion);
    } else if (kind === 'event') {
      const ev = EVENTS[id];
      doActivity(s, ev, res, companion);
      s.log.events.push({ day: s.day, name: ev.name });
      if (ev.meet && !s.people[ev.meet].met && !s.pending) startIntro(s, ev.meet, res);
      if (ev.group) {
        D.people.forEach(def => {
          const p = s.people[def.id];
          if (!p.met || def.id === companion) return;
          p.last = s.day; p.stalled = false;
          addAffection(s, def.id, cfg.hangoutPoints + cfg.holidayTogetherBonus);
          res.people.push({ pid: def.id, name: def.short, mood: 'group', delta: cfg.hangoutPoints + cfg.holidayTogetherBonus });
        });
      }
    } else if (kind === 'invite') {
      const inv = s.invites.find(i => i.pid === id && i.day === s.day && i.slot === slot);
      s.invites = s.invites.filter(i => i !== inv);
      doActivity(s, ACTS[inv.act], res, id, cfg.invitedByThemBonus);
    } else if (kind === 'interview') {
      const def = JOBS[id];
      addStat(s, 'courage', 1, res);
      hire(s, id);
      s.log.kinds.other++;
      res.lines.push(['', `The interview at ${def.employer} goes better than you feared. They shake your hand at the end.`]);
      res.notes.push(`Hired: ${def.title} at ${def.employer}. Shifts start tomorrow. Check the planner.`);
    } else if (kind === 'meet' || kind === 'hangout') {
      const def = PEOPLE[id], sp = spotAt(def, day, slot);
      if (sp.cost) { spend(s, sp.cost, sp.place, 'activities'); res.money.push({ label: 'Spent', amount: -sp.cost }); }
      applyGains(s, sp.gains, { slot, tags: [] }, res);
      s.log.kinds.social++;
      if (kind === 'meet') startIntro(s, id, res);
      else spendTime(s, id, cfg.hangoutPoints, res, 'hangout');
    } else if (kind === 'moment') {
      const def = PEOPLE[id], m = def.moments.find(x => x.id === sub);
      const p = s.people[id];
      p.momentsDone.push(m.id); p.last = s.day; p.stalled = false;
      s.log.moments.push({ day: s.day, pid: id, name: m.name });
      s.log.kinds.social++;
      res.scene = { type: 'moment', pid: id, lines: m.lines };
      const before = p.pts;
      addAffection(s, id, m.points);
      res.people.push({ pid: id, name: def.short, mood: 'moment', delta: p.pts - before });
    }

    s.today[slot] = { label: opt.label, kind: opt.kind };
    res.cashDelta = s.cash - cashBefore;
    advance(s, res);
    return res;
  }

  function advance(s, res) {
    s.slot++;
    if (s.slot >= SLOTS.length) {
      res.dayEnd = endDay(s);
    }
  }

  function endDay(s) {
    const day = DAYS[s.day];
    const notes = [];
    s.jobs.forEach(j => {
      const def = JOBS[j.id];
      if (day.federal && def.holidays === 'paid' && s.day > j.hired) {
        const n = def.shifts.filter(sh => sh.days.includes(day.wd)).length;
        if (n) { const amt = earn(s, def.pay * n, `${def.employer} paid holiday`); notes.push(`Paid holiday from ${def.employer}: +${money(amt)}`); }
      }
    });
    if (day.rent) {
      if (s.cash < cfg.rent) {
        s.missedRents++;
        spend(s, cfg.rent + cfg.lateFee, 'Rent + late fee', 'rent');
        addText(s, 'landlord', fill(D.texts.rentLate.body, { fee: money(cfg.lateFee) }));
        notes.push(`Rent was short. Charged ${money(cfg.rent)} + ${money(cfg.lateFee)} late fee. Balance: ${money(s.cash)}.`);
        if (s.missedRents === cfg.evictAfterMissedRents - 1) addText(s, 'landlord', D.texts.evictionWarning.body);
        if (s.missedRents >= cfg.evictAfterMissedRents) s.ended = 'evicted';
      } else {
        s.missedRents = 0;
        spend(s, cfg.rent, 'Rent', 'rent');
        addText(s, 'bank', fill(D.texts.rentPaid.body, { amount: money(cfg.rent), balance: money(s.cash) }));
        notes.push(`Rent paid: −${money(cfg.rent)}.`);
      }
    }
    cfg.bills.forEach(b => {
      if (b.dayOfMonth === day.dom) {
        spend(s, b.amount, b.name, 'bills');
        notes.push(`${b.name}: −${money(b.amount)}.`);
      }
    });
    if (cfg.bills.some(b => b.dayOfMonth === day.dom) && s.cash < 0) addText(s, 'bank', fill(D.texts.overdrawn.body, { balance: money(s.cash) }));
    D.people.forEach(def => (def.moments || []).forEach(m => {
      const p = s.people[def.id];
      if (m.date === day.iso && p.met && p.rank >= m.minRank && !p.momentsDone.includes(m.id)) s.log.missed.push({ day: s.day, pid: def.id, name: m.name });
    }));
    s.invites = s.invites.filter(i => i.day > s.day);
    s.offers = s.offers.filter(o => o.day > s.day);
    s.day++; s.slot = 0; s.today = {};
    if (s.day >= DAYS.length && !s.ended) s.ended = 'complete';
    const morning = [];
    if (!s.ended) startDay(s, { notes: morning });
    return { notes, morning, ended: s.ended };
  }

  function startDay(s, ctx) {
    const day = DAYS[s.day];
    const notes = ctx.notes || [];
    if (day.wd === cfg.groceries.weekday) {
      spend(s, cfg.groceries.amount, 'Groceries', 'groceries');
      notes.push(`Groceries: −${money(cfg.groceries.amount)}.`);
    }
    D.texts.scheduled.forEach(t => { if (t.date === day.iso) addText(s, t.from, t.body); });
    const ahead = DAYS[s.day + D.texts.rentReminder.daysBefore];
    if (ahead && ahead.rent) addText(s, 'landlord', fill(D.texts.rentReminder.body, { amount: money(cfg.rent) }));
    if (s.day > 2 && rand() < D.texts.momChance) addText(s, 'mom', pick(D.texts.mom));
    s.jobs.forEach(j => {
      if (j.strikes > 0 && s.day - j.lastStrike >= cfg.strikeDecayDays) { j.strikes--; j.lastStrike = s.day; }
      const def = JOBS[j.id];
      (def.crunch || []).forEach(c => {
        const idx = DAYS.findIndex(d => d.iso === c.date);
        if (idx - s.day === 3 && !s.flags['crunch:' + j.id + ':' + c.date]) {
          s.flags['crunch:' + j.id + ':' + c.date] = true;
          if (!s.flags['crunchNote:' + j.id + ':' + DAYS[idx].month]) { s.flags['crunchNote:' + j.id + ':' + DAYS[idx].month] = true; addText(s, 'jobs', fill(D.texts.crunch.body, { boss: def.boss })); }
        }
      });
    });
    D.people.forEach(def => {
      const p = s.people[def.id];
      if (!p.met) return;
      if (isBirthday(def, day)) addText(s, def.id, def.birthdayText);
      if (p.rank >= 2 && !p.stalled && s.day - p.last > cfg.stallDays) { p.stalled = true; addText(s, def.id, def.stallText); }
      (def.moments || []).forEach(m => {
        const idx = DAYS.findIndex(d => d.iso === m.date);
        if (idx - s.day === 3 && p.rank >= m.minRank) addText(s, def.id, fill(D.texts.momentReminder, { moment: m.name, date: dayLabel(idx), slot: SLOT_NAME[m.slot] }));
      });
      if (day.wd === 1 && p.rank >= 2 && !p.stalled && rand() < cfg.weeklyInviteChance) createInvite(s, def);
    });
    s.jobs.forEach(j => { if (rand() < cfg.shiftOfferChance) createOffer(s, j); });
  }

  function createInvite(s, def) {
    const cands = [];
    for (let d = s.day + 1; d <= Math.min(s.day + 6, DAYS.length - 1); d++) {
      const day = DAYS[d];
      SLOTS.forEach(slot => {
        if (!freeAt(def, day, slot) || s.invites.some(i => i.day === d && i.slot === slot)) return;
        def.loves.concat(def.likes).forEach(aid => {
          const act = ACTS[aid];
          if (!act || !act.invite) return;
          const st = activityStatus(s, act, day, slot, true);
          if (st && !st.locked) cands.push({ d, slot, aid, w: def.loves.includes(aid) ? 2 : 1 });
        });
      });
    }
    if (!cands.length) return;
    const weighted = cands.flatMap(c => Array(c.w).fill(c));
    const c = pick(weighted);
    s.invites.push({ pid: def.id, day: c.d, slot: c.slot, act: c.aid });
    addText(s, def.id, fill(pick(def.inviteTexts), { act: ACTS[c.aid].name, when: `${DAYS[c.d].weekday} ${SLOT_NAME[c.slot].toLowerCase()}` }));
  }
  function createOffer(s, j) {
    const def = JOBS[j.id];
    if (!def.offers) return;
    const cands = [];
    for (let d = s.day + 1; d <= Math.min(s.day + 4, DAYS.length - 1); d++) {
      def.offers.forEach(o => {
        if (!o.days.includes(DAYS[d].wd)) return;
        if (shiftsAt(s, d, o.slot).length) return;
        cands.push({ d, slot: o.slot, heavy: !!o.heavy });
      });
    }
    if (!cands.length) return;
    const c = pick(cands);
    const id = (s.flags.offerSeq = (s.flags.offerSeq || 0) + 1);
    const pay = shiftPay(s, j, def).pay;
    s.offers.push({ id, job: j.id, day: c.d, slot: c.slot, heavy: c.heavy, pay });
    const who = def.coworker && s.people[def.coworker].met ? PEOPLE[def.coworker].short : def.boss;
    addText(s, 'jobs', fill(D.texts.shiftOffer.body, { who, slot: SLOT_NAME[c.slot].toLowerCase(), date: dayLabel(c.d), pay: money(pay) }), { type: 'offer', offer: id });
  }

  // ── Phone app helpers ──────────────────────────────────
  function upcomingBills(s) {
    const out = [];
    for (let d = s.day; d < Math.min(DAYS.length, s.day + 31); d++) {
      const day = DAYS[d];
      if (day.rent) out.push({ day: d, label: 'Rent', amount: cfg.rent });
      cfg.bills.forEach(b => { if (b.dayOfMonth === day.dom) out.push({ day: d, label: b.name, amount: b.amount }); });
      if (d > s.day && day.wd === cfg.groceries.weekday) out.push({ day: d, label: 'Groceries', amount: cfg.groceries.amount });
    }
    return out;
  }
  function slotPlan(s, d, slot) {
    const day = DAYS[d];
    const items = [];
    shiftsAt(s, d, slot).forEach(sh => items.push({ t: sh.def.employer, c: 'shift' }));
    s.invites.filter(i => i.day === d && i.slot === slot).forEach(i => items.push({ t: `${PEOPLE[i.pid].short}: ${ACTS[i.act].name}`, c: 'invite' }));
    D.people.forEach(def => (def.moments || []).forEach(m => { if (m.date === day.iso && m.slot === slot && s.people[def.id].met && s.people[def.id].rank >= m.minRank) items.push({ t: m.name, c: 'moment' }); }));
    D.events.forEach(ev => { if (hasEvent(day, ev.on) && ev.slots.includes(slot)) items.push({ t: ev.name, c: 'event' }); });
    D.people.forEach(def => { if (s.people[def.id].met && spotAt(def, day, slot)) items.push({ t: def.short, c: 'person' }); });
    return items;
  }
  function peopleSummary(s) {
    return D.people.map(def => {
      const p = s.people[def.id];
      const g = gateFor(def, p.rank + 1);
      const ready = p.met && p.rank < 10 && p.pts >= thr(p.rank + 1);
      const gated = ready && g && statRank(s, g.stat) < g.rank;
      return {
        id: def.id, met: p.met, name: def.name, short: def.short, title: def.title, color: def.color, rank: p.rank, bio: def.bio,
        ready: ready && !gated, gated: gated ? `${STAT[g.stat].name} ${g.rank}` : null, stalled: p.stalled,
        progress: p.rank >= 10 ? 1 : p.met ? Math.min(1, (p.pts - thr(p.rank)) / (thr(p.rank + 1) - thr(p.rank))) : 0,
        birthday: def.birthday, spots: def.spots, loves: p.rank >= 3 ? def.loves.map(a => ACTS[a] && ACTS[a].name).filter(Boolean) : null,
        hates: p.rank >= 5 ? def.hates.map(a => ACTS[a] && ACTS[a].name).filter(Boolean) : null,
      };
    });
  }
  function jobListings(s) {
    return D.jobs.map(def => ({
      def, held: s.jobs.find(j => j.id === def.id) || null, applied: s.applications.includes(def.id),
      reqOk: reqMet(s, def.req), reqText: reqText(def.req) || 'None',
      shiftText: def.shifts.map(sh => `${sh.days.map(d => WEEKDAYS[d].slice(0, 3)).join('/')} ${SLOT_NAME[sh.slot]}`).join(', '),
    }));
  }

  // ── Year in review ─────────────────────────────────────
  function review(s) {
    const people = peopleSummary(s).filter(p => p.met).sort((a, b) => b.rank - a.rank);
    const counts = Object.entries(s.log.counts).sort((a, b) => b[1] - a[1]).slice(0, 5);
    const k = s.log.kinds;
    const top = Object.entries({ work: k.work, stats: k.stat, people: k.social, phone: k.scroll }).sort((a, b) => b[1] - a[1])[0][0];
    const verdicts = {
      work: 'A year of showing up. You kept the lights on, and then some.',
      stats: 'A year of becoming someone. You spent it building yourself.',
      people: 'A year of people. You came to a city of strangers and left it full of friends.',
      phone: 'A year on the phone. It went by fast. You\'re not sure where.',
    };
    return {
      ended: s.ended, name: s.name, daysPlayed: Math.min(s.day, DAYS.length), cash: s.cash, earned: s.log.earned, spent: s.log.spent, spentBy: s.log.spentBy,
      stats: STAT_IDS.map(id => statInfo(s, id)), people, best: people[0] || null,
      endings: D.people.filter(def => s.people[def.id].rank >= 10).map(def => def.ending),
      kinds: k, topActivities: counts, events: s.log.events, moments: s.log.moments, missed: s.log.missed, tempted: s.log.tempted,
      jobsHeld: s.log.jobsHeld.map(id => JOBS[id].employer), fired: s.log.firedFrom.map(id => JOBS[id].employer), shifts: s.log.shifts, gifts: s.log.gifts,
      verdict: s.ended === 'evicted' ? 'The year ended early, with a notice on the door. Money was the wall you hit.' : verdicts[top],
    };
  }

  LS.engine = {
    SLOTS, SLOT_NAME, WEEKDAYS, MONTHS, STAT_IDS, DAYS, PEOPLE, JOBS, ACTS, EVENTS,
    money, fill, dayLabel, bonusRulesFor, contactName,
    newGame, options, choose, resolveScene, statRank, statInfo, shiftsAt, applyJob, quitJob, requestDayOff, answerOffer,
    upcomingBills, slotPlan, peopleSummary, jobListings, review, canRankUp,
    sceneFor: (pid, rank) => PEOPLE[pid].scenes[rank],
  };
})();
