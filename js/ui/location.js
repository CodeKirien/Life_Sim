// A location: its background, the people here as sprites, and what you can do here this slot.
(function () {
  const LS = window.LS, E = LS.engine, U = LS.ui;
  const esc = U.esc;
  let sel = 0;
  let lastLoc = null;
  const PEOPLE_KINDS = ['date', 'moment', 'invite', 'hangout', 'meet'];

  function companionRows(o) {
    const S = U.S;
    const actId = o.key.split(':')[1];
    const rows = [{ key: '__alone', label: 'Go alone', fx: [] }];
    o.companions.forEach(pid => {
      const def = E.PEOPLE[pid], p = S.people[pid];
      const known = p.rank >= 3 && def.loves.includes(actId);
      const partner = S.romance.partner === pid;
      rows.push({ key: pid, pid, label: `Invite ${def.short}${partner ? ' ♥' : ''}`, fx: [{ t: known ? `${def.short.toUpperCase()} ♥ LOVES THIS` : `${def.short.toUpperCase()} ♥`, c: 'love' }] });
    });
    rows.push({ key: '__back', label: '← Back', fx: [] });
    return rows;
  }

  U.renderLocation = function renderLocation(locId, opts) {
    const S = U.S, slot = E.SLOTS[S.slot], tod = U.tod(slot);
    const loc = E.LOCS[locId] || E.LOCS.home;
    if (lastLoc !== locId) { sel = 0; lastLoc = locId; }
    const here = opts.filter(o => o.loc === loc.id);
    const picking = U.companionFor;
    const rows = picking ? companionRows(picking) : here;
    if (sel >= rows.length) sel = 0;
    const forced = opts.length === 1 && opts[0].kind === 'oversleep';
    U.app.innerHTML = `${U.hud()}<div class="locview">
      <div class="loc-bg" id="locbg"></div>
      <div class="loc-stage" id="locstage"></div>
      <div class="loc-title"><span class="ic">${loc.icon}</span><div><div class="nm">${esc(loc.name.toUpperCase())}</div><div class="ds">${esc(loc.district)} · ${E.SLOT_NAME[slot]}</div></div></div>
      <div class="locpanel">
        <div class="menuhead"><span>${picking ? "WHO'S COMING?" : forced ? 'TOO LATE' : "WHAT'S THE MOVE?"}</span></div>
        <div class="menu" id="menu">${rows.map((o, i) => `<button class="opt kind-${o.kind || 'comp'} ${o.partner ? 'partner' : ''} ${i === sel ? 'sel' : ''} ${o.locked ? 'locked' : ''}" data-i="${i}">
            <span class="t">${o.kind === 'date' ? '<em>♥</em>' : ['event', 'moment', 'invite'].includes(o.kind) ? '<em>★</em>' : o.kind === 'shift' ? '<em>$</em>' : ''}${esc(o.label)}</span>
            <span class="fx">${(o.fx || []).map(f => `<b class="${f.c}">${esc(f.t)}</b>`).join('')}</span></button>`).join('') || '<div class="flavor">Nothing to do here right now.</div>'}</div>
        <div class="flavor" id="flavor"></div>
        ${forced ? '' : `<button class="btn small backmap" id="backmap"><span>◂ BACK TO MAP (ESC)</span></button>`}
      </div></div>`;
    U.wireHud();
    U.bgInto(U.$('#locbg'), loc.id, tod);

    // Sprites: the people you can spend this slot with, here.
    const stage = U.$('#locstage');
    const people = [];
    here.forEach(o => { if (o.pid && PEOPLE_KINDS.includes(o.kind) && !people.some(p => p.pid === o.pid)) people.push(o); });
    people.slice(0, 4).forEach((o, i) => {
      const met = S.people[o.pid].met;
      const partner = S.romance.partner === o.pid;
      const sp = U.spriteEl(o.pid, partner ? 'happy' : 'neutral', { unknown: !met });
      sp.dataset.pos = people.length === 1 ? 'center' : ['left', 'right', 'center', 'farright'][i];
      sp.classList.add('clickable');
      if (o.locked) sp.classList.add('dim');
      sp.title = o.label;
      const tag = document.createElement('div');
      tag.className = 'sp-tag';
      tag.innerHTML = `${o.kind === 'date' ? '♥ ' : o.kind === 'meet' ? '? ' : ''}${esc(met ? E.PEOPLE[o.pid].short : '???')}${partner ? ' ♥' : ''}`;
      sp.appendChild(tag);
      sp.onclick = () => { if (!picking) U.pick(o); };
      sp.onmouseenter = () => { const idx = rows.indexOf(o); if (idx >= 0) { sel = idx; highlight(false); } };
      stage.appendChild(sp);
    });

    const menu = U.$('#menu');
    const showFlavor = () => {
      const o = rows[sel], f = U.$('#flavor');
      if (!o) { f.innerHTML = esc(loc.blurb); return; }
      let h = '';
      if (o.place && o.place !== loc.name) h += `<b>${esc(o.place)}</b>`;
      if (o.desc) h += `${h ? ' · ' : ''}${U.nm(o.desc)}`;
      if (!h && !picking) h = esc(loc.blurb);
      if (o.locked) h += `<div class="lock">🔒 ${esc(o.reason)}</div>`;
      f.innerHTML = h || '&nbsp;';
    };
    const highlight = scroll => {
      menu.querySelectorAll('.opt').forEach((b, i) => b.classList.toggle('sel', i === sel));
      if (scroll) { const b = menu.querySelector('.opt.sel'); if (b) b.scrollIntoView({ block: 'nearest' }); }
      stage.querySelectorAll('.sprite').forEach(s => s.classList.toggle('talking', rows[sel] && rows[sel].pid === s.dataset.pid));
      showFlavor();
    };
    const choose = o => {
      if (!o) return;
      if (picking) {
        if (o.key === '__back') { U.companionFor = null; sel = 0; return U.renderGame(); }
        return U.pick(picking, o.key === '__alone' ? null : o.key);
      }
      if (o.locked) { const b = U.$('#menu .opt.sel'); if (b) b.animate([{ transform: 'skewX(-10deg) translateX(0)' }, { transform: 'skewX(-10deg) translateX(8px)' }, { transform: 'skewX(-10deg) translateX(0)' }], 160); return; }
      U.pick(o);
    };
    menu.querySelectorAll('.opt').forEach(b => {
      b.onmousemove = () => { if (sel !== +b.dataset.i) { sel = +b.dataset.i; highlight(false); } };
      b.onclick = () => { sel = +b.dataset.i; choose(rows[sel]); };
    });
    highlight(true);
    if (U.$('#backmap')) U.$('#backmap').onclick = () => U.goMap();
    U.setScreenKeys(e => {
      if (e.key === 'ArrowDown' && rows.length) { sel = (sel + 1) % rows.length; highlight(true); e.preventDefault(); }
      else if (e.key === 'ArrowUp' && rows.length) { sel = (sel - 1 + rows.length) % rows.length; highlight(true); e.preventDefault(); }
      else if (U.isGo(e)) { e.preventDefault(); choose(rows[sel]); }
      else if (e.key === 'Escape') { if (picking) { U.companionFor = null; sel = 0; U.renderGame(); } else if (!forced) U.goMap(); }
      else if (e.key === 'p' || e.key === 'P') U.openPhone();
    });
  };
})();
