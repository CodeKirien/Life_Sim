// The end of the year: the closing scene and the year in review.
(function () {
  const LS = window.LS, E = LS.engine, D = LS.data, U = LS.ui;
  const esc = U.esc;
  // ── The end ────────────────────────────────────────────
  U.endGame = function endGame() {
    const S = U.S;
    U.setScreenKeys(null);
    U.save();
    U.app.innerHTML = '';
    U.playLines(S.ended === 'evicted' ? D.story.evicted : D.story.finale, { bg: S.ended === 'evicted' ? 'river' : 'rooftop', tod: 'night', banner: { k: S.ended === 'evicted' ? 'THE END' : 'DAY 365', n: S.ended === 'evicted' ? 'EVICTED' : 'MARCH 31', tt: '' } }, () => U.reviewScreen());
  };

  U.reviewScreen = function reviewScreen() {
    const S = U.S;
    document.body.className = '';
    const r = E.review(S);
    const k = r.kinds;
    const totalSlots = Object.values(k).reduce((a, b) => a + b, 0) || 1;
    const kindRows = [['Work', k.work], ['Stats', k.stat], ['People', k.social], ['Side money', k.money], ['Phone', k.scroll], ['Errands', k.other], ['Overslept', k.lost]];
    U.app.innerHTML = `<div class="review">
      <h1>${esc(r.name.toUpperCase())}'S YEAR</h1>
      <div class="verdict">${esc(r.verdict)}${r.endings.length ? '<br><br>' + r.endings.map(esc).join('<br>') : ''}</div>
      <div class="rgrid">
        <div class="rbox"><h3>MONEY</h3><div class="bignum">${U.money(r.cash)}</div><div style="color:var(--dim);font-weight:800;letter-spacing:2px;font-size:12px;margin-bottom:10px">IN THE BANK AT THE END</div>
          <div class="rline">Earned <b>${U.money(r.earned)}</b></div>${Object.entries(r.spentBy).map(([c, v]) => `<div class="rline">Spent on ${esc(c)} <b>${U.money(v)}</b></div>`).join('')}
          <div class="rline">Shifts worked <b>${r.shifts}</b></div><div class="rline">Jobs held <b>${esc(r.jobsHeld.join(', ') || 'none')}</b></div>${r.fired.length ? `<div class="rline">Fired from <b>${esc(r.fired.join(', '))}</b></div>` : ''}</div>
        <div class="rbox"><h3>WHO YOU BECAME</h3>${r.stats.map(s => `<div class="st"><span>${s.name.toUpperCase()}</span><span class="pips">${[1, 2, 3, 4, 5].map(i => `<i class="${i <= s.rank ? 'on' : ''}"></i>`).join('')}</span><span class="r">${s.title}</span></div>`).join('')}</div>
        <div class="rbox"><h3>THE PEOPLE</h3>${r.people.length ? r.people.map(p => `<div class="rline"><span style="color:${p.color};font-weight:800">${esc(p.name)}</span><b>Rank ${p.rank}${p.rank >= 10 ? ' ♥' : ''}</b></div>`).join('') : '<p>You never really met anyone.</p>'}
          ${r.best ? `<p style="margin-top:12px">Closest to you: <b style="color:${r.best.color}">${esc(r.best.name)}</b>, ${esc(r.best.title.toLowerCase())}.</p>` : ''}
          ${r.gifts ? `<div class="rline">Gifts given <b>${r.gifts}</b></div>` : ''}</div>
        <div class="rbox"><h3>WHERE THE TIME WENT</h3>${kindRows.map(([n, v]) => `<div class="hbar"><span>${n}</span><span class="b"><i style="width:${Math.round(v / totalSlots * 100)}%"></i></span><span>${v}</span></div>`).join('')}
          ${r.tempted ? `<p>The phone ate <b>${r.tempted}</b> slots you meant to spend on something else.</p>` : ''}
          <h3 style="margin-top:14px">MOST DONE</h3>${r.topActivities.map(([n, c]) => `<div class="rline">${esc(n)} <b>×${c}</b></div>`).join('') || '<p>Nothing much.</p>'}</div>
        <div class="rbox"><h3>LOVE</h3>${r.romance.partner ? `<p><b style="color:${r.romance.partner.color};font-size:22px">♥ ${esc(r.romance.partner.name)}</b></p><div class="rline">Days together <b>${r.romance.partner.days}</b></div><div class="rline">Dates <b>${r.romance.partner.dates}</b></div><div class="rline">Closeness <b>${r.romance.partner.closeness}/100</b></div>` : ''}
          <p>${esc(r.romance.line)}</p>${r.romance.history.filter(h => h.ended).map(h => `<div class="rline" style="color:var(--dim)"><span>💔 <span style="color:${h.color}">${esc(h.name)}</span></span> <b>${h.days} days · ${h.ended === 'you' ? 'you ended it' : 'they ended it'}</b></div>`).join('')}</div>
        <div class="rbox"><h3>MOMENTS</h3><div class="rline">Holidays and events <b>${r.events.length}</b></div>
          ${r.moments.map(m => `<div class="rline">★ ${esc(m.name)} <b>${E.dayLabel(m.day)}</b></div>`).join('')}
          ${r.missed.map(m => `<div class="rline" style="color:var(--dim)">✗ Missed: ${esc(m.name)} <b>${E.dayLabel(m.day)}</b></div>`).join('')}</div>
      </div>
      <div style="display:flex;gap:10px;margin-top:30px"><button class="btn primary" id="again"><span>NEW YEAR</span></button><button class="btn" id="title"><span>TITLE</span></button></div></div>`;
    U.$('#again').onclick = () => U.nameScreen();
    U.$('#title').onclick = () => U.titleScreen();
  };

})();
