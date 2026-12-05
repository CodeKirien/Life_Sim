// The phone: texts, bank, jobs, calendar, planner, stats, people, and love.
(function () {
  const LS = window.LS, E = LS.engine, D = LS.data, U = LS.ui;
  const esc = U.esc;
  let phone = { tab: 'texts', thread: null, month: null, pick: null, msg: '' };
  // ── Phone ──────────────────────────────────────────────
  const TABS = [['texts', 'TEXTS'], ['bank', 'BANK'], ['jobs', 'JOBS'], ['cal', 'CAL'], ['plan', 'PLANNER'], ['stats', 'STATS'], ['people', 'PEOPLE'], ['love', '♥ LOVE']];
  let phoneEl = null, phoneOff = null;
  U.openPhone = function openPhone(tab) {
    if (phoneEl) return;
    if (tab) phone.tab = tab;
    phone.msg = '';
    phoneEl = U.layer('overlay', '<div class="phone"></div>');
    phoneEl.onclick = e => { if (e.target === phoneEl) closePhone(); };
    phoneOff = U.pushKeys(e => {
      if (e.key === 'Escape' || ((e.key === 'p' || e.key === 'P') && !/INPUT|SELECT/.test(document.activeElement.tagName))) { closePhone(); }
      const i = TABS.findIndex(t => t[0] === phone.tab);
      if (e.key === 'ArrowRight') { phone.tab = TABS[(i + 1) % TABS.length][0]; phone.thread = null; drawPhone(); }
      if (e.key === 'ArrowLeft') { phone.tab = TABS[(i - 1 + TABS.length) % TABS.length][0]; phone.thread = null; drawPhone(); }
    });
    drawPhone();
  };
  function closePhone(then) {
    const S = U.S;
    if (!phoneEl) return;
    phoneOff(); phoneEl.remove(); phoneEl = null; phone.thread = null;
    U.save();
    if (then) then(); else U.renderGame();
  }
  function drawPhone() {
    const S = U.S;
    const unread = S.texts.filter(t => !t.read).length;
    const ph = phoneEl.querySelector('.phone');
    ph.innerHTML = `<div class="top"><span>${E.dayLabel(S.day)} · ${E.SLOT_NAME[E.SLOTS[S.slot]]}</span><span>${U.money(S.cash)}</span><button id="pclose">CLOSE ✕</button></div>
      <div class="tabs">${TABS.map(([id, t]) => `<button class="${phone.tab === id ? 'on' : ''}" data-t="${id}">${t}${id === 'texts' && unread ? `<i>${unread}</i>` : ''}</button>`).join('')}</div>
      <div class="body" id="pbody"></div>`;
    ph.querySelectorAll('.tabs button').forEach(b => b.onclick = () => { phone.tab = b.dataset.t; phone.thread = null; phone.msg = ''; drawPhone(); });
    U.$('#pclose').onclick = () => closePhone();
    const body = U.$('#pbody');
    ({ texts: tabTexts, bank: tabBank, jobs: tabJobs, cal: tabCal, plan: tabPlan, stats: tabStats, people: tabPeople, love: tabLove })[phone.tab](body);
  }

  function tabTexts(body) {
    const S = U.S;
    if (phone.thread) {
      const list = S.texts.filter(t => t.from === phone.thread);
      list.forEach(t => { t.read = true; });
      body.innerHTML = `<div class="thread-item" id="tback"><span class="nm">← ${esc(E.contactName(phone.thread))}</span></div>` +
        list.map(t => `<div class="bubble">${U.nm(t.body)}${t.action && t.action.type === 'offer' ? `<div class="acts">${t.action.done ? `<span class="done">${t.action.done.toUpperCase()}</span>` : S.offers.some(o => o.id === t.action.offer) ? `<button data-ok="${t.action.offer}">ACCEPT</button><button data-no="${t.action.offer}">DECLINE</button>` : '<span class="done">EXPIRED</span>'}</div>` : ''}</div><div class="stamp">${E.dayLabel(t.day)} · ${E.SLOT_NAME[E.SLOTS[t.slot]] || ''}</div>`).join('');
      U.$('#tback').onclick = () => { phone.thread = null; drawPhone(); };
      body.querySelectorAll('[data-ok],[data-no]').forEach(b => b.onclick = () => {
        const id = +(b.dataset.ok || b.dataset.no);
        const err = E.answerOffer(S, id, !!b.dataset.ok);
        if (err) U.toast(err);
        U.save(); drawPhone();
      });
      body.scrollTop = body.scrollHeight;
      return;
    }
    const threads = {};
    S.texts.forEach(t => { threads[t.from] = t; });
    const order = Object.values(threads).sort((a, b) => b.id - a.id);
    body.innerHTML = order.length ? order.map(t => {
      const n = S.texts.filter(x => x.from === t.from && !x.read).length;
      return `<div class="thread-item" data-f="${esc(t.from)}"><div><div class="nm">${esc(E.contactName(t.from))}</div><div class="pv">${U.nm(t.body)}</div></div>${n ? `<i>${n}</i>` : ''}</div>`;
    }).join('') : '<p>No messages.</p>';
    body.querySelectorAll('.thread-item').forEach(el => el.onclick = () => { phone.thread = el.dataset.f; drawPhone(); });
  }

  function tabBank(body) {
    const S = U.S;
    const up = E.upcomingBills(S);
    const sb = S.log.spentBy;
    body.innerHTML = `<h4>BALANCE</h4><div class="bignum" style="color:${S.cash < 0 ? 'var(--hot)' : 'var(--sun)'}">${U.money(S.cash)}</div>
      ${S.missedRents ? `<p class="bad" style="color:var(--hot);font-weight:800">Rent missed ${S.missedRents}× in a row. ${D.config.evictAfterMissedRents} means eviction.</p>` : ''}
      <h4>COMING UP (31 DAYS)</h4><table class="tbl">${up.map(b => `<tr><td>${E.dayLabel(b.day)}</td><td>${esc(b.label)}</td><td class="n neg">−${U.money(b.amount)}</td></tr>`).join('')}</table>
      <h4>THIS YEAR</h4><table class="tbl"><tr><td>Earned</td><td class="n pos">${U.money(S.log.earned)}</td></tr>
        ${Object.entries(sb).map(([k, v]) => `<tr><td>Spent on ${esc(k)}</td><td class="n neg">−${U.money(v)}</td></tr>`).join('')}</table>
      <h4>RECENT</h4><table class="tbl">${S.ledger.slice(0, 40).map(l => `<tr><td>${E.dayLabel(l.day)}</td><td>${esc(l.label)}</td><td class="n ${l.amount < 0 ? 'neg' : 'pos'}">${l.amount < 0 ? '' : '+'}${U.money(l.amount)}</td></tr>`).join('') || '<tr><td>Nothing yet.</td></tr>'}</table>`;
  }

  function tabJobs(body) {
    const S = U.S;
    const list = E.jobListings(S);
    const held = list.filter(j => j.held), open = list.filter(j => !j.held);
    const payText = d => `${U.money(d.pay)}/shift${d.tips ? ` + tips (better with ${D.stats.find(s => s.id === d.tips.stat).name})` : ''}${d.holidays === 'paid' ? ' · paid holidays' : d.holidays === 'closed' ? ' · closed holidays' : ''}`;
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
          <div class="ln"><b>Shifts:</b> ${esc(j.shiftText)}</div><div class="ln"><b>Pay:</b> ${payText(d)}${h.raise ? ` (+${U.money(h.raise)} raise)` : ''}</div>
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
    body.querySelectorAll('[data-apply]').forEach(b => b.onclick = () => { phone.msg = E.applyJob(S, b.dataset.apply) || 'Applied! Pick "Job interview" on a weekday Morning or Afternoon.'; U.save(); drawPhone(); });
    body.querySelectorAll('[data-quit]').forEach(b => b.onclick = () => U.ask(`Quit ${E.JOBS[b.dataset.quit].employer}? You'll lose the shifts and any promotion.`, 'QUIT', () => { E.quitJob(S, b.dataset.quit); phone.msg = 'You quit.'; U.save(); drawPhone(); }));
    body.querySelectorAll('[data-off]').forEach(b => b.onclick = () => { const v = +U.$('#off-' + b.dataset.off).value; phone.msg = E.requestDayOff(S, b.dataset.off, v) || `Day off approved: ${E.dayLabel(v)}.`; U.save(); drawPhone(); });
  }

  function dayMarkers(d) {
    const S = U.S;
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
    const S = U.S;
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
    U.$('#cprev').onclick = () => { phone.month = Math.max(0, phone.month - 1); drawPhone(); };
    U.$('#cnext').onclick = () => { phone.month = Math.min(months.length - 1, phone.month + 1); drawPhone(); };
    body.querySelectorAll('.d[data-d]').forEach(el => el.onclick = () => { phone.pick = +el.dataset.d; drawPhone(); });
  }

  function tabPlan(body) {
    const S = U.S;
    let grid = '<div class="h"></div>' + E.SLOTS.map(sl => `<div class="h">${E.SLOT_NAME[sl].toUpperCase()}</div>`).join('');
    for (let d = S.day; d < Math.min(E.DAYS.length, S.day + 7); d++) {
      grid += `<div class="dl ${d === S.day ? 'today' : ''}">${E.dayLabel(d)}${E.DAYS[d].events.length ? `<br><span class="c-event">★</span>` : ''}</div>`;
      E.SLOTS.forEach((sl, si) => {
        const done = d === S.day && si < S.slot;
        const items = done ? [{ t: '✓ ' + (S.today[sl] ? S.today[sl].label : ''), c: 'done' }] : E.slotPlan(S, d, sl).filter(x => x.c !== 'event');
        grid += `<div class="c">${items.map(x => `<span class="c-${x.c}">${esc(x.t)}</span>`).join('')}</div>`;
      });
    }
    body.innerHTML = `<h4>THE WEEK AHEAD</h4><div class="legend"><span class="c-shift">SHIFT</span><span class="c-invite">INVITE</span><span class="c-moment">MOMENT / DATE</span><span class="c-person">WHERE PEOPLE ARE</span></div><div class="plan">${grid}</div>
      <p style="font-size:12px;color:var(--dim)">People only show up here once you've met them. They're at these places at these times. Invites need them to be free.</p>`;
  }

  function tabStats(body) {
    const S = U.S;
    const raisers = id => D.activities.filter(a => a.gains && a.gains[id]).sort((a, b) => b.gains[id] - a.gains[id]).slice(0, 5).map(a => a.name);
    body.innerHTML = `<h4>SOCIAL STATS</h4>` + E.STAT_IDS.map(id => {
      const st = E.statInfo(S, id);
      return `<div class="statrow"><div class="hd">${st.name.toUpperCase()} <span>RANK ${st.rank} · ${st.title.toUpperCase()}</span></div><div class="bar"><i style="width:${Math.round(st.progress * 100)}%"></i></div>
        <div class="how">${st.next === null ? 'Maxed out.' : `${st.pts} / ${st.next} to ${D.stats.find(s => s.id === id).ranks[st.rank]}`} · Raised by: ${raisers(id).join(', ')}</div></div>`;
    }).join('') + `<h4>BONUS DAYS</h4>${D.config.bonusRules.map(r => `<div class="chip bonus" style="display:inline-block;margin:2px">${esc(r.label)}</div>`).join('')}`;
  }

  function tabPeople(body) {
    const S = U.S;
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
        ${p.hates ? `<div class="meta"><b>Not into:</b> ${esc(p.hates.join(', '))}</div>` : ''}${romanceLine(p.id)}</div>`;
    }).join('');
  }


  // ── Romance ────────────────────────────────────────────
  function romanceLine(pid) {
    const S = U.S, def = E.PEOPLE[pid], p = S.people[pid], r = S.romance;
    if (!def.romanceable) return '';
    if (r.partner === pid) return '<div class="meta love">♥ Dating</div>';
    if (r.exes.includes(pid)) return '<div class="meta dim">💔 Your ex</div>';
    if (p.rank < 3) return '';
    return E.interested(S, pid) ? '<div class="meta love">💗 Might be into you</div>' : '<div class="meta dim">Just friends, by the look of it</div>';
  }
  function tabLove(body) {
    const S = U.S;
    const ro = E.romanceSummary(S);
    let h = '';
    if (phone.msg) h += `<div class="jcard"><span class="msg">${esc(phone.msg)}</span></div>`;
    if (ro.partner) {
      const def = E.PEOPLE[ro.partner];
      const ms = { first: 'First date', kiss: 'First kiss', night: 'A night together' };
      const pl = ro.planned;
      const opts = pl ? [] : E.dateOptions(S, def.id);
      h += `<h4>YOU'RE WITH</h4><div class="pcard partnercard" style="--pc:${def.color}"><div class="hd"><span class="nm">♥ ${esc(def.name)}</span><span class="ti">${esc(def.title)}</span></div>
        <div class="meta"><b>Closeness:</b> ${ro.closeness}/100 ${ro.closeness < 35 ? '<span class="bad">· on thin ice</span>' : ro.closeness >= 75 ? '· solid' : ''}</div>
        <div class="bar love"><i style="width:${ro.closeness}%"></i></div>
        <div class="meta"><b>Together since</b> ${E.dayLabel(ro.since)} · ${ro.dates} date${ro.dates === 1 ? '' : 's'}${ro.daysApart > 6 ? ` · <span class="bad">${ro.daysApart} days since you saw them</span>` : ''}</div>
        ${ro.milestones.length ? `<div class="meta"><b>Milestones:</b> ${ro.milestones.map(m => ms[m]).join(' · ')}</div>` : ''}
        ${ro.caught ? `<div class="meta bad">They caught you once. Twice and it's over.</div>` : ''}
        ${pl ? `<div class="meta"><b>Next date:</b> ${E.dayLabel(pl.day)} · ${E.SLOT_NAME[pl.slot]} · ${esc(E.DATES[pl.spot].name)} at ${esc(E.LOCS[E.DATES[pl.spot].loc].name)}</div>` : ''}
        <div class="acts">${pl ? '<button data-cancel="1">CANCEL DATE</button>' : opts.length ? `<select id="dsel">${opts.map((o, i) => `<option value="${i}">${esc(o.label)}${o.loved ? ' ♥' : ''}</option>`).join('')}</select><button class="go" data-plan="${def.id}">ASK OUT</button>` : '<span class="msg">No date spots open this week.</span>'}
          <button data-break="1">BREAK UP</button></div></div>`;
      body._opts = opts;
    } else {
      h += `<h4>SINGLE</h4><p style="font-size:13px;color:var(--dim)">Get close to someone (Rank 9) and their story will give you a chance to say how you feel. You can also tell them here, any time after. Choices marked 💗 are flirting.</p>`;
    }
    const others = ro.people.filter(p => p.met && !p.partner);
    if (others.length) {
      h += `<h4>${ro.partner ? 'EVERYONE ELSE' : 'PEOPLE'}</h4>` + others.map(p => {
        const def = E.PEOPLE[p.id];
        const status = p.ex ? '💔 Your ex. That door\'s closed this year.' : p.rank < 3 ? 'You don\'t know them well enough yet.' : !p.interested ? 'Not into you that way. A good friend, though.' : p.rank < 9 ? `💗 Might be into you. (Rank ${p.rank}/9${p.flirts ? ` · flirted ${p.flirts}×` : ''})` : '💗 Into you. It\'s obvious.';
        const acts = p.canConfess ? `<button class="go" data-confess="${p.id}">TELL ${esc(def.short.toUpperCase())} HOW YOU FEEL</button>` : '';
        const cheat = p.canSecretDate && !ro.planned ? (() => { const o = E.dateOptions(S, p.id); body['_c' + p.id] = o; return o.length ? `<select id="csel-${p.id}">${o.map((x, i) => `<option value="${i}">${esc(x.label)}</option>`).join('')}</select><button class="danger" data-secret="${p.id}">ASK OUT ANYWAY</button>` : ''; })() : '';
        return `<div class="pcard" style="--pc:${def.color}"><div class="hd"><span class="nm">${esc(def.short)}</span><span class="ti">RANK ${p.rank}</span></div><div class="meta">${status}</div>
          ${cheat ? `<div class="meta bad">You're seeing ${esc(E.PEOPLE[ro.partner].short)}. If they find out, it's on you.</div>` : ''}${acts || cheat ? `<div class="acts">${acts}${cheat}</div>` : ''}</div>`;
      }).join('');
    }
    if (S.romance.history.length) h += `<h4>HISTORY</h4>` + S.romance.history.map(x => `<div class="rline"><span style="color:${E.PEOPLE[x.pid].color}">${esc(E.PEOPLE[x.pid].short)}</span><b>${E.dayLabel(x.from)} – ${x.to === null ? 'now' : E.dayLabel(x.to)}</b></div>`).join('');
    body.innerHTML = h;
    body.querySelectorAll('[data-plan]').forEach(b => b.onclick = () => {
      const o = body._opts[+U.$('#dsel').value];
      phone.msg = E.planDate(S, b.dataset.plan, o.spot, o.day, o.slot) || `Date set: ${o.label}. Show up at ${E.LOCS[o.loc].name} on the map.`;
      U.save(); drawPhone();
    });
    body.querySelectorAll('[data-secret]').forEach(b => b.onclick = () => {
      const pid = b.dataset.secret, o = body['_c' + pid][+U.$('#csel-' + pid).value];
      U.ask(`Go on a date with ${E.PEOPLE[pid].short} behind ${E.PEOPLE[S.romance.partner].short}'s back? You might get caught.`, 'DO IT', () => {
        phone.msg = E.planDate(S, pid, o.spot, o.day, o.slot) || `Secret date set: ${o.label}.`;
        U.save(); drawPhone();
      });
    });
    body.querySelectorAll('[data-cancel]').forEach(b => b.onclick = () => U.ask('Cancel the date? They won\'t love it.', 'CANCEL IT', () => { E.cancelDate(S); phone.msg = 'Date cancelled.'; U.save(); drawPhone(); }));
    body.querySelectorAll('[data-break]').forEach(b => b.onclick = () => U.ask(`Break up with ${E.PEOPLE[S.romance.partner].short}? This can't be undone this year.`, 'BREAK UP', () => {
      const sc = E.breakUp(S);
      U.save();
      closePhone(() => U.playLines(sc.lines, { pid: sc.pid, banner: sc.banner, mood: sc.mood, bg: U.view.loc || 'home' }, () => U.renderGame()));
    }));
    body.querySelectorAll('[data-confess]').forEach(b => b.onclick = () => {
      const sc = E.confess(S, b.dataset.confess);
      if (!sc) return;
      U.save();
      const def = E.PEOPLE[sc.pid];
      closePhone(() => U.playLines(sc.lines, { pid: sc.pid, banner: sc.banner, mood: null, bg: U.view.loc || 'home' }, () => U.rankBanner(def, S.people[sc.pid].rank, true, () => U.renderGame())));
    });
  }
})();
