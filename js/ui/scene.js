// Visual novel scenes, and the art slots behind them.
//
// Art drops in without code changes. The game looks for (see docs/ART_LIST.md):
//   assets/bg/<location>-<day|evening|night>.webp, then assets/bg/<location>.webp
//   assets/sprites/<person>/<expression>.png, then assets/sprites/<person>/neutral.png
//   assets/cg/<id>.webp (full-screen key art, shown by an ['@cg', id] line)
//   assets/map/city-<day|evening|night>.webp, then assets/map/city.webp
// Anything missing gets a drawn placeholder.
//
// Scene lines: [speaker, text], where speaker can carry an expression: 'Rosa:happy'. '' is narration, 'You' is the player.
// Stage directions: ['@bg', locationId], ['@enter', personId, 'left'|'center'|'right', expression], ['@exit', personId],
// ['@fade'] (fade to black and back), ['@cg', id] / ['@cgoff'].
(function () {
  const LS = window.LS, E = LS.engine, D = LS.data, U = LS.ui;
  const esc = U.esc;
  U.EXPRESSIONS = ['neutral', 'happy', 'sad', 'angry', 'surprised', 'blush'];

  // ── Art loading with fallbacks ─────────────────────────
  const known = {}; // url -> true (exists) / false (missing)
  function firstImage(urls, cb) {
    const tryAt = i => {
      if (i >= urls.length) return cb(null);
      const u = urls[i];
      if (known[u] === false) return tryAt(i + 1);
      if (known[u] === true) return cb(u);
      const img = new Image();
      img.onload = () => { known[u] = true; cb(u); };
      img.onerror = () => { known[u] = false; tryAt(i + 1); };
      img.src = u;
    };
    tryAt(0);
  }
  U.firstImage = firstImage;

  function hash(str) { let h = 2166136261; for (const c of String(str)) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; }
  function rng(seed) { let x = seed || 1; return () => ((x = Math.imul(x ^ (x >>> 15), 2246822507) ^ Math.imul(x ^ (x >>> 13), 3266489909), (x >>> 0) / 4294967296)); }

  // ── Placeholder backgrounds ────────────────────────────
  function placeholderBg(loc, tod) {
    const r = rng(hash(loc.id));
    const lit = tod !== 'day';
    const win = lit ? '#ffd27a' : 'rgba(255,255,255,.18)';
    let g = '';
    const skyline = (y, n, col, alpha) => {
      let s = '', x = -20;
      while (x < 1940) {
        const w = 60 + r() * 140, h = 120 + r() * 380;
        s += `<rect x="${x}" y="${y - h}" width="${w}" height="${h + 400}" fill="${col}" opacity="${alpha}"/>`;
        if (lit && alpha > .5) for (let wy = y - h + 20; wy < y - 20; wy += 34) for (let wx = x + 12; wx < x + w - 16; wx += 26) if (r() < .35) s += `<rect x="${wx}" y="${wy}" width="10" height="16" fill="${win}" opacity=".8"/>`;
        x += w + r() * 18;
      }
      return s;
    };
    if (loc.scene === 'interior') {
      g += `<rect x="0" y="0" width="1920" height="760" fill="rgba(255,255,255,.04)"/>`;
      for (let i = 0; i < 3; i++) { const x = 180 + i * 560 + r() * 60; g += `<rect x="${x}" y="150" width="360" height="380" fill="${lit ? '#1b2448' : '#9cc3ff'}" opacity="${lit ? .9 : .35}"/><rect x="${x + 176}" y="150" width="8" height="380" fill="rgba(0,0,0,.3)"/><rect x="${x}" y="336" width="360" height="8" fill="rgba(0,0,0,.3)"/>`; }
      g += `<rect x="0" y="760" width="1920" height="320" fill="rgba(0,0,0,.35)"/><rect x="0" y="740" width="1920" height="24" fill="rgba(255,255,255,.08)"/>`;
      for (let i = 0; i < 4; i++) { const x = 260 + i * 460; g += `<line x1="${x}" y1="0" x2="${x}" y2="90" stroke="rgba(0,0,0,.4)" stroke-width="3"/><path d="M${x - 40} 130 L${x + 40} 130 L${x + 20} 90 L${x - 20} 90 Z" fill="${lit ? '#ffcf73' : 'rgba(255,255,255,.25)'}"/>`; }
      g += `<rect x="560" y="640" width="800" height="140" fill="rgba(0,0,0,.35)"/>`;
    } else if (loc.scene === 'street') {
      g += skyline(620, 0, 'rgba(0,0,0,.25)', .5) + skyline(820, 0, 'rgba(10,8,18,.75)', .9);
      g += `<rect x="0" y="820" width="1920" height="260" fill="rgba(0,0,0,.4)"/><rect x="0" y="840" width="1920" height="10" fill="rgba(255,255,255,.08)"/>`;
      for (let x = 120; x < 1920; x += 420) g += `<rect x="${x}" y="560" width="10" height="280" fill="rgba(0,0,0,.6)"/><circle cx="${x + 5}" cy="556" r="18" fill="${lit ? '#ffd27a' : 'rgba(255,255,255,.2)'}"/>`;
    } else if (loc.scene === 'park') {
      g += `<path d="M0 760 Q 480 640 960 720 T 1920 700 L1920 1080 L0 1080 Z" fill="rgba(0,40,20,.45)"/>`;
      for (let i = 0; i < 9; i++) { const x = r() * 1920, s = .6 + r() * .8, y = 700 + r() * 120; g += `<rect x="${x - 8 * s}" y="${y - 140 * s}" width="${16 * s}" height="${150 * s}" fill="rgba(30,20,10,.7)"/><circle cx="${x}" cy="${y - 180 * s}" r="${90 * s}" fill="rgba(20,70,40,.75)"/><circle cx="${x - 50 * s}" cy="${y - 140 * s}" r="${60 * s}" fill="rgba(20,70,40,.6)"/>`; }
      g += `<rect x="0" y="900" width="1920" height="180" fill="rgba(0,0,0,.25)"/>`;
    } else if (loc.scene === 'water') {
      g += skyline(560, 0, 'rgba(10,8,18,.45)', .5);
      g += `<rect x="0" y="560" width="1920" height="520" fill="rgba(10,30,60,.55)"/>`;
      for (let y = 600; y < 1080; y += 38) g += `<path d="M0 ${y} Q 120 ${y - 10} 240 ${y} T 480 ${y} T 720 ${y} T 960 ${y} T 1200 ${y} T 1440 ${y} T 1680 ${y} T 1920 ${y}" stroke="rgba(255,255,255,${lit ? .12 : .18})" stroke-width="3" fill="none"/>`;
      g += `<rect x="0" y="930" width="1920" height="150" fill="rgba(0,0,0,.35)"/>`;
    } else if (loc.scene === 'rooftop') {
      g += skyline(760, 0, 'rgba(10,8,18,.55)', .9);
      g += `<rect x="1380" y="300" width="160" height="200" rx="20" fill="rgba(0,0,0,.6)"/><rect x="1400" y="500" width="10" height="260" fill="rgba(0,0,0,.6)"/><rect x="1510" y="500" width="10" height="260" fill="rgba(0,0,0,.6)"/>`;
      g += `<rect x="0" y="820" width="1920" height="260" fill="rgba(0,0,0,.55)"/><rect x="0" y="800" width="1920" height="30" fill="rgba(255,255,255,.1)"/>`;
    }
    const tint = tod === 'evening' ? 'linear-gradient(rgba(255,120,80,.28), rgba(120,40,140,.35))' : tod === 'night' ? 'linear-gradient(rgba(8,10,40,.55), rgba(4,4,20,.7))' : 'linear-gradient(rgba(255,255,255,.08), rgba(0,0,0,0))';
    return `<div class="ph-bg" style="background:${tint}, linear-gradient(${loc.palette[0]}, ${loc.palette[1]})">
      <svg viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice">${g}</svg>
      <div class="ph-tag">PLACEHOLDER · assets/bg/${esc(loc.id)}-${tod}.webp</div></div>`;
  }
  // Fill an element with a location's background for a time of day.
  U.bgInto = function bgInto(el, locId, tod) {
    const loc = E.LOCS[locId] || E.LOCS.home;
    el.innerHTML = placeholderBg(loc, tod);
    el.dataset.loc = loc.id;
    firstImage([`assets/bg/${loc.id}-${tod}.webp`, `assets/bg/${loc.id}.webp`], url => {
      if (!url || el.dataset.loc !== loc.id) return;
      el.innerHTML = `<img class="art-bg" src="${url}" alt="">`;
    });
  };

  // ── Placeholder sprites ────────────────────────────────
  const HAIR = [
    'M38 150 Q40 70 100 64 Q160 70 162 150 Q150 104 100 100 Q50 104 38 150 Z', // short
    'M34 170 Q30 66 100 62 Q170 66 166 170 L170 290 Q150 250 150 170 Q146 108 100 104 Q54 108 50 170 Q50 250 30 290 Z', // long
    'M40 150 Q42 74 100 66 Q158 74 160 150 Q148 108 100 104 Q52 108 40 150 Z M76 40 a24 24 0 1 0 48 0 a24 24 0 1 0 -48 0', // bun
    'M30 160 Q20 100 50 80 Q60 50 100 52 Q140 50 150 80 Q180 100 170 160 Q160 120 140 110 Q120 96 100 100 Q80 96 60 110 Q40 120 30 160 Z', // curly
  ];
  function face(expr) {
    const eyes = expr === 'surprised' ? '<circle cx="80" cy="168" r="7"/><circle cx="120" cy="168" r="7"/>' : expr === 'happy' || expr === 'blush' ? '<path d="M72 170 Q80 160 88 170" stroke-width="5" fill="none"/><path d="M112 170 Q120 160 128 170" stroke-width="5" fill="none"/>' : '<ellipse cx="80" cy="168" rx="5" ry="7"/><ellipse cx="120" cy="168" rx="5" ry="7"/>';
    const brows = expr === 'angry' ? '<path d="M68 150 L92 158" stroke-width="5"/><path d="M132 150 L108 158" stroke-width="5"/>' : expr === 'sad' ? '<path d="M70 156 L92 150" stroke-width="4"/><path d="M130 156 L108 150" stroke-width="4"/>' : '';
    const mouth = { happy: '<path d="M80 196 Q100 216 120 196" stroke-width="5" fill="none"/>', blush: '<path d="M86 198 Q100 208 114 198" stroke-width="4" fill="none"/>', sad: '<path d="M82 206 Q100 192 118 206" stroke-width="5" fill="none"/>', angry: '<path d="M84 204 L116 204" stroke-width="5"/>', surprised: '<ellipse cx="100" cy="204" rx="9" ry="12"/>', neutral: '<path d="M86 202 L114 202" stroke-width="4"/>' }[expr] || '';
    const cheeks = expr === 'blush' ? '<ellipse cx="68" cy="190" rx="14" ry="7" fill="#ff8fb0" opacity=".7" stroke="none"/><ellipse cx="132" cy="190" rx="14" ry="7" fill="#ff8fb0" opacity=".7" stroke="none"/>' : '';
    return `<g fill="#1b1626" stroke="#1b1626" stroke-linecap="round">${cheeks}${eyes}${brows}${mouth}</g>`;
  }
  function mix(a, b, t) {
    const pa = [1, 3, 5].map(i => parseInt(a.slice(i, i + 2), 16)), pb = [1, 3, 5].map(i => parseInt(b.slice(i, i + 2), 16));
    return '#' + pa.map((v, i) => Math.round(v + (pb[i] - v) * t).toString(16).padStart(2, '0')).join('');
  }
  function placeholderSprite(pid, expr, unknown) {
    const def = E.PEOPLE[pid];
    const col = unknown ? '#2a2440' : def.color;
    const hair = HAIR[hash(pid) % HAIR.length];
    return `<svg class="ph-sprite" viewBox="0 0 200 420" preserveAspectRatio="xMidYMax meet">
      <path d="M14 420 C14 320 54 282 100 282 C146 282 186 320 186 420 Z" fill="${col}"/>
      <path d="M70 282 L100 330 L130 282 Z" fill="rgba(0,0,0,.25)"/>
      <rect x="84" y="226" width="32" height="62" fill="${unknown ? '#1e1a2e' : '#e9e1ef'}"/>
      <circle cx="100" cy="170" r="64" fill="${unknown ? '#1e1a2e' : '#f1eaf5'}"/>
      ${unknown ? '<text x="100" y="196" text-anchor="middle" font-size="80" font-weight="900" fill="#8b85a3" font-family="Impact, sans-serif">?</text>' : face(expr)}
      <path d="${hair}" fill="${unknown ? '#14111f' : mix(col, '#14111f', 0.45)}"/>
    </svg>`;
  }
  // A sprite element for a person and expression: art if it exists, placeholder otherwise.
  U.spriteEl = function spriteEl(pid, expr, opts) {
    opts = opts || {};
    expr = U.EXPRESSIONS.includes(expr) ? expr : 'neutral';
    const def = E.PEOPLE[pid];
    const el = document.createElement('div');
    el.className = 'sprite' + (opts.unknown ? ' unknown' : '');
    el.dataset.pid = pid;
    el.style.setProperty('--pc', def.color);
    const fill = () => {
      el.dataset.expr = expr;
      el.innerHTML = placeholderSprite(pid, expr, opts.unknown) + (opts.unknown ? '' : `<div class="ph-name">${esc(def.short)}${expr !== 'neutral' ? ` · ${expr}` : ''}</div>`);
      if (opts.unknown) return;
      firstImage([`assets/sprites/${pid}/${expr}.png`, `assets/sprites/${pid}/neutral.png`], url => { if (url && el.dataset.expr === expr) el.innerHTML = `<img class="art-sprite" src="${url}" alt="${esc(def.short)}">`; });
    };
    el.setExpr = e => { e = U.EXPRESSIONS.includes(e) ? e : 'neutral'; if (e !== el.dataset.expr) { expr = e; fill(); } };
    fill();
    return el;
  };

  // ── Speakers ───────────────────────────────────────────
  function parseSpeaker(sp) {
    const [name, expr] = String(sp || '').split(':');
    const def = name && D.people.find(d => d.short === name || d.name === name);
    return { name, expr: expr || null, pid: def ? def.id : null };
  }

  // ── The scene player ───────────────────────────────────
  // opts: pid (who the scene is with), banner {k, n, tt}, choice {prompt, options}, bg (location id), tod, mood (default expression), cast (people on stage at the start)
  U.playLines = function playLines(lines, opts, done) {
    opts = opts || {};
    const S = U.S;
    lines = lines || [];
    const pc = opts.pid ? E.PEOPLE[opts.pid].color : null;
    const tod = opts.tod || (S ? U.tod(E.SLOTS[Math.min(S.slot, 3)]) : 'day');
    const el = U.layer('vn', `<div class="vn-bg"></div><div class="vn-stage"></div><div class="vn-cg hidden"></div><div class="vn-fade"></div>
      ${opts.banner ? `<div class="banner" style="${pc ? `--pc:${pc}` : ''}"><span class="k">${esc(opts.banner.k)}</span><div class="n">${esc(opts.banner.n)}</div><div class="tt">${esc(opts.banner.tt || '')}</div></div>` : ''}
      <div class="vn-bottom"><div class="choices hidden"></div><div class="dlg"><div class="who hidden"></div><div class="txt"></div><div class="more">▼</div></div></div>`);
    const bgEl = el.querySelector('.vn-bg'), stage = el.querySelector('.vn-stage'), cgEl = el.querySelector('.vn-cg'), fadeEl = el.querySelector('.vn-fade');
    const dlg = el.querySelector('.dlg'), who = el.querySelector('.who'), txt = el.querySelector('.txt'), ch = el.querySelector('.choices');
    U.bgInto(bgEl, opts.bg || (S && U.view.loc) || 'home', tod);

    const onStage = {}; // pid -> sprite element
    const layout = () => {
      const ids = Object.keys(onStage);
      const pos = ids.length === 1 ? ['center'] : ids.length === 2 ? ['left', 'right'] : ['left', 'center', 'right'];
      ids.forEach((id, i) => { const s = onStage[id]; if (!s.fixed) s.dataset.pos = pos[i] || 'center'; });
    };
    const enter = (pid, pos, expr) => {
      if (!E.PEOPLE[pid]) return;
      if (onStage[pid]) { if (expr) onStage[pid].setExpr(expr); return; }
      if (Object.keys(onStage).length >= 3) exit(Object.keys(onStage).find(id => id !== opts.pid));
      const s = U.spriteEl(pid, expr || 'neutral');
      if (pos) { s.dataset.pos = pos; s.fixed = true; }
      onStage[pid] = s;
      stage.appendChild(s);
      layout();
    };
    const exit = pid => { const s = onStage[pid]; if (!s) return; delete onStage[pid]; s.classList.add('leaving'); setTimeout(() => s.remove(), 250); layout(); };
    (opts.cast || (opts.pid ? [opts.pid] : [])).forEach(pid => enter(pid, null, opts.mood || 'neutral'));

    let i = -1, choosing = false, busy = false;
    const show = () => {
      const line = lines[i];
      const sp = line[0], t = line[1];
      if (typeof sp === 'string' && sp[0] === '@') return direct(line);
      const p = parseSpeaker(sp);
      if (p.pid) enter(p.pid, null, null);
      Object.entries(onStage).forEach(([id, s]) => {
        s.classList.toggle('talking', id === p.pid);
        s.classList.toggle('dim', !!p.name && id !== p.pid);
        if (id === p.pid) s.setExpr(p.expr || (id === opts.pid && opts.mood) || 'neutral');
      });
      const c = U.colorFor(p.name, opts.pid);
      dlg.style.setProperty('--pc', c || pc || 'var(--hot)');
      who.classList.toggle('hidden', !p.name);
      who.classList.toggle('you', p.name === 'You');
      who.textContent = p.name === 'You' ? (S ? S.name : 'You') : p.name;
      txt.className = 'txt' + (p.name ? '' : ' narr');
      txt.innerHTML = U.nm(t);
    };
    const direct = line => {
      const [cmd, a, b, c] = line;
      if (cmd === '@bg') { U.bgInto(bgEl, a, b || tod); return nextLine(); }
      if (cmd === '@enter') { enter(a, b, c); return nextLine(); }
      if (cmd === '@exit') { exit(a); return nextLine(); }
      if (cmd === '@cg') {
        return firstImage([`assets/cg/${a}.webp`], url => { if (url) { cgEl.innerHTML = `<img src="${url}" alt="">`; cgEl.classList.remove('hidden'); } nextLine(); });
      }
      if (cmd === '@cgoff') { cgEl.classList.add('hidden'); return nextLine(); }
      if (cmd === '@fade') {
        busy = true;
        fadeEl.classList.add('on');
        setTimeout(() => { busy = false; fadeEl.classList.remove('on'); nextLine(); }, 1600);
        return;
      }
      nextLine();
    };
    const nextLine = () => {
      if (choosing || busy) return;
      i++;
      if (i < lines.length) return show();
      if (opts.choice) return showChoice();
      finish();
    };
    const showChoice = () => {
      choosing = true;
      el.querySelector('.more').classList.add('hidden');
      ch.classList.remove('hidden');
      const optsList = opts.choice.options;
      ch.innerHTML = (opts.choice.prompt ? `<div class="note">${U.nm(opts.choice.prompt)}</div>` : '') + optsList.map((o, j) => `<button class="btn ${j === 0 ? 'sel' : ''} ${o.flirt ? 'flirt' : ''}" data-j="${j}"><span>${o.flirt && !/^💗/.test(o.text) ? '💗 ' : ''}${U.nm(o.text)}</span></button>`).join('');
      const bs = [...ch.querySelectorAll('.btn')];
      let k = 0;
      const hl = () => bs.forEach((b, j) => b.classList.toggle('sel', j === k));
      bs.forEach((b, j) => { b.onmouseenter = () => { k = j; hl(); }; b.onclick = ev => { ev.stopPropagation(); finish(j); }; });
      el._keys = e => {
        if (e.key === 'ArrowDown') { k = (k + 1) % bs.length; hl(); e.preventDefault(); }
        if (e.key === 'ArrowUp') { k = (k - 1 + bs.length) % bs.length; hl(); e.preventDefault(); }
        if (['1', '2', '3', '4', '5'].includes(e.key) && bs[+e.key - 1]) finish(+e.key - 1);
        if (U.isGo(e)) { e.preventDefault(); finish(k); }
      };
    };
    const finish = j => { off(); el.remove(); if (done) done(j); };
    el.onclick = e => { if (!choosing && !e.target.closest('.choices')) nextLine(); };
    const off = U.pushKeys(e => { if (choosing) return el._keys(e); if (U.isGo(e)) { e.preventDefault(); nextLine(); } });
    if (!lines.length && opts.choice) { showChoice(); } else nextLine();
    return el;
  };

  // The engine's pending scene (a rank-up or a date): play it, resolve the choice, play the reply.
  U.playPending = function playPending(done, ctx) {
    ctx = ctx || {};
    const S = U.S;
    const sc = E.pendingScene(S);
    if (!sc) return done();
    const def = E.PEOPLE[sc.pid];
    const bg = sc.loc || ctx.bg || U.view.loc || 'home';
    U.playLines(sc.lines, { pid: sc.pid, banner: sc.banner, choice: sc.choice, bg, tod: ctx.tod }, j => {
      const r = E.resolveScene(S, j);
      U.save();
      const mood = r.score === 'great' ? 'happy' : r.score === 'bad' ? 'sad' : null;
      U.playLines(r.reply || [], { pid: sc.pid, bg, tod: ctx.tod, mood }, () => {
        if (r.kind === 'date') return dateBanner(def, r, done);
        U.rankBanner(def, r.rank, r.romance === 'dating', done);
      });
    });
  };

  U.rankBanner = function rankBanner(def, rank, dating, done) {
    const el = U.layer('rankup', `<div class="inner" style="--pc:${def.color}"><div class="a">${dating ? '💗 YOU\'RE DATING' : rank === 1 ? 'NEW CONNECTION' : '♥ BOND DEEPENED'}</div><div class="b">${esc(def.short.toUpperCase())}</div><div class="c">${rank >= 10 ? 'RANK 10 · MAX' : `RANK ${rank}`} · ${esc(def.title.toUpperCase())}</div></div>`);
    el.style.setProperty('--pc', def.color);
    const close = () => { off(); el.remove(); if (done) done(); };
    const off = U.pushKeys(e => { if (U.isGo(e) || e.key === 'Escape') { e.preventDefault(); close(); } });
    el.onclick = close;
  };
  const MILESTONE = { first: 'FIRST DATE', kiss: 'FIRST KISS', night: 'A NIGHT TOGETHER' };
  function dateBanner(def, r, done) {
    const pref = { loves: `${def.short} loved this spot`, hates: `Not ${def.short}'s kind of place`, neutral: '' }[r.pref] || '';
    const el = U.layer('rankup', `<div class="inner" style="--pc:${def.color}"><div class="a">${r.milestone ? '💗 ' + MILESTONE[r.milestone] : r.closeness === null ? '🤫 A SECRET DATE' : '♥ DATE NIGHT'}</div><div class="b">${esc(def.short.toUpperCase())}</div>
      <div class="c">${r.closeness !== null ? `CLOSENESS ${r.closeness}/100 (${r.gain >= 0 ? '+' : ''}${r.gain})` : 'NOBODY SAW. PROBABLY.'}${pref ? ' · ' + esc(pref.toUpperCase()) : ''}</div></div>`);
    const close = () => { off(); el.remove(); if (done) done(); };
    const off = U.pushKeys(e => { if (U.isGo(e) || e.key === 'Escape') { e.preventDefault(); close(); } });
    el.onclick = close;
  }
})();
