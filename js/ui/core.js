// Shared UI: helpers, saving, input, title and new-game screens, the top bar, and what happens after you pick something.
// Screens live in the other js/ui/ files and hang their functions on LS.ui. They read and change state only through LS.engine.
(function () {
  const LS = window.LS, E = LS.engine, D = LS.data;
  const U = LS.ui = {};
  const SAVE_KEY = 'lifesim.save.v1';
  U.app = document.getElementById('app');
  U.S = null;                      // game state
  U.view = { loc: null };          // which location screen is open (null = the map)

  const esc = U.esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  U.nm = t => esc(E.fill(t, { name: U.S ? U.S.name : '' }));
  U.$ = (sel, root) => (root || document).querySelector(sel);
  U.money = E.money;
  U.WX = { clear: '☀ CLEAR', rain: '☂ RAIN', snow: '❄ SNOW', hot: '🔥 HEAT WAVE' };
  U.tod = slot => (slot === 'evening' ? 'evening' : slot === 'late' ? 'night' : 'day');

  // ── Save ───────────────────────────────────────────────
  U.save = () => { try { localStorage.setItem(SAVE_KEY, JSON.stringify(U.S)); } catch (e) { /* storage full or blocked */ } };
  U.loadSave = () => { try { const t = localStorage.getItem(SAVE_KEY); return t ? E.upgrade(JSON.parse(t)) : null; } catch (e) { return null; } };

  // ── Keyboard: the topmost handler gets the key ─────────
  const keys = [];
  document.addEventListener('keydown', e => { const h = keys[keys.length - 1]; if (h) h(e); });
  U.pushKeys = h => { keys.push(h); return () => { const i = keys.lastIndexOf(h); if (i >= 0) keys.splice(i, 1); }; };
  U.isGo = e => e.key === 'Enter' || e.key === ' ';

  U.layer = (cls, html) => {
    const el = document.createElement('div');
    el.className = cls;
    el.innerHTML = html;
    document.body.appendChild(el);
    return el;
  };
  U.toast = (msg, done) => {
    const el = U.layer('overlay', `<div class="card"><p>${esc(msg)}</p><div class="actions"><button class="btn small"><span>OK</span></button></div></div>`);
    const off = U.pushKeys(e => { if (U.isGo(e) || e.key === 'Escape') { e.preventDefault(); close(); } });
    function close() { off(); el.remove(); if (done) done(); }
    el.querySelector('button').onclick = close;
  };
  // In-game yes/no dialog (browser confirm() is blocked inside some hosts' frames).
  U.ask = (msg, yes, onYes, onNo) => {
    const el = U.layer('overlay', `<div class="card"><p>${esc(msg)}</p><div class="actions"><button class="btn small" data-v="0"><span>CANCEL</span></button><button class="btn small primary" data-v="1"><span>${esc(yes)}</span></button></div></div>`);
    const off = U.pushKeys(e => { if (e.key === 'Escape') { e.preventDefault(); done(false); } if (e.key === 'Enter') { e.preventDefault(); done(true); } });
    function done(v) { off(); el.remove(); if (v) onYes(); else if (onNo) onNo(); }
    el.querySelectorAll('button').forEach(b => b.onclick = () => done(b.dataset.v === '1'));
  };
  // A vertical list of slanted buttons with arrow-key and mouse selection. Returns a function that removes its key handler.
  U.btnMenu = (btns, act, extraKeys) => {
    let i = Math.max(0, btns.findIndex(b => b.classList.contains('sel')));
    const hl = () => btns.forEach((b, j) => b.classList.toggle('sel', j === i));
    btns.forEach((b, j) => { b.onclick = () => act(b, j); b.onmouseenter = () => { i = j; hl(); }; });
    hl();
    return U.pushKeys(e => {
      if (e.key === 'ArrowDown') { i = (i + 1) % btns.length; hl(); e.preventDefault(); }
      else if (e.key === 'ArrowUp') { i = (i - 1 + btns.length) % btns.length; hl(); e.preventDefault(); }
      else if (U.isGo(e)) { e.preventDefault(); act(btns[i], i); }
      else if (extraKeys) extraKeys(e);
    });
  };

  // ── Title ──────────────────────────────────────────────
  U.titleScreen = function titleScreen() {
    document.body.className = '';
    const sv = U.loadSave();
    const items = [];
    if (sv && !sv.ended) items.push(['cont', `CONTINUE · DAY ${sv.day + 1} · ${esc(sv.name)}`, 'primary']);
    if (sv && sv.ended) items.push(['review', `${esc(sv.name)}'S YEAR IN REVIEW`, 'primary']);
    items.push(['new', 'NEW GAME', '']);
    items.push(['how', 'HOW TO PLAY', '']);
    U.app.innerHTML = `<div class="title-screen">
      <div class="title-logo">${esc(D.config.title)}<small>ONE YEAR · ONE CITY · MAYBE ONE PERSON</small></div>
      <div class="title-menu">${items.map(([a, t, c], i) => `<button class="btn ${c} ${i === 0 ? 'sel' : ''}" data-a="${a}"><span>${t}</span></button>`).join('')}</div>
      <div class="title-note">Saves automatically in this browser. Mature themes, nothing explicit. Keyboard: arrows, Enter, P for phone, Esc to go back.</div></div>`;
    const off = U.btnMenu([...U.app.querySelectorAll('.title-menu .btn')], b => {
      const a = b.dataset.a;
      off();
      if (a === 'cont') { U.S = sv; U.view.loc = null; U.startPlaying(); }
      else if (a === 'review') { U.S = sv; U.reviewScreen(); }
      else if (a === 'new') {
        if (sv && !sv.ended) return U.ask('Start over? Your current year will be erased.', 'START OVER', () => U.nameScreen(), () => U.titleScreen());
        U.nameScreen();
      } else if (a === 'how') U.howToPlay(() => U.titleScreen());
    });
  };

  U.howToPlay = function howToPlay(done) {
    const el = U.layer('overlay', `<div class="card"><h2><span>HOW TO PLAY</span></h2><div class="place">One year in a new city</div>
      <p>Every day has four slots: <b>Morning, Afternoon, Evening and Late Night</b>. Each slot, pick a place on the <b>city map</b>, then pick what to do there. You can't do everything. The year you end up with reflects what you chose.</p>
      <p><b>Money:</b> rent is due on the 1st, bills on the 15th, groceries every Monday. Get a job from the phone's JOBS tab. Shifts are fixed: skip one and you get a strike. Three strikes and you're fired.</p>
      <p><b>Stats:</b> six social stats with five ranks each. They unlock jobs, activities and people's later stories. Watch for bonus days, like rain doubling Knowledge.</p>
      <p><b>People:</b> their faces show on the map where they hang out. Spend time with someone to get closer. When they're ready, your next hangout plays their next story scene. What you say matters.</p>
      <p><b>Romance:</b> some people might be into you. Choices marked 💗 are flirting. At Rank 9 you can tell them how you feel. Then plan dates from the phone. One partner at a time: flirting or dating on the side can get you caught.</p>
      <p><b>The phone</b> (P) has texts, bank, jobs, calendar, a weekly planner, stats and people. Late nights cost you the next morning.</p>
      <div class="actions"><button class="btn primary"><span>GOT IT</span></button></div></div>`);
    const off = U.pushKeys(e => { if (U.isGo(e) || e.key === 'Escape') { e.preventDefault(); close(); } });
    function close() { off(); el.remove(); if (done) done(); }
    el.querySelector('button').onclick = close;
  };

  const GENDER_LABEL = { woman: 'A WOMAN', man: 'A MAN', nonbinary: 'NONBINARY' };
  function genderButtons(cur) {
    return E.GENDERS.map(g => `<button class="btn small gbtn ${g === cur ? 'on' : ''}" data-g="${g}"><span>${GENDER_LABEL[g]}</span></button>`).join('');
  }
  U.nameScreen = function nameScreen() {
    let gender = 'woman';
    U.app.innerHTML = `<div class="title-screen"><div class="name-box">
      <label><span>WHAT'S YOUR NAME?</span></label>
      <input id="nm" maxlength="16" placeholder="Your name" autocomplete="off">
      <label class="small"><span>YOU ARE…</span></label>
      <div class="genders">${genderButtons(gender)}</div>
      <div class="gnote">This decides who might be into you. Everyone can be your friend.</div>
      <button class="btn primary" id="go"><span>START THE YEAR</span></button>
      <button class="btn small" id="back"><span>BACK</span></button></div></div>`;
    const input = U.$('#nm');
    input.focus();
    const wire = () => U.app.querySelectorAll('.gbtn').forEach(b => b.onclick = () => { gender = b.dataset.g; U.app.querySelectorAll('.gbtn').forEach(x => x.classList.toggle('on', x === b)); });
    wire();
    const go = () => {
      const name = input.value.trim().replace(/[{}<>]/g, '') || 'Sam';
      off();
      U.S = E.newGame(name, gender);
      U.view.loc = null;
      U.save();
      U.playLines(D.story.opening, { banner: { k: 'DAY 1', n: 'A NEW CITY', tt: 'April' }, bg: 'home', tod: 'night' }, () => U.howToPlay(() => U.startPlaying()));
    };
    const off = U.pushKeys(e => { if (e.key === 'Enter') { e.preventDefault(); go(); } if (e.key === 'Escape') { off(); U.titleScreen(); } });
    U.$('#go').onclick = go;
    U.$('#back').onclick = () => { off(); U.titleScreen(); };
  };
  // Saves from before romance existed don't know the player's gender.
  function askGender(done) {
    let gender = null;
    const el = U.layer('overlay', `<div class="card"><h2><span>ONE QUESTION</span></h2><div class="place">New in this version: romance</div>
      <p>Who are you? This decides who might be into you. Everyone can still be your friend.</p><div class="genders">${genderButtons(null)}</div>
      <div class="actions"><button class="btn primary" id="gok" disabled><span>CONTINUE</span></button></div></div>`);
    el.querySelectorAll('.gbtn').forEach(b => b.onclick = () => { gender = b.dataset.g; el.querySelectorAll('.gbtn').forEach(x => x.classList.toggle('on', x === b)); el.querySelector('#gok').disabled = false; });
    el.querySelector('#gok').onclick = () => { el.remove(); E.setGender(U.S, gender); U.save(); done(); };
  }

  U.startPlaying = function startPlaying() {
    if (U.S.ended) return U.endGame();
    if (!U.S.player.gender) return askGender(() => U.startPlaying());
    U.renderGame();
    if (U.S.pending) U.playPending(() => U.afterScenes(null));
    else if (U.S.queue.length) U.playQueue(() => U.renderGame());
  };

  // ── The current screen: the map, or a location ─────────
  let screenOff = null;
  U.setScreenKeys = h => { if (screenOff) screenOff(); screenOff = h ? U.pushKeys(h) : null; };
  U.renderGame = function renderGame() {
    U.setScreenKeys(null);
    const S = U.S;
    if (S.ended) return U.endGame();
    const day = E.DAYS[S.day];
    document.body.className = `season-${day.season} tod-${U.tod(E.SLOTS[S.slot])}`;
    const opts = E.options(S);
    if (opts.length === 1 && opts[0].kind === 'oversleep') U.view.loc = 'home';
    if (U.view.loc) U.renderLocation(U.view.loc, opts);
    else U.renderMap(opts);
  };
  U.goMap = () => { U.view.loc = null; U.companionFor = null; U.calledOutOk = false; U.renderGame(); };
  U.goLoc = id => { U.view.loc = id; U.companionFor = null; U.renderGame(); };

  // ── Top bar ────────────────────────────────────────────
  U.hud = function hud() {
    const S = U.S, day = E.DAYS[S.day], slot = E.SLOTS[S.slot];
    const bills = E.upcomingBills(S).filter(b => b.label !== 'Groceries');
    const next = bills[0];
    const inDays = next ? next.day - S.day : 0;
    const unread = S.texts.filter(t => !t.read).length;
    const chips = [];
    if (day.rent) chips.push(['rent', 'RENT DUE']);
    day.events.forEach(e => chips.push(['hol', e.name]));
    chips.push(['wx', U.WX[day.weather] || day.weather]);
    E.bonusRulesFor(day).forEach(b => chips.push(['bonus', b.label]));
    const ro = E.romanceSummary(S);
    const partner = ro.partner ? E.PEOPLE[ro.partner] : null;
    return `<div class="hud">
      <div class="hud-date"><div class="mon">${day.monthName.slice(0, 3).toUpperCase()}</div><div class="num">${String(day.dom).padStart(2, '0')}</div>
        <div class="when"><div class="wd">${day.weekday.toUpperCase().slice(0, 3)}</div><div class="dc">DAY ${day.num}/365 · ${day.season.toUpperCase()}</div></div></div>
      <div class="hud-slots">${E.SLOTS.map((sl, i) => `<div class="slot ${i === S.slot ? 'now' : i < S.slot ? 'done' : ''}" title="${i < S.slot && S.today[sl] ? esc(S.today[sl].label) : ''}">${E.SLOT_NAME[sl]}</div>`).join('')}</div>
      <div class="hud-chips chips">${chips.map(([c, t]) => `<span class="chip ${c}">${esc(t)}</span>`).join('')}</div>
      <div class="hud-right">
        ${partner ? `<button class="hud-love" id="hLove" style="--pc:${partner.color}" title="Closeness with ${esc(partner.short)}">♥ ${esc(partner.short.toUpperCase())}<i style="width:${ro.closeness}%"></i></button>` : ''}
        <div class="hud-cash"><div class="amt ${S.cash < 0 ? 'neg' : ''}">${U.money(S.cash)}</div><div class="due">${next ? `${esc(next.label.toUpperCase())} ${inDays === 0 ? 'TONIGHT' : inDays === 1 ? 'TOMORROW' : `IN ${inDays}D`}` : ''}</div></div>
        <button class="hud-btn" id="hPhone">📱 PHONE${unread ? `<i>${unread}</i>` : ''}</button>
        <button class="hud-btn" id="hMenu">☰</button>
      </div></div>`;
  };
  U.wireHud = function wireHud() {
    U.$('#hPhone').onclick = () => U.openPhone();
    U.$('#hMenu').onclick = () => sysMenu();
    if (U.$('#hLove')) U.$('#hLove').onclick = () => U.openPhone('people');
  };
  function sysMenu() {
    const el = U.layer('overlay', `<div class="card"><h2><span>MENU</span></h2><div class="title-menu" style="margin-top:16px">
      <button class="btn sel" data-a="back"><span>BACK TO THE GAME</span></button>
      <button class="btn" data-a="stats"><span>STATS</span></button>
      <button class="btn" data-a="how"><span>HOW TO PLAY</span></button>
      <button class="btn" data-a="quit"><span>SAVE &amp; QUIT TO TITLE</span></button></div></div>`);
    const off = U.btnMenu([...el.querySelectorAll('.btn')], b => {
      off(); el.remove();
      const a = b.dataset.a;
      if (a === 'stats') U.openPhone('stats');
      else if (a === 'how') U.howToPlay();
      else if (a === 'quit') { U.save(); U.setScreenKeys(null); U.titleScreen(); }
    }, e => { if (e.key === 'Escape') { off(); el.remove(); } });
  }

  // ── Choosing something ─────────────────────────────────
  // Warn before calling out of a shift, ask who's coming, then hand off to the engine.
  U.pick = function pick(o, companion) {
    const S = U.S;
    if (!o || o.locked) return false;
    const shifts = E.shiftsAt(S, S.day, E.SLOTS[S.slot]);
    if (shifts.length && o.kind !== 'shift' && o.kind !== 'oversleep' && !U.calledOutOk) {
      U.ask(`You have a shift at ${shifts[0].def.employer} right now. Doing this means calling out: that's a strike.`, 'CALL OUT', () => { U.calledOutOk = true; U.pick(o, companion); });
      return true;
    }
    if (companion === undefined && o.companions && o.companions.length) { U.companionFor = o; U.renderGame(); return true; }
    U.calledOutOk = false;
    U.doChoose(o, companion || undefined);
    return true;
  };

  U.doChoose = function doChoose(o, companion) {
    const S = U.S;
    U.setScreenKeys(null);
    U.companionFor = null;
    let res;
    try { res = E.choose(S, o.key, companion); }
    catch (err) { console.error(err); U.toast(err.message); return U.renderGame(); }
    U.save();
    const bg = o.loc || 'home';
    const tod = U.tod(E.SLOTS[res.dayEnd ? 3 : S.slot - 1] || 'late');
    const steps = [];
    if (res.scene && res.scene.type === 'moment') steps.push(next => U.playLines(res.scene.lines, { pid: res.scene.pid, bg, tod, banner: { k: 'ONE NIGHT ONLY', n: res.title, tt: res.place } }, next));
    if (S.pending) steps.push(next => U.playPending(next, { bg, tod }));
    const pid = (o.pid && (o.kind === 'hangout' || o.kind === 'invite')) ? o.pid : companion;
    const vnLines = !S.pending && pid && res.lines.some(l => l[0]) ? res.lines : null;
    if (vnLines) steps.push(next => U.playLines(vnLines, { pid, bg, tod, cast: [pid] }, next));
    steps.push(next => U.showResult(res, !!vnLines, next));
    steps.push(next => U.playQueue(next));
    const run = () => { const f = steps.shift(); if (f) f(run); else U.afterScenes(res); };
    run();
  };
  U.afterScenes = function afterScenes(res) {
    U.view.loc = null;
    if (!res || !res.dayEnd) return U.renderGame();
    U.showDayCard(res.dayEnd, () => {
      if (U.S.ended) return U.endGame();
      U.playQueue(() => U.renderGame());
    });
  };
  // Scenes the engine queued: jealousy, breakups.
  U.playQueue = function playQueue(done) {
    const sc = E.popScene(U.S);
    if (!sc) return done();
    U.save();
    U.playLines(sc.lines, { pid: sc.pid, banner: sc.banner, mood: sc.mood, bg: U.view.loc || 'home' }, () => playQueue(done));
  };

  // ── Result and day cards ───────────────────────────────
  const MOOD = {
    loves: n => `♥ ${n} loved that!`, likes: n => `♥ ${n} enjoyed that.`, neutral: n => `${n} had an okay time.`, hates: n => `${n} did not enjoy that…`,
    hangout: n => `♥ Time with ${n}`, group: n => `♥ ${n} was there`, coworker: n => `♥ Worked alongside ${n}`, moment: n => `♥♥ ${n} won't forget this.`, date: n => `♥♥ A date with ${n}`,
  };
  U.colorFor = (speaker, pid) => {
    const name = String(speaker || '').split(':')[0];
    if (pid && (E.PEOPLE[pid].short === name || E.PEOPLE[pid].name === name)) return E.PEOPLE[pid].color;
    const p = D.people.find(d => d.short === name || d.name === name);
    return p ? p.color : null;
  };
  U.showResult = function showResult(res, linesShown, next) {
    const S = U.S;
    const gains = res.gains.map(g => `<span class="gain">${esc(g.name.toUpperCase())} +${g.pts}</span>`).join('');
    const ups = res.gains.filter(g => g.rankUp).map(g => `<span class="gain up">${esc(g.name.toUpperCase())} RANK ${g.rankUp} · ${esc(g.title.toUpperCase())}</span>`).join('');
    const cash = res.money.map(m => `<span class="gain ${m.amount < 0 ? 'neg' : 'pos'}">${esc(m.label.toUpperCase())} ${m.amount < 0 ? '' : '+'}${U.money(m.amount)}</span>`).join('');
    const ppl = res.people.filter(p => p.mood !== 'date' && !(res.scene && res.scene.type === 'rank' && res.scene.pid === p.pid)).map(p => `<span class="gain love">${esc((MOOD[p.mood] || MOOD.hangout)(p.name))}</span>`).join('');
    const lines = linesShown ? '' : res.lines.map(([sp, t]) => `<p>${sp ? `<b style="color:${U.colorFor(sp) || 'var(--sun)'}">${esc(String(sp).split(':')[0] === 'You' ? S.name : String(sp).split(':')[0])}:</b> ` : ''}${U.nm(t)}</p>`).join('');
    const body = ups + gains + cash + ppl;
    if (!lines && !body && !res.notes.length) return next();
    const el = U.layer('overlay', `<div class="card"><h2><span>${esc(res.title.toUpperCase())}</span></h2><div class="place">${esc(res.place || '')}</div>
      ${lines}<div class="row">${body}</div>${res.notes.map(n => `<div class="note">${U.nm(n)}</div>`).join('')}
      <div class="actions"><button class="btn primary"><span>CONTINUE</span></button></div></div>`);
    const close = () => { off(); el.remove(); next(); };
    const off = U.pushKeys(e => { if (U.isGo(e) || e.key === 'Escape') { e.preventDefault(); close(); } });
    el.querySelector('button').onclick = close;
  };

  U.showDayCard = function showDayCard(de, next) {
    const S = U.S;
    const day = E.DAYS[S.day];
    const newTexts = S.texts.filter(t => !t.read && t.day === S.day).length;
    const body = S.ended
      ? `<div class="big"><div class="num">${S.ended === 'evicted' ? 'OUT' : '365'}</div><div class="wd">${S.ended === 'evicted' ? 'EVICTED' : 'THE YEAR IS OVER'}</div></div>`
      : `<div class="big"><div class="num">${String(day.dom).padStart(2, '0')}</div><div><div class="wd">${day.weekday.toUpperCase()}</div><div class="place" style="margin:4px 0 0">${day.monthName} · DAY ${day.num} · ${U.WX[day.weather]}</div></div></div>
         <div class="chips">${day.rent ? '<span class="chip rent">RENT DUE TONIGHT</span>' : ''}${day.events.map(e => `<span class="chip hol">${esc(e.name)}</span>`).join('')}${E.bonusRulesFor(day).map(b => `<span class="chip bonus">${esc(b.label)}</span>`).join('')}</div>`;
    const notes = de.notes.concat(de.morning);
    const pl = S.romance.planned;
    const dateToday = !S.ended && pl && pl.day === S.day ? `<div class="note">♥ Date with ${esc(E.PEOPLE[pl.pid].short)} today · ${E.SLOT_NAME[pl.slot]} · ${esc(E.DATES[pl.spot].name)}</div>` : '';
    const el = U.layer('overlay', `<div class="card daycard"><div class="place">LIGHTS OUT · YOU SLEEP</div>${body}
      ${notes.length ? `<ul>${notes.map(n => `<li>${esc(n)}</li>`).join('')}</ul>` : ''}${dateToday}
      ${newTexts ? `<div class="note">📱 ${newTexts} new text${newTexts > 1 ? 's' : ''}</div>` : ''}
      ${S.overslept && !S.ended ? '<div class="note">😴 You\'re going to sleep through this morning.</div>' : ''}
      <div class="actions"><button class="btn primary"><span>${S.ended ? 'LOOK BACK' : 'WAKE UP'}</span></button></div></div>`);
    const close = () => { off(); el.remove(); next(); };
    const off = U.pushKeys(e => { if (U.isGo(e)) { e.preventDefault(); close(); } });
    el.querySelector('button').onclick = close;
  };
})();
