// Screens and input. Reads and changes state only through LS.engine.
(function () {
  const LS = window.LS, E = LS.engine, D = LS.data;
  const SAVE_KEY = 'lifesim.save.v1';
  const app = document.getElementById('app');

  let S = null;            // game state
  let sel = 0;             // selected menu row
  let companionFor = null; // option waiting for "who's coming?"
  let phone = { tab: 'texts', thread: null, month: null, pick: null, msg: '' };

  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const nm = t => esc(E.fill(t, { name: S ? S.name : '' }));
  const $ = (sel, root) => (root || document).querySelector(sel);
  const money = E.money;
  const WX = { clear: '☀ CLEAR', rain: '☂ RAIN', snow: '❄ SNOW', hot: '🔥 HEAT WAVE' };

  // ── Save ───────────────────────────────────────────────
  function save() { try { localStorage.setItem(SAVE_KEY, JSON.stringify(S)); } catch (e) { /* storage full or blocked */ } }
  function loadSave() { try { const t = localStorage.getItem(SAVE_KEY); return t ? JSON.parse(t) : null; } catch (e) { return null; } }

  // ── Keyboard: the topmost handler gets the key ─────────
  const keys = [];
  document.addEventListener('keydown', e => { const h = keys[keys.length - 1]; if (h) h(e); });
  const pushKeys = h => { keys.push(h); return () => { const i = keys.lastIndexOf(h); if (i >= 0) keys.splice(i, 1); }; };
  const isGo = e => e.key === 'Enter' || e.key === ' ';

  function layer(cls, html) {
    const el = document.createElement('div');
    el.className = cls;
    el.innerHTML = html;
    document.body.appendChild(el);
    return el;
  }
  function toast(msg) {
    const el = layer('overlay', `<div class="card"><p>${esc(msg)}</p><div class="actions"><button class="btn small"><span>OK</span></button></div></div>`);
    const off = pushKeys(e => { if (isGo(e) || e.key === 'Escape') { e.preventDefault(); close(); } });
    function close() { off(); el.remove(); }
    el.querySelector('button').onclick = close;
  }

  // In-game yes/no dialog (browser confirm() is blocked inside some hosts' frames).
  function ask(msg, yes, onYes, onNo) {
    const el = layer('overlay', `<div class="card"><p>${esc(msg)}</p><div class="actions"><button class="btn small" data-v="0"><span>CANCEL</span></button><button class="btn small primary" data-v="1"><span>${esc(yes)}</span></button></div></div>`);
    const off = pushKeys(e => { if (e.key === 'Escape') { e.preventDefault(); done(false); } if (e.key === 'Enter') { e.preventDefault(); done(true); } });
    function done(v) { off(); el.remove(); if (v) onYes(); else if (onNo) onNo(); }
    el.querySelectorAll('button').forEach(b => b.onclick = () => done(b.dataset.v === '1'));
  }

  // ── Title ──────────────────────────────────────────────
  function titleScreen() {
    document.body.className = '';
    const sv = loadSave();
    const items = [];
    if (sv && !sv.ended) items.push(['cont', `CONTINUE · DAY ${sv.day + 1} · ${esc(sv.name)}`, 'primary']);
    if (sv && sv.ended) items.push(['review', `${esc(sv.name)}'S YEAR IN REVIEW`, 'primary']);
    items.push(['new', 'NEW GAME', '']);
    items.push(['how', 'HOW TO PLAY', '']);
    app.innerHTML = `<div class="title-screen">
      <div class="title-logo">${esc(D.config.title)}<small>ONE YEAR · FOUR SLOTS A DAY</small></div>
      <div class="title-menu">${items.map(([a, t, c], i) => `<button class="btn ${c} ${i === 0 ? 'sel' : ''}" data-a="${a}"><span>${t}</span></button>`).join('')}</div>
      <div class="title-note">Saves automatically in this browser. Keyboard: ↑ ↓ Enter, P for phone, Esc to close.</div></div>`;
    let i = 0;
    const btns = [...app.querySelectorAll('.title-menu .btn')];
    const act = a => {
      off();
      if (a === 'cont') { S = sv; startPlaying(); }
      else if (a === 'review') { S = sv; reviewScreen(); }
      else if (a === 'new') {
        if (sv && !sv.ended) return ask('Start over? Your current year will be erased.', 'START OVER', () => nameScreen(), () => titleScreen());
        nameScreen();
      } else if (a === 'how') { howToPlay(() => titleScreen()); }
    };
    btns.forEach(b => { b.onclick = () => act(b.dataset.a); b.onmouseenter = () => { i = btns.indexOf(b); hl(); }; });
    const hl = () => btns.forEach((b, j) => b.classList.toggle('sel', j === i));
    const off = pushKeys(e => {
      if (e.key === 'ArrowDown') { i = (i + 1) % btns.length; hl(); e.preventDefault(); }
      if (e.key === 'ArrowUp') { i = (i - 1 + btns.length) % btns.length; hl(); e.preventDefault(); }
      if (isGo(e)) { e.preventDefault(); act(btns[i].dataset.a); }
    });
  }

  function howToPlay(done) {
    const el = layer('overlay', `<div class="card"><h2><span>HOW TO PLAY</span></h2><div class="place">One year in a new city</div>
      <p>Every day has four slots: <b>Morning, Afternoon, Evening and Late Night</b>. Pick one thing to do in each. You can't do everything, and the year you end up with reflects what you chose.</p>
      <p><b>Money:</b> rent is due on the 1st, bills on the 15th, groceries every Monday. Get a job from the phone's JOBS tab. Shifts are fixed: skip one and you get a strike. Three strikes and you're fired.</p>
      <p><b>Stats:</b> six social stats with five ranks each. They unlock better jobs, new activities and people's later stories. Watch for bonus days, like rain doubling Knowledge.</p>
      <p><b>People:</b> spend time with someone to raise a hidden affection meter. When it's full, they'll text you, and your next hangout plays their next story scene. What you say in those scenes matters most. Everyone wants something different.</p>
      <p><b>The phone</b> (press P) has your texts, bank, jobs, calendar, a weekly planner, stats and people. It's also how scrolling eats your time: at low Discipline, studying can turn into scrolling.</p>
      <p><b>Late nights</b> like night shifts and all-nighters cost you the next morning.</p>
      <div class="actions"><button class="btn primary"><span>GOT IT</span></button></div></div>`);
    const off = pushKeys(e => { if (isGo(e) || e.key === 'Escape') { e.preventDefault(); close(); } });
    function close() { off(); el.remove(); done && done(); }
    el.querySelector('button').onclick = close;
  }

  function nameScreen() {
    app.innerHTML = `<div class="title-screen"><div class="name-box">
      <label><span>WHAT'S YOUR NAME?</span></label>
      <input id="nm" maxlength="16" placeholder="Your name" autocomplete="off">
      <button class="btn primary" id="go"><span>START THE YEAR</span></button>
      <button class="btn small" id="back"><span>BACK</span></button></div></div>`;
    const input = $('#nm');
    input.focus();
    const go = () => {
      const name = input.value.trim().replace(/[{}<>]/g, '') || 'Sam';
      off();
      S = E.newGame(name);
      save();
      playLines(D.story.opening, { banner: { k: 'DAY 1', n: 'A NEW CITY', tt: 'April' } }, () => howToPlay(() => startPlaying()));
    };
    const off = pushKeys(e => { if (e.key === 'Enter') { e.preventDefault(); go(); } if (e.key === 'Escape') { off(); titleScreen(); } });
    $('#go').onclick = go;
    $('#back').onclick = () => { off(); titleScreen(); };
  }

  function startPlaying() {
    if (S.ended) return endGame();
    if (S.pending) { renderGame(); playRankScene(() => renderGame()); }
    else renderGame();
  }

  // ── Main game screen ───────────────────────────────────
  let gameKeysOff = null;
  function currentRows() {
    if (companionFor) {
      const o = companionFor;
      const actId = o.key.split(':')[1];
      const rows = [{ key: '__alone', label: 'Go alone', desc: 'Just you.', fx: [] }];
      o.companions.forEach(pid => {
        const def = E.PEOPLE[pid], p = S.people[pid];
        const known = p.rank >= 3 && def.loves.includes(actId);
        rows.push({ key: pid, label: `Invite ${def.short}`, desc: `${def.title} · Rank ${p.rank}`, fx: [{ t: known ? `${def.short.toUpperCase()} ♥ LOVES THIS` : `${def.short.toUpperCase()} ♥`, c: 'love' }], color: def.color });
      });
      rows.push({ key: '__back', label: '← Back', desc: '', fx: [] });
      return rows;
    }
    return E.options(S);
  }

  function renderGame() {
    if (gameKeysOff) { gameKeysOff(); gameKeysOff = null; }
    if (S.ended) return endGame();
    const day = E.DAYS[S.day], slot = E.SLOTS[S.slot];
    document.body.className = 'season-' + day.season;
    const rows = currentRows();
    if (sel >= rows.length) sel = 0;
    const bills = E.upcomingBills(S).filter(b => b.label !== 'Groceries');
    const next = bills[0];
    const inDays = next ? next.day - S.day : 0;
    const unread = S.texts.filter(t => !t.read).length;
    const bonuses = E.bonusRulesFor(day);
    const chips = [];
    if (day.rent) chips.push(['rent', 'RENT DUE']);
    day.events.forEach(e => chips.push(['hol', e.name]));
    if (day.weekend) chips.push(['', 'WEEKEND']);
    chips.push(['wx', WX[day.weather] || day.weather]);
    chips.push(['wx', day.season.toUpperCase()]);
    bonuses.forEach(b => chips.push(['bonus', b.label]));

    app.innerHTML = `<div class="stage">
      <div class="left">
        <div class="datebox">
          <div class="date"><div class="mon">${day.monthName.toUpperCase()}</div><div class="num">${String(day.dom).padStart(2, '0')}</div></div>
          <div class="when"><div class="wd">${day.weekday.toUpperCase().slice(0, 3)}</div><div class="sl">${E.SLOT_NAME[slot].toUpperCase()}</div><div class="dc">DAY ${String(day.num).padStart(3, '0')} / 365</div></div>
        </div>
        <div class="chips">${chips.map(([c, t]) => `<span class="chip ${c}">${esc(t)}</span>`).join('')}</div>
        <div class="slots">${E.SLOTS.map((sl, i) => `<div class="slot ${i === S.slot ? 'now' : i < S.slot ? 'done' : ''}">${E.SLOT_NAME[sl]}<small>${i < S.slot && S.today[sl] ? esc(S.today[sl].label) : i === S.slot ? 'NOW' : '&nbsp;'}</small></div>`).join('')}</div>
        <div class="menuhead"><span>${companionFor ? "WHO'S COMING?" : "WHAT'S THE MOVE?"}</span>${companionFor ? '<button class="back" id="back">ESC · BACK</button>' : ''}</div>
        <div class="menu" id="menu">${rows.map((o, i) => `<button class="opt kind-${o.kind || 'comp'} ${i === sel ? 'sel' : ''} ${o.locked ? 'locked' : ''}" data-i="${i}">
            <span class="t">${o.kind === 'event' || o.kind === 'moment' || o.kind === 'invite' ? '<em>★</em>' : o.kind === 'shift' ? '<em>$</em>' : ''}${esc(o.label)}</span>
            <span class="fx">${(o.fx || []).map(f => `<b class="${f.c}">${esc(f.t)}</b>`).join('')}</span></button>`).join('')}</div>
        <div class="flavor" id="flavor"></div>
      </div>
      <div class="right">
        <div class="money"><div class="lbl">CASH</div><div class="amt ${S.cash < 0 ? 'neg' : ''}">${money(S.cash)}</div>
          <div class="due">${next ? `${next.label.toUpperCase()} −${money(next.amount)} ${inDays === 0 ? 'TONIGHT' : inDays === 1 ? 'TOMORROW' : `IN ${inDays} DAYS`}` : ''}</div></div>
        <div class="miniphone" id="mini">
          <div class="bar"><span>${E.dayLabel(S.day)}</span><span>${S.inventory.gifts ? `🎁 ${S.inventory.gifts} · ` : ''}●●● ${S.jobs.length ? S.jobs.map(j => E.JOBS[j.id].icon).join('') : 'NO JOB'}</span></div>
          <div class="tabs"><span class="on">TEXTS${unread ? `<i>${unread}</i>` : ''}</span><span>BANK</span><span>JOBS</span><span>CAL</span><span>PEOPLE</span></div>
          ${S.texts.slice(-3).reverse().map(t => `<div class="bubble ${t.read ? '' : 'unread'}"><b>${esc(E.contactName(t.from))}</b>${nm(t.body)}</div>`).join('') || '<div class="empty">No messages yet.</div>'}
          <div class="hint">CLICK OR PRESS P TO OPEN YOUR PHONE</div>
        </div>
        <div class="statsbox"><h3>SOCIAL STATS</h3>${E.STAT_IDS.map(id => {
          const st = E.statInfo(S, id);
          return `<div class="st"><span>${st.name.toUpperCase()}</span><span class="pips">${[1, 2, 3, 4, 5].map(r => `<i class="${r <= st.rank ? 'on' : r === st.rank + 1 ? 'part' : ''}" style="--p:${Math.round(st.progress * 100)}%"></i>`).join('')}</span><span class="r">${st.title}</span></div>`;
        }).join('')}</div>
        <div class="sysrow"><button class="btn small" id="toTitle"><span>SAVE &amp; QUIT</span></button></div>
      </div></div>`;

    const menu = $('#menu');
    const showFlavor = () => {
      const o = rows[sel];
      const f = $('#flavor');
      if (!o) { f.innerHTML = ''; return; }
      let h = '';
      if (o.place) h += `<b>${esc(o.place)}</b>`;
      if (o.desc) h += `${h ? ' · ' : ''}${nm(o.desc)}`;
      if (o.locked) h += `<div class="lock">🔒 ${esc(o.reason)}</div>`;
      if (o.kind === 'shift' || !companionFor) {
        const shifts = E.shiftsAt(S, S.day, slot);
        if (shifts.length && o.kind !== 'shift') h += `<div class="lock">Choosing this means calling out of your shift: a strike.</div>`;
      }
      f.innerHTML = h || '&nbsp;';
    };
    const highlight = (scroll) => {
      menu.querySelectorAll('.opt').forEach((b, i) => b.classList.toggle('sel', i === sel));
      if (scroll) { const b = menu.querySelector('.opt.sel'); if (b) b.scrollIntoView({ block: 'nearest' }); }
      showFlavor();
    };
    menu.querySelectorAll('.opt').forEach(b => {
      b.onmousemove = () => { if (sel !== +b.dataset.i) { sel = +b.dataset.i; highlight(false); } };
      b.onclick = () => { sel = +b.dataset.i; pickRow(rows[sel]); };
    });
    highlight(true);
    $('#mini').onclick = () => openPhone();
    $('#toTitle').onclick = () => { save(); if (gameKeysOff) gameKeysOff(); gameKeysOff = null; titleScreen(); };
    if ($('#back')) $('#back').onclick = () => { companionFor = null; sel = 0; renderGame(); };
    gameKeysOff = pushKeys(e => {
      if (e.key === 'ArrowDown') { sel = (sel + 1) % rows.length; highlight(true); e.preventDefault(); }
      else if (e.key === 'ArrowUp') { sel = (sel - 1 + rows.length) % rows.length; highlight(true); e.preventDefault(); }
      else if (isGo(e)) { e.preventDefault(); pickRow(rows[sel]); }
      else if (e.key === 'Escape' && companionFor) { companionFor = null; sel = 0; renderGame(); }
      else if (e.key === 'p' || e.key === 'P') { openPhone(); }
    });
  }

  function pickRow(o) {
    if (!o) return;
    if (companionFor) {
      if (o.key === '__back') { companionFor = null; sel = 0; return renderGame(); }
      const key = companionFor.key;
      companionFor = null;
      return doChoose(key, o.key === '__alone' ? undefined : o.key);
    }
    if (o.locked) { const b = $('#menu .opt.sel'); if (b) { b.animate([{ transform: 'skewX(-10deg) translateX(0)' }, { transform: 'skewX(-10deg) translateX(8px)' }, { transform: 'skewX(-10deg) translateX(0)' }], 160); } return; }
    if (o.companions && o.companions.length) { companionFor = o; sel = 0; return renderGame(); }
    doChoose(o.key);
  }

  function doChoose(key, companion) {
    if (gameKeysOff) { gameKeysOff(); gameKeysOff = null; }
    let res;
    try { res = E.choose(S, key, companion); }
    catch (err) { console.error(err); toast(err.message); return renderGame(); }
    sel = 0;
    save();
    const afterScene = () => showResult(res, () => afterResult(res));
    if (res.scene && res.scene.type === 'moment') {
      playLines(res.scene.lines, { pid: res.scene.pid, banner: { k: 'ONE NIGHT ONLY', n: res.title, tt: res.place } }, afterScene);
    } else if (S.pending) playRankScene(afterScene);
    else afterScene();
  }

  // ── Scenes ─────────────────────────────────────────────
  function colorFor(speaker, pid) {
    if (pid && (E.PEOPLE[pid].short === speaker || E.PEOPLE[pid].name === speaker)) return E.PEOPLE[pid].color;
    const p = D.people.find(d => d.short === speaker || d.name === speaker);
    return p ? p.color : null;
  }
  function playLines(lines, opts, done) {
    opts = opts || {};
    const pc = opts.pid ? E.PEOPLE[opts.pid].color : null;
    const el = layer('scene', `${opts.banner ? `<div class="banner" style="${pc ? `--pc:${pc}` : ''}"><span class="k">${esc(opts.banner.k)}</span><div class="n">${esc(opts.banner.n)}</div><div class="tt">${esc(opts.banner.tt || '')}</div></div>` : ''}
      <div class="choices hidden"></div><div class="dlg"><div class="who hidden"></div><div class="txt"></div><div class="more">▼</div></div>`);
    let i = -1;
    let choosing = false;
    const dlg = el.querySelector('.dlg'), who = el.querySelector('.who'), txt = el.querySelector('.txt'), ch = el.querySelector('.choices');
    const show = () => {
      const [sp, t] = lines[i];
      const c = colorFor(sp, opts.pid);
      dlg.style.setProperty('--pc', c || pc || 'var(--hot)');
      who.classList.toggle('hidden', !sp);
      who.classList.toggle('you', sp === 'You');
      who.textContent = sp === 'You' ? S.name : sp;
      txt.className = 'txt' + (sp ? '' : ' narr');
      txt.innerHTML = nm(t);
    };
    const nextLine = () => {
      if (choosing) return;
      i++;
      if (i < lines.length) return show();
      if (opts.choice) return showChoice();
      finish();
    };
    const showChoice = () => {
      choosing = true;
      el.querySelector('.more').classList.add('hidden');
      ch.classList.remove('hidden');
      ch.innerHTML = (opts.choice.prompt ? `<div class="note">${nm(opts.choice.prompt)}</div>` : '') + opts.choice.options.map((o, j) => `<button class="btn ${j === 0 ? 'sel' : ''}" data-j="${j}"><span>${nm(o.text)}</span></button>`).join('');
      const bs = [...ch.querySelectorAll('.btn')];
      let k = 0;
      const hl = () => bs.forEach((b, j) => b.classList.toggle('sel', j === k));
      bs.forEach((b, j) => { b.onmouseenter = () => { k = j; hl(); }; b.onclick = ev => { ev.stopPropagation(); finish(j); }; });
      el._keys = e => {
        if (e.key === 'ArrowDown') { k = (k + 1) % bs.length; hl(); e.preventDefault(); }
        if (e.key === 'ArrowUp') { k = (k - 1 + bs.length) % bs.length; hl(); e.preventDefault(); }
        if (['1', '2', '3', '4'].includes(e.key) && bs[+e.key - 1]) finish(+e.key - 1);
        if (isGo(e)) { e.preventDefault(); finish(k); }
      };
    };
    const finish = (j) => { off(); el.remove(); done && done(j); };
    dlg.onclick = nextLine;
    const off = pushKeys(e => { if (choosing) return el._keys(e); if (isGo(e)) { e.preventDefault(); nextLine(); } });
    if (!lines.length && opts.choice) { i = 0; showChoice(); } else nextLine();
  }

  function playRankScene(done) {
    const pend = S.pending;
    const def = E.PEOPLE[pend.pid];
    const sc = E.sceneFor(pend.pid, pend.rank);
    const banner = pend.rank === 1 ? { k: 'NEW FACE', n: def.name, tt: def.title } : { k: `${def.short.toUpperCase()} · RANK ${pend.rank}`, n: sc.title, tt: def.title };
    playLines(sc.lines, { pid: pend.pid, banner, choice: sc.choice }, j => {
      const r = E.resolveScene(S, j);
      save();
      playLines(r.reply || [], { pid: pend.pid }, () => rankBanner(def, r.rank, done));
    });
  }

  function rankBanner(def, rank, done) {
    const el = layer('rankup', `<div class="inner" style="--pc:${def.color}"><div class="a">${rank === 1 ? 'NEW CONNECTION' : '♥ BOND DEEPENED'}</div><div class="b">${esc(def.short.toUpperCase())}</div><div class="c">${rank >= 10 ? 'RANK 10 · MAX' : `RANK ${rank}`} · ${esc(def.title.toUpperCase())}</div></div>`);
    el.style.setProperty('--pc', def.color);
    const close = () => { off(); el.remove(); done && done(); };
    const off = pushKeys(e => { if (isGo(e) || e.key === 'Escape') { e.preventDefault(); close(); } });
    el.onclick = close;
  }

  // ── Results and day transitions ────────────────────────
  const MOOD = {
    loves: n => `♥ ${n} loved that!`, likes: n => `♥ ${n} enjoyed that.`, neutral: n => `${n} had an okay time.`, hates: n => `${n} did not enjoy that…`,
    hangout: n => `♥ Time with ${n}`, group: n => `♥ ${n} was there`, coworker: n => `♥ Worked alongside ${n}`, moment: n => `♥♥ ${n} won't forget this.`,
  };
  function showResult(res, next) {
    const gains = res.gains.map(g => `<span class="gain">${esc(g.name.toUpperCase())} +${g.pts}</span>`).join('');
    const ups = res.gains.filter(g => g.rankUp).map(g => `<span class="gain up">${esc(g.name.toUpperCase())} RANK ${g.rankUp} · ${esc(g.title.toUpperCase())}</span>`).join('');
    const cash = res.money.map(m => `<span class="gain ${m.amount < 0 ? 'neg' : 'pos'}">${esc(m.label.toUpperCase())} ${m.amount < 0 ? '' : '+'}${money(m.amount)}</span>`).join('');
    const ppl = res.people.filter(p => !(S.pending && S.pending.pid === p.pid)).map(p => `<span class="gain love">${esc((MOOD[p.mood] || MOOD.hangout)(p.name))}</span>`).join('');
    const lines = res.lines.map(([sp, t]) => `<p>${sp ? `<b style="color:${colorFor(sp) || 'var(--sun)'}">${esc(sp)}:</b> ` : ''}${nm(t)}</p>`).join('');
    const el = layer('overlay', `<div class="card"><h2><span>${esc(res.title.toUpperCase())}</span></h2><div class="place">${esc(res.place || '')}</div>
      ${lines}<div class="row">${ups}${gains}${cash}${ppl}</div>${res.notes.map(n => `<div class="note">${nm(n)}</div>`).join('')}
      <div class="actions"><button class="btn primary"><span>CONTINUE</span></button></div></div>`);
    const close = () => { off(); el.remove(); next(); };
    const off = pushKeys(e => { if (isGo(e) || e.key === 'Escape') { e.preventDefault(); close(); } });
    el.querySelector('button').onclick = close;
  }

  function afterResult(res) {
    if (!res.dayEnd) return renderGame();
    showDayCard(res.dayEnd, () => { if (S.ended) endGame(); else renderGame(); });
  }

  function showDayCard(de, next) {
    const day = E.DAYS[S.day];
    const newTexts = S.texts.filter(t => !t.read && t.day === S.day).length;
    const body = S.ended
      ? `<div class="big"><div class="num">${S.ended === 'evicted' ? 'OUT' : '365'}</div><div class="wd">${S.ended === 'evicted' ? 'EVICTED' : 'THE YEAR IS OVER'}</div></div>`
      : `<div class="big"><div class="num">${String(day.dom).padStart(2, '0')}</div><div><div class="wd">${day.weekday.toUpperCase()}</div><div class="place" style="margin:4px 0 0">${day.monthName} · DAY ${day.num} · ${WX[day.weather]}</div></div></div>
         <div class="chips">${day.rent ? '<span class="chip rent">RENT DUE TONIGHT</span>' : ''}${day.events.map(e => `<span class="chip hol">${esc(e.name)}</span>`).join('')}${E.bonusRulesFor(day).map(b => `<span class="chip bonus">${esc(b.label)}</span>`).join('')}</div>`;
    const notes = de.notes.concat(de.morning);
    const el = layer('overlay', `<div class="card daycard"><div class="place">LIGHTS OUT · YOU SLEEP</div>${body}
      ${notes.length ? `<ul>${notes.map(n => `<li>${esc(n)}</li>`).join('')}</ul>` : ''}
      ${newTexts ? `<div class="note">📱 ${newTexts} new text${newTexts > 1 ? 's' : ''}</div>` : ''}
      ${S.overslept && !S.ended ? '<div class="note">😴 You\'re going to sleep through this morning.</div>' : ''}
      <div class="actions"><button class="btn primary"><span>${S.ended ? 'LOOK BACK' : 'WAKE UP'}</span></button></div></div>`);
    const close = () => { off(); el.remove(); next(); };
    const off = pushKeys(e => { if (isGo(e)) { e.preventDefault(); close(); } });
    el.querySelector('button').onclick = close;
  }

  // ── Phone ──────────────────────────────────────────────
  const TABS = [['texts', 'TEXTS'], ['bank', 'BANK'], ['jobs', 'JOBS'], ['cal', 'CAL'], ['plan', 'PLANNER'], ['stats', 'STATS'], ['people', 'PEOPLE']];
  let phoneEl = null, phoneOff = null;
  function openPhone(tab) {
    if (phoneEl) return;
    if (tab) phone.tab = tab;
    phone.msg = '';
    phoneEl = layer('overlay', '<div class="phone"></div>');
    phoneEl.onclick = e => { if (e.target === phoneEl) closePhone(); };
    phoneOff = pushKeys(e => {
      if (e.key === 'Escape' || e.key === 'p' || e.key === 'P') { closePhone(); }
      const i = TABS.findIndex(t => t[0] === phone.tab);
      if (e.key === 'ArrowRight') { phone.tab = TABS[(i + 1) % TABS.length][0]; phone.thread = null; drawPhone(); }
      if (e.key === 'ArrowLeft') { phone.tab = TABS[(i - 1 + TABS.length) % TABS.length][0]; phone.thread = null; drawPhone(); }
    });
    drawPhone();
  }
  function closePhone() {
    if (!phoneEl) return;
    phoneOff(); phoneEl.remove(); phoneEl = null; phone.thread = null;
    save();
    renderGame();
  }
  function drawPhone() {
    const unread = S.texts.filter(t => !t.read).length;
    const ph = phoneEl.querySelector('.phone');
    ph.innerHTML = `<div class="top"><span>${E.dayLabel(S.day)} · ${E.SLOT_NAME[E.SLOTS[S.slot]]}</span><span>${money(S.cash)}</span><button id="pclose">CLOSE ✕</button></div>
      <div class="tabs">${TABS.map(([id, t]) => `<button class="${phone.tab === id ? 'on' : ''}" data-t="${id}">${t}${id === 'texts' && unread ? `<i>${unread}</i>` : ''}</button>`).join('')}</div>
      <div class="body" id="pbody"></div>`;
    ph.querySelectorAll('.tabs button').forEach(b => b.onclick = () => { phone.tab = b.dataset.t; phone.thread = null; phone.msg = ''; drawPhone(); });
    $('#pclose').onclick = closePhone;
    const body = $('#pbody');
    ({ texts: tabTexts, bank: tabBank, jobs: tabJobs, cal: tabCal, plan: tabPlan, stats: tabStats, people: tabPeople })[phone.tab](body);
  }

  function tabTexts(body) {
    if (phone.thread) {
      const list = S.texts.filter(t => t.from === phone.thread);
      list.forEach(t => { t.read = true; });
      body.innerHTML = `<div class="thread-item" id="tback"><span class="nm">← ${esc(E.contactName(phone.thread))}</span></div>` +
        list.map(t => `<div class="bubble">${nm(t.body)}${t.action && t.action.type === 'offer' ? `<div class="acts">${t.action.done ? `<span class="done">${t.action.done.toUpperCase()}</span>` : S.offers.some(o => o.id === t.action.offer) ? `<button data-ok="${t.action.offer}">ACCEPT</button><button data-no="${t.action.offer}">DECLINE</button>` : '<span class="done">EXPIRED</span>'}</div>` : ''}</div><div class="stamp">${E.dayLabel(t.day)} · ${E.SLOT_NAME[E.SLOTS[t.slot]] || ''}</div>`).join('');
      $('#tback').onclick = () => { phone.thread = null; drawPhone(); };
      body.querySelectorAll('[data-ok],[data-no]').forEach(b => b.onclick = () => {
        const id = +(b.dataset.ok || b.dataset.no);
        const err = E.answerOffer(S, id, !!b.dataset.ok);
        if (err) toast(err);
        save(); drawPhone();
      });
      body.scrollTop = body.scrollHeight;
      return;
    }
    const threads = {};
    S.texts.forEach(t => { threads[t.from] = t; });
    const order = Object.values(threads).sort((a, b) => b.id - a.id);
    body.innerHTML = order.length ? order.map(t => {
      const n = S.texts.filter(x => x.from === t.from && !x.read).length;
      return `<div class="thread-item" data-f="${esc(t.from)}"><div><div class="nm">${esc(E.contactName(t.from))}</div><div class="pv">${nm(t.body)}</div></div>${n ? `<i>${n}</i>` : ''}</div>`;
    }).join('') : '<p>No messages.</p>';
    body.querySelectorAll('.thread-item').forEach(el => el.onclick = () => { phone.thread = el.dataset.f; drawPhone(); });
  }

  function tabBank(body) {
    const up = E.upcomingBills(S);
    const sb = S.log.spentBy;
    body.innerHTML = `<h4>BALANCE</h4><div class="bignum" style="color:${S.cash < 0 ? 'var(--hot)' : 'var(--sun)'}">${money(S.cash)}</div>
      ${S.missedRents ? `<p class="bad" style="color:var(--hot);font-weight:800">Rent missed ${S.missedRents}× in a row. ${D.config.evictAfterMissedRents} means eviction.</p>` : ''}
      <h4>COMING UP (31 DAYS)</h4><table class="tbl">${up.map(b => `<tr><td>${E.dayLabel(b.day)}</td><td>${esc(b.label)}</td><td class="n neg">−${money(b.amount)}</td></tr>`).join('')}</table>
      <h4>THIS YEAR</h4><table class="tbl"><tr><td>Earned</td><td class="n pos">${money(S.log.earned)}</td></tr>
        ${Object.entries(sb).map(([k, v]) => `<tr><td>Spent on ${esc(k)}</td><td class="n neg">−${money(v)}</td></tr>`).join('')}</table>
      <h4>RECENT</h4><table class="tbl">${S.ledger.slice(0, 40).map(l => `<tr><td>${E.dayLabel(l.day)}</td><td>${esc(l.label)}</td><td class="n ${l.amount < 0 ? 'neg' : 'pos'}">${l.amount < 0 ? '' : '+'}${money(l.amount)}</td></tr>`).join('') || '<tr><td>Nothing yet.</td></tr>'}</table>`;
  }

  function tabJobs(body) {
    const list = E.jobListings(S);
    const held = list.filter(j => j.held), open = list.filter(j => !j.held);
    const payText = d => `${money(d.pay)}/shift${d.tips ? ` + tips (better with ${D.stats.find(s => s.id === d.tips.stat).name})` : ''}${d.holidays === 'paid' ? ' · paid holidays' : d.holidays === 'closed' ? ' · closed holidays' : ''}`;
    const dayOffChoices = j => {
      const out = [];
      for (let d = S.day + D.config.daysOffNotice; d < Math.min(E.DAYS.length, S.day + 28); d++) {
        if (E.SLOTS.some(sl => E.shiftsAt(S, d, sl).some(x => x.job.id === j.def.id)) && !j.held.daysOff.includes(d)) out.push(d);
      }
      return out;
    };
    body.innerHTML = (phone.msg ? `<div class="jcard"><span class="msg">${esc(phone.msg)}</span></div>` : '') +
      `<h4>YOUR JOBS (${held.length}/${D.config.maxJobs})</h4>` +
      (held.length ? held.map(j => {
        const h = j.held, d = j.def, offs = dayOffChoices(j);
        return `<div class="jcard"><div class="hd"><div><div class="nm">${d.icon} ${esc(h.title)}</div><div class="sub">${esc(d.employer)} · ${esc(d.boss)}</div></div><div class="sub">${h.shifts} shifts</div></div>
          <div class="ln"><b>Shifts:</b> ${esc(j.shiftText)}</div><div class="ln"><b>Pay:</b> ${payText(d)}${h.raise ? ` (+${money(h.raise)} raise)` : ''}</div>
          <div class="ln"><b>Strikes:</b> <span class="${h.strikes ? 'bad' : ''}">${h.strikes} / ${D.config.strikesToFire}</span>${h.daysOff.filter(x => x >= S.day).length ? ` · <b>Days off:</b> ${h.daysOff.filter(x => x >= S.day).map(E.dayLabel).join(', ')}` : ''}</div>
          <div class="acts">${offs.length ? `<select id="off-${d.id}">${offs.map(x => `<option value="${x}">${E.dayLabel(x)}</option>`).join('')}</select><button data-off="${d.id}">REQUEST DAY OFF</button>` : ''}<button data-quit="${d.id}">QUIT</button></div></div>`;
      }).join('') : '<p>No job yet. Rent is due on the 1st.</p>') +
      `<h4>LISTINGS</h4>` + open.map(j => {
        const d = j.def;
        return `<div class="jcard"><div class="hd"><div><div class="nm">${d.icon} ${esc(d.title)}</div><div class="sub">${esc(d.employer)}</div></div></div>
          <div class="ln">${esc(d.blurb)}</div><div class="ln"><b>Shifts:</b> ${esc(j.shiftText)}</div><div class="ln"><b>Pay:</b> ${payText(d)}</div>
          <div class="ln"><b>Needs:</b> <span class="${j.reqOk ? '' : 'bad'}">${esc(j.reqText)}</span>${d.interviewCourage ? ` · <b>Interview:</b> Courage ${d.interviewCourage}` : ''}</div>
          <div class="acts">${j.applied ? '<span class="msg">APPLIED: interview in a weekday Morning or Afternoon slot</span>' : `<button class="go" data-apply="${d.id}" ${j.reqOk ? '' : 'disabled'}>APPLY</button>`}</div></div>`;
      }).join('');
    body.querySelectorAll('[data-apply]').forEach(b => b.onclick = () => { phone.msg = E.applyJob(S, b.dataset.apply) || 'Applied! Pick "Job interview" on a weekday Morning or Afternoon.'; save(); drawPhone(); });
    body.querySelectorAll('[data-quit]').forEach(b => b.onclick = () => ask(`Quit ${E.JOBS[b.dataset.quit].employer}? You'll lose the shifts and any promotion.`, 'QUIT', () => { E.quitJob(S, b.dataset.quit); phone.msg = 'You quit.'; save(); drawPhone(); }));
    body.querySelectorAll('[data-off]').forEach(b => b.onclick = () => { const v = +$('#off-' + b.dataset.off).value; phone.msg = E.requestDayOff(S, b.dataset.off, v) || `Day off approved: ${E.dayLabel(v)}.`; save(); drawPhone(); });
  }

  function dayMarkers(d) {
    const day = E.DAYS[d];
    const m = [];
    if (day.rent) m.push(['rent', '$ RENT']);
    day.events.forEach(e => m.push(['event', e.name]));
    D.people.forEach(def => {
      if (S.people[def.id].met && def.birthday.slice(5) === day.iso.slice(5)) m.push(['bday', `🎂 ${def.short}`]);
    });
    E.SLOTS.forEach(sl => E.slotPlan(S, d, sl).forEach(it => { if (it.c === 'shift') m.push(['shift', `● ${it.t}`]); if (it.c === 'invite' || it.c === 'moment') m.push([it.c, `★ ${it.t}`]); }));
    return m;
  }
  function tabCal(body) {
    const months = [];
    E.DAYS.forEach(d => { if (!months.includes(d.month)) months.push(d.month); });
    if (phone.month === null) phone.month = months.indexOf(E.DAYS[S.day].month);
    const m = months[phone.month];
    const days = E.DAYS.filter(d => d.month === m);
    const lead = days[0].wd;
    let cells = '';
    for (let i = 0; i < lead; i++) cells += '<div class="d out"></div>';
    days.forEach(d => {
      const mk = dayMarkers(d.index);
      cells += `<div class="d ${d.index < S.day ? 'past' : ''} ${d.index === S.day ? 'today' : ''} ${phone.pick === d.index ? 'pick' : ''}" data-d="${d.index}"><div class="dn">${d.dom}</div>${mk.slice(0, 3).map(([c, t]) => `<span class="e c-${c}">${esc(t)}</span>`).join('')}</div>`;
    });
    let detail = '';
    if (phone.pick !== null && E.DAYS[phone.pick] && E.DAYS[phone.pick].month === m) {
      const d = phone.pick, day = E.DAYS[d];
      detail = `<div class="daydetail"><b>${day.weekday}, ${day.monthName} ${day.dom} · Day ${day.num} · ${day.season}</b>${dayMarkers(d).length ? '<br>' + dayMarkers(d).map(([c, t]) => `<span class="c-${c}">${esc(t)}</span>`).join(' · ') : ''}
        ${E.SLOTS.map(sl => { const it = E.slotPlan(S, d, sl).filter(x => x.c !== 'event'); return it.length ? `<br><b>${E.SLOT_NAME[sl]}:</b> ${it.map(x => `<span class="c-${x.c}">${esc(x.t)}</span>`).join(', ')}` : ''; }).join('')}</div>`;
    }
    body.innerHTML = `<div class="calnav"><button id="cprev" ${phone.month === 0 ? 'disabled' : ''}>◀</button><b>${E.MONTHS[m].toUpperCase()}</b><button id="cnext" ${phone.month === months.length - 1 ? 'disabled' : ''}>▶</button></div>
      <div class="cal">${['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT'].map(h => `<div class="h">${h}</div>`).join('')}${cells}</div>${detail}
      <div class="legend"><span class="c-rent">$ RENT</span><span class="c-event">HOLIDAY</span><span class="c-shift">● SHIFT</span><span class="c-invite">★ PLANS</span><span class="c-bday">🎂 BIRTHDAY</span></div>`;
    $('#cprev').onclick = () => { phone.month = Math.max(0, phone.month - 1); drawPhone(); };
    $('#cnext').onclick = () => { phone.month = Math.min(months.length - 1, phone.month + 1); drawPhone(); };
    body.querySelectorAll('.d[data-d]').forEach(el => el.onclick = () => { phone.pick = +el.dataset.d; drawPhone(); });
  }

  function tabPlan(body) {
    let grid = '<div class="h"></div>' + E.SLOTS.map(sl => `<div class="h">${E.SLOT_NAME[sl].toUpperCase()}</div>`).join('');
    for (let d = S.day; d < Math.min(E.DAYS.length, S.day + 7); d++) {
      grid += `<div class="dl ${d === S.day ? 'today' : ''}">${E.dayLabel(d)}${E.DAYS[d].events.length ? `<br><span class="c-event">★</span>` : ''}</div>`;
      E.SLOTS.forEach((sl, si) => {
        const done = d === S.day && si < S.slot;
        const items = done ? [{ t: '✓ ' + (S.today[sl] ? S.today[sl].label : ''), c: 'done' }] : E.slotPlan(S, d, sl).filter(x => x.c !== 'event');
        grid += `<div class="c">${items.map(x => `<span class="c-${x.c}">${esc(x.t)}</span>`).join('')}</div>`;
      });
    }
    body.innerHTML = `<h4>THE WEEK AHEAD</h4><div class="legend"><span class="c-shift">SHIFT</span><span class="c-invite">INVITE</span><span class="c-moment">ONE-TIME MOMENT</span><span class="c-person">WHERE PEOPLE ARE</span></div><div class="plan">${grid}</div>
      <p style="font-size:12px;color:var(--dim)">People only show up here once you've met them. They're at these places at these times. Invites need them to be free.</p>`;
  }

  function tabStats(body) {
    const raisers = id => D.activities.filter(a => a.gains && a.gains[id]).sort((a, b) => b.gains[id] - a.gains[id]).slice(0, 5).map(a => a.name);
    body.innerHTML = `<h4>SOCIAL STATS</h4>` + E.STAT_IDS.map(id => {
      const st = E.statInfo(S, id);
      return `<div class="statrow"><div class="hd">${st.name.toUpperCase()} <span>RANK ${st.rank} · ${st.title.toUpperCase()}</span></div><div class="bar"><i style="width:${Math.round(st.progress * 100)}%"></i></div>
        <div class="how">${st.next === null ? 'Maxed out.' : `${st.pts} / ${st.next} to ${D.stats.find(s => s.id === id).ranks[st.rank]}`} · Raised by: ${raisers(id).join(', ')}</div></div>`;
    }).join('') + `<h4>BONUS DAYS</h4>${D.config.bonusRules.map(r => `<div class="chip bonus" style="display:inline-block;margin:2px">${esc(r.label)}</div>`).join('')}`;
  }

  function tabPeople(body) {
    const where = def => def.spots.map(sp => `${sp.days.map(d => E.WEEKDAYS[d].slice(0, 3)).join('/')} ${sp.slots.map(s => E.SLOT_NAME[s]).join('/')} at ${sp.place}${sp.seasons ? ` (${sp.seasons.join('/')})` : ''}`).join('; ');
    body.innerHTML = `<h4>PEOPLE</h4>` + E.peopleSummary(S).map(p => {
      const def = E.PEOPLE[p.id];
      if (!p.met) return `<div class="pcard"><div class="hd"><span class="nm">???</span></div><div class="meta">${esc(def.meetTeaser)}</div><div class="meta"><b>Where:</b> ${esc(where(def))}</div></div>`;
      const status = p.rank >= 10 ? '<span class="status ready">MAX RANK</span>' : p.ready ? '<span class="status ready">READY · SPEND TIME TOGETHER TO RANK UP</span>' : p.gated ? `<span class="status gated">WAITING ON YOU · NEEDS ${esc(p.gated.toUpperCase())}</span>` : p.stalled ? '<span class="status gated">DRIFTING APART</span>' : '';
      const bd = def.birthday.split('-');
      return `<div class="pcard" style="--pc:${p.color}"><div class="hd"><span class="nm">${esc(p.name)}</span><span class="ti">${esc(p.title)}</span></div>
        <div class="rankpips">${[...Array(10)].map((_, i) => `<i class="${i < p.rank ? 'on' : ''}"></i>`).join('')}</div>${status}
        <div class="meta">${esc(p.bio)}</div>
        <div class="meta"><b>Where:</b> ${esc(where(def))}</div>
        <div class="meta"><b>Birthday:</b> ${E.MONTHS[+bd[1] - 1]} ${+bd[2]}</div>
        ${p.loves ? `<div class="meta"><b>Into:</b> ${esc(p.loves.join(', '))}</div>` : '<div class="meta"><b>Into:</b> get closer to find out (Rank 3)</div>'}
        ${p.hates ? `<div class="meta"><b>Not into:</b> ${esc(p.hates.join(', '))}</div>` : ''}</div>`;
    }).join('');
  }

  // ── The end ────────────────────────────────────────────
  function endGame() {
    if (gameKeysOff) { gameKeysOff(); gameKeysOff = null; }
    save();
    app.innerHTML = '';
    playLines(S.ended === 'evicted' ? D.story.evicted : D.story.finale, { banner: { k: S.ended === 'evicted' ? 'THE END' : 'DAY 365', n: S.ended === 'evicted' ? 'EVICTED' : 'MARCH 31', tt: '' } }, () => reviewScreen());
  }

  function reviewScreen() {
    document.body.className = '';
    const r = E.review(S);
    const k = r.kinds;
    const totalSlots = Object.values(k).reduce((a, b) => a + b, 0) || 1;
    const kindRows = [['Work', k.work], ['Stats', k.stat], ['People', k.social], ['Side money', k.money], ['Phone', k.scroll], ['Errands', k.other], ['Overslept', k.lost]];
    app.innerHTML = `<div class="review">
      <h1>${esc(r.name.toUpperCase())}'S YEAR</h1>
      <div class="verdict">${esc(r.verdict)}${r.endings.length ? '<br><br>' + r.endings.map(esc).join('<br>') : ''}</div>
      <div class="rgrid">
        <div class="rbox"><h3>MONEY</h3><div class="bignum">${money(r.cash)}</div><div style="color:var(--dim);font-weight:800;letter-spacing:2px;font-size:12px;margin-bottom:10px">IN THE BANK AT THE END</div>
          <div class="rline">Earned <b>${money(r.earned)}</b></div>${Object.entries(r.spentBy).map(([c, v]) => `<div class="rline">Spent on ${esc(c)} <b>${money(v)}</b></div>`).join('')}
          <div class="rline">Shifts worked <b>${r.shifts}</b></div><div class="rline">Jobs held <b>${esc(r.jobsHeld.join(', ') || 'none')}</b></div>${r.fired.length ? `<div class="rline">Fired from <b>${esc(r.fired.join(', '))}</b></div>` : ''}</div>
        <div class="rbox"><h3>WHO YOU BECAME</h3>${r.stats.map(s => `<div class="st"><span>${s.name.toUpperCase()}</span><span class="pips">${[1, 2, 3, 4, 5].map(i => `<i class="${i <= s.rank ? 'on' : ''}"></i>`).join('')}</span><span class="r">${s.title}</span></div>`).join('')}</div>
        <div class="rbox"><h3>THE PEOPLE</h3>${r.people.length ? r.people.map(p => `<div class="rline"><span style="color:${p.color};font-weight:800">${esc(p.name)}</span><b>Rank ${p.rank}${p.rank >= 10 ? ' ♥' : ''}</b></div>`).join('') : '<p>You never really met anyone.</p>'}
          ${r.best ? `<p style="margin-top:12px">Closest to you: <b style="color:${r.best.color}">${esc(r.best.name)}</b>, ${esc(r.best.title.toLowerCase())}.</p>` : ''}
          ${r.gifts ? `<div class="rline">Gifts given <b>${r.gifts}</b></div>` : ''}</div>
        <div class="rbox"><h3>WHERE THE TIME WENT</h3>${kindRows.map(([n, v]) => `<div class="hbar"><span>${n}</span><span class="b"><i style="width:${Math.round(v / totalSlots * 100)}%"></i></span><span>${v}</span></div>`).join('')}
          ${r.tempted ? `<p>The phone ate <b>${r.tempted}</b> slots you meant to spend on something else.</p>` : ''}
          <h3 style="margin-top:14px">MOST DONE</h3>${r.topActivities.map(([n, c]) => `<div class="rline">${esc(n)} <b>×${c}</b></div>`).join('') || '<p>Nothing much.</p>'}</div>
        <div class="rbox"><h3>MOMENTS</h3><div class="rline">Holidays and events <b>${r.events.length}</b></div>
          ${r.moments.map(m => `<div class="rline">★ ${esc(m.name)} <b>${E.dayLabel(m.day)}</b></div>`).join('')}
          ${r.missed.map(m => `<div class="rline" style="color:var(--dim)">✗ Missed: ${esc(m.name)} <b>${E.dayLabel(m.day)}</b></div>`).join('')}</div>
      </div>
      <div style="display:flex;gap:10px;margin-top:30px"><button class="btn primary" id="again"><span>NEW YEAR</span></button><button class="btn" id="title"><span>TITLE</span></button></div></div>`;
    $('#again').onclick = () => nameScreen();
    $('#title').onclick = () => titleScreen();
  }

  titleScreen();
})();
