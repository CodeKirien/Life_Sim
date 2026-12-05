// The city map: one pin per location, showing who's there and what's on. Click a pin to go there.
(function () {
  const LS = window.LS, E = LS.engine, D = LS.data, U = LS.ui;
  const esc = U.esc;
  let selLoc = null;

  // What's at each location this slot.
  U.byLoc = function byLoc(opts) {
    const out = {};
    D.locations.forEach(l => { out[l.id] = []; });
    opts.forEach(o => { (out[o.loc] = out[o.loc] || []).push(o); });
    return out;
  };
  const SPECIAL = ['date', 'moment', 'invite', 'event', 'interview'];

  function mapArt(tod) {
    // Drawn placeholder city. Real art: assets/map/city-<tod>.webp or assets/map/city.webp.
    const land = tod === 'night' ? ['#1d1a33', '#12101f'] : tod === 'evening' ? ['#3a2a4a', '#221a33'] : ['#2f3a52', '#1f2738'];
    const water = tod === 'night' ? '#0c1630' : tod === 'evening' ? '#24305a' : '#2a4f7a';
    const districts = [
      ['Larkspur', 12, 22, 26, 26], ['Eastside', 56, 10, 34, 32], ['Midtown', 42, 36, 28, 26], ['Dellwood', 64, 52, 30, 26],
      ['Old Harbor', 12, 46, 26, 22], ['Downtown', 78, 40, 20, 20], ['Riverfront', 6, 70, 40, 24],
    ];
    const roads = ['M0 34 L100 30', 'M0 56 L100 48', 'M30 0 L36 100', 'M58 0 L62 100', 'M80 0 L84 100', 'M10 10 L90 90'];
    return `<svg class="map-svg" viewBox="0 0 100 100" preserveAspectRatio="none">
      <defs><linearGradient id="mland" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${land[0]}"/><stop offset="1" stop-color="${land[1]}"/></linearGradient></defs>
      <rect width="100" height="100" fill="url(#mland)"/>
      ${districts.map(([, x, y, w, h], i) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="4" fill="rgba(255,255,255,${0.035 + (i % 2) * 0.02})"/>`).join('')}
      ${roads.map(d => `<path d="${d}" stroke="rgba(255,255,255,.08)" stroke-width="1.6" fill="none" vector-effect="non-scaling-stroke" style="stroke-width:6px"/>`).join('')}
      <path d="M102 58 C 90 66, 78 84, 62 84 S 42 74, 28 79 S 8 88, -2 90" stroke="${water}" fill="none" vector-effect="non-scaling-stroke" style="stroke-width:34px;stroke-linecap:round"/>
      <path d="M-4 86 Q 8 80 20 88 Q 28 96 24 104 L-4 104 Z" fill="${water}"/>
      <path d="M102 58 C 90 66, 78 84, 62 84 S 42 74, 28 79 S 8 88, -2 90" stroke="rgba(255,255,255,.12)" fill="none" vector-effect="non-scaling-stroke" style="stroke-width:2px;stroke-dasharray:6 10"/>
    </svg>
    <div class="map-labels">${districts.map(([n, x, y]) => `<span style="left:${x + 1}%;top:${y + 1}%">${esc(n.toUpperCase())}</span>`).join('')}</div>`;
  }

  function pinBadges(list) {
    const S = U.S;
    const ppl = [];
    list.forEach(o => { if (o.pid && !ppl.includes(o.pid)) ppl.push(o.pid); });
    const faces = ppl.map(pid => {
      const def = E.PEOPLE[pid], met = S.people[pid].met;
      const isPartner = S.romance.partner === pid;
      return `<i class="face ${met ? '' : 'unknown'} ${isPartner ? 'partner' : ''}" style="--pc:${def.color}" title="${esc(met ? def.short : '???')}">${met ? esc(def.short[0]) : '?'}</i>`;
    }).join('');
    const star = list.some(o => SPECIAL.includes(o.kind) && !o.locked) ? '<b class="star">★</b>' : '';
    const shift = list.some(o => o.kind === 'shift') ? '<b class="work">$</b>' : '';
    const heart = list.some(o => o.kind === 'date') ? '<b class="heart">♥</b>' : '';
    return heart + shift + star + faces;
  }

  U.renderMap = function renderMap(opts) {
    const S = U.S, slot = E.SLOTS[S.slot], tod = U.tod(slot);
    const at = U.byLoc(opts);
    const shifts = E.shiftsAt(S, S.day, slot);
    const workLoc = shifts.length ? opts.find(o => o.kind === 'shift').loc : null;
    const live = D.locations.filter(l => at[l.id].length);
    if (!selLoc || !at[selLoc] || !at[selLoc].length) selLoc = workLoc || (opts.find(o => o.kind === 'date' || o.kind === 'moment') || {}).loc || 'home';
    const plans = opts.filter(o => ['shift', 'date', 'moment', 'invite', 'interview', 'event'].includes(o.kind));
    U.app.innerHTML = `${U.hud()}<div class="mapview tod-${tod}">
      <div class="map"><div class="map-art">${mapArt(tod)}</div>
        <div class="pins">${D.locations.map(l => {
          const list = at[l.id];
          return `<button class="pin ${list.length ? '' : 'empty'} ${l.id === workLoc ? 'work' : ''} ${l.id === selLoc ? 'sel' : ''}" data-loc="${l.id}" style="left:${l.x}%;top:${l.y}%">
            <span class="dot">${l.icon}</span><span class="lbl">${esc(l.name)}</span><span class="badges">${pinBadges(list)}</span></button>`;
        }).join('')}</div>
        <div class="map-title"><span>${E.SLOT_NAME[slot].toUpperCase()}</span> WHERE TO?</div>
      </div>
      <div class="mapside" id="mapside"></div></div>`;
    U.wireHud();
    const art = U.app.querySelector('.map-art');
    U.firstImage([`assets/map/city-${tod}.webp`, 'assets/map/city.webp'], url => { if (url) art.innerHTML = `<img class="art-map" src="${url}" alt="">`; });

    const side = U.$('#mapside');
    const preview = () => {
      const l = E.LOCS[selLoc], list = at[selLoc] || [];
      side.innerHTML = `<div class="loccard"><div class="hd"><span class="ic">${l.icon}</span><div><div class="nm">${esc(l.name)}</div><div class="ds">${esc(l.district)}</div></div></div>
        <div class="bl">${esc(l.blurb)}</div>
        ${list.length ? `<div class="list">${list.slice(0, 7).map(o => `<div class="it ${o.locked ? 'locked' : ''} kind-${o.kind}"><span>${SPECIAL.includes(o.kind) ? '★ ' : o.kind === 'shift' ? '$ ' : ''}${esc(o.label)}</span></div>`).join('')}${list.length > 7 ? `<div class="it more">+${list.length - 7} more</div>` : ''}</div>
          <button class="btn primary small go" id="goLoc"><span>GO TO ${esc(l.name.toUpperCase())} ▸</span></button>` : '<div class="bl dim">Nothing to do here right now.</div>'}
      </div>
      ${plans.length ? `<div class="plans"><h3>RIGHT NOW</h3>${plans.map(o => `<button class="plan-it kind-${o.kind} ${o.locked ? 'locked' : ''}" data-loc="${o.loc}"><b>${o.kind === 'shift' ? '$' : o.kind === 'date' ? '♥' : '★'}</b> ${esc(o.label)}<small>${esc(E.LOCS[o.loc] ? E.LOCS[o.loc].name : '')}</small></button>`).join('')}</div>` : ''}
      ${shifts.length ? `<div class="warn">You have a shift at ${esc(shifts[0].def.employer)}. Going anywhere else means calling out.</div>` : ''}`;
      if (U.$('#goLoc')) U.$('#goLoc').onclick = () => U.goLoc(selLoc);
      side.querySelectorAll('.plan-it').forEach(b => b.onclick = () => U.goLoc(b.dataset.loc));
    };
    const highlight = () => { U.app.querySelectorAll('.pin').forEach(p => p.classList.toggle('sel', p.dataset.loc === selLoc)); preview(); };
    U.app.querySelectorAll('.pin').forEach(p => {
      p.onmouseenter = () => { if (selLoc !== p.dataset.loc) { selLoc = p.dataset.loc; highlight(); } };
      p.onclick = () => { selLoc = p.dataset.loc; if (at[selLoc].length) U.goLoc(selLoc); else highlight(); };
    });
    preview();
    // Arrow keys hop to the nearest pin in that direction.
    const move = (dx, dy) => {
      const cur = E.LOCS[selLoc];
      let best = null, bd = Infinity;
      live.forEach(l => {
        if (l.id === selLoc) return;
        const vx = l.x - cur.x, vy = l.y - cur.y;
        const along = vx * dx + vy * dy;
        if (along <= 0) return;
        const d = along + Math.abs(vx * dy - vy * dx) * 2;
        if (d < bd) { bd = d; best = l; }
      });
      if (best) { selLoc = best.id; highlight(); }
    };
    U.setScreenKeys(e => {
      if (e.key === 'ArrowRight') { move(1, 0); e.preventDefault(); }
      else if (e.key === 'ArrowLeft') { move(-1, 0); e.preventDefault(); }
      else if (e.key === 'ArrowUp') { move(0, -1); e.preventDefault(); }
      else if (e.key === 'ArrowDown') { move(0, 1); e.preventDefault(); }
      else if (U.isGo(e)) { e.preventDefault(); if (at[selLoc].length) U.goLoc(selLoc); }
      else if (e.key === 'p' || e.key === 'P') U.openPhone();
    });
  };
})();
