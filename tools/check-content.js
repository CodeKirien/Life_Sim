// Checks the content files: every scene speaker, expression and stage direction points at something real,
// every place is on the map, and every love interest has the romance pieces the engine needs.
// Usage: node tools/check-content.js   (exits with code 1 if anything is wrong)
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const scripts = [...html.matchAll(/<script src="([^"]+)"><\/script>/g)].map(m => m[1]).filter(src => !src.includes('/ui/'));
const ctx = { console, Math, Date, JSON, Object, Array, String, Number, Error };
ctx.window = ctx;
vm.createContext(ctx);
scripts.forEach(src => vm.runInContext(fs.readFileSync(path.join(root, src), 'utf8'), ctx, { filename: src }));
const LS = ctx.LS, D = LS.data, E = LS.engine;

const errors = [], warnings = [];
const err = (where, msg) => errors.push(`${where}: ${msg}`);
const warn = (where, msg) => warnings.push(`${where}: ${msg}`);
const EXPR = ['neutral', 'happy', 'sad', 'angry', 'surprised', 'blush'];
const DIRECTIONS = ['@bg', '@enter', '@exit', '@fade', '@cg', '@cgoff'];
const SLOTS = E.SLOTS;
const personByName = name => D.people.find(p => p.short === name || p.name === name);
const placeOk = (where, src) => {
  if (src.loc) { if (!E.LOCS[src.loc]) err(where, `unknown loc "${src.loc}"`); return; }
  const place = src.place || src.employer;
  if (!D.locations.some(l => l.places.includes(place))) warn(where, `place "${place}" isn't on the map (shows at Apartment 4B)`);
};

function checkLines(where, lines) {
  if (!Array.isArray(lines)) return err(where, 'lines is not a list');
  lines.forEach((l, i) => {
    const w = `${where} line ${i + 1}`;
    if (!Array.isArray(l) || typeof l[0] !== 'string') return err(w, 'not a [speaker, text] pair');
    const sp = l[0];
    if (sp[0] === '@') {
      if (!DIRECTIONS.includes(sp)) return err(w, `unknown stage direction ${sp}`);
      if (sp === '@bg' && !E.LOCS[l[1]]) err(w, `@bg: unknown location "${l[1]}"`);
      if ((sp === '@enter' || sp === '@exit') && !E.PEOPLE[l[1]]) err(w, `${sp}: unknown person "${l[1]}"`);
      if (sp === '@enter' && l[2] && !['left', 'center', 'right'].includes(l[2])) err(w, `@enter: bad position "${l[2]}"`);
      if (sp === '@enter' && l[3] && !EXPR.includes(l[3])) err(w, `@enter: unknown expression "${l[3]}"`);
      return;
    }
    if (typeof l[1] !== 'string' || !l[1].trim()) err(w, 'empty text');
    const [name, expr] = sp.split(':');
    if (expr !== undefined) {
      if (!EXPR.includes(expr)) err(w, `unknown expression "${expr}"`);
      if (!personByName(name)) err(w, `expression on "${name}", who has no sprite`);
    }
    if (/\{(?!name\b|p\b|other\b)\w+\}/.test(l[1])) err(w, `unknown placeholder in "${l[1].slice(0, 50)}"`);
  });
}
function checkChoice(where, choice, opts) {
  if (!choice) return;
  if (!choice.options || !choice.options.length) return err(where, 'choice with no options');
  choice.options.forEach((o, i) => {
    const w = `${where} option ${i + 1}`;
    if (!o.text) err(w, 'no text');
    if (!(o.score in D.config.choicePoints)) err(w, `bad score "${o.score}"`);
    checkLines(w + ' reply', o.reply || []);
    if (o.flirt && opts && !opts.romanceable) err(w, 'flirt option for someone who is not romanceable');
  });
}

// People
const ids = new Set();
D.people.forEach(def => {
  const w = def.id;
  if (ids.has(def.id)) err(w, 'duplicate id');
  ids.add(def.id);
  ['name', 'short', 'title', 'color', 'bio', 'birthday', 'gateStat', 'meetTeaser', 'readyText', 'gatedText', 'stallText', 'birthdayText', 'ending'].forEach(k => { if (!def[k]) err(w, `missing ${k}`); });
  if (!E.STAT_IDS.includes(def.gateStat)) err(w, `unknown gateStat ${def.gateStat}`);
  ['loves', 'likes', 'hates'].forEach(k => (def[k] || []).forEach(a => { if (!E.ACTS[a]) err(w, `${k}: unknown activity "${a}"`); }));
  (def.spots || []).forEach((sp, i) => { placeOk(`${w} spot ${i + 1}`, sp); sp.slots.forEach(s => { if (!SLOTS.includes(s)) err(w, `spot slot ${s}`); }); });
  for (let r = 1; r <= 10; r++) {
    const sc = def.scenes[r];
    if (!sc) { err(w, `missing Rank ${r} scene`); continue; }
    checkLines(`${w} rank ${r}`, sc.lines);
    checkChoice(`${w} rank ${r}`, sc.choice, def);
  }
  (def.hangouts || []).forEach((h, i) => checkLines(`${w} hangout ${i + 1}`, h.lines));
  (def.moments || []).forEach(m => {
    checkLines(`${w} moment ${m.id}`, m.lines);
    placeOk(`${w} moment ${m.id}`, m);
    if (!E.DAYS.some(d => d.iso === m.date)) err(w, `moment ${m.id} date ${m.date} is outside the year`);
    if (!SLOTS.includes(m.slot)) err(w, `moment ${m.id} slot ${m.slot}`);
  });
  if (def.romanceable) {
    const ro = def.romance;
    if (!ro) return err(w, 'romanceable but no romance block');
    (def.interestedIn || []).forEach(g => { if (!E.GENDERS.includes(g)) err(w, `interestedIn: unknown gender ${g}`); });
    if (!(def.interestedIn || []).length) err(w, 'romanceable but interestedIn is empty');
    if (!ro.confess || !ro.confess.text || !ro.confess.reply) err(w, 'romance.confess needs text and reply');
    else { checkLines(`${w} confess`, ro.confess.reply); if (ro.confess.warm) checkLines(`${w} confess warm`, ro.confess.warm); }
    if (ro.confessLater) checkLines(`${w} confessLater`, ro.confessLater);
    if (!ro.scene10) err(w, 'romance.scene10 missing');
    else { checkLines(`${w} romance rank 10`, ro.scene10.lines); checkChoice(`${w} romance rank 10`, ro.scene10.choice, def); }
    ['ending', 'breakupText', 'missText', 'stoodUpText'].forEach(k => { if (!ro[k]) warn(w, `romance.${k} missing (a generic line is used)`); });
    ['jealous', 'breakup', 'dumped', 'first', 'kiss', 'night'].forEach(k => { if (!ro[k]) err(w, `romance.${k} missing`); else checkLines(`${w} romance.${k}`, ro[k]); });
    if (!ro.jealous.some(l => /\{other\}/.test(l[1] || ''))) warn(w, 'romance.jealous never names {other}');
    ['dateLoves', 'dateHates'].forEach(k => (ro[k] || []).forEach(d => { if (!E.DATES[d]) err(w, `romance.${k}: unknown date "${d}"`); }));
    Object.keys(ro.dateLines || {}).forEach(k => { if (!E.DATES[k]) err(w, `romance.dateLines: unknown date "${k}"`); checkLines(`${w} dateLines.${k}`, ro.dateLines[k]); });
    (ro.dateGeneric || []).forEach((g, i) => checkLines(`${w} dateGeneric ${i + 1}`, g));
    (ro.busy || []).forEach(b => b.slots.forEach(s => { if (!SLOTS.includes(s)) err(w, `busy slot ${s}`); }));
    const flirts = Object.values(def.scenes).reduce((n, sc) => n + (sc.choice ? sc.choice.options.filter(o => o.flirt).length : 0), 0);
    if (flirts < 2) warn(w, `only ${flirts} 💗 flirt options in their scenes`);
  }
});
// Everyone the player could be has at least four people who might be into them.
E.GENDERS.forEach(g => {
  const n = D.people.filter(p => p.romanceable && (p.interestedIn || []).includes(g)).length;
  if (n < 4) err('romance', `only ${n} love interests for a ${g} player`);
});

// Places on the map
D.activities.forEach(a => placeOk(`activity ${a.id}`, a));
D.events.forEach(e => placeOk(`event ${e.id}`, e));
D.jobs.forEach(j => { placeOk(`job ${j.id}`, j); if (j.coworker && !E.PEOPLE[j.coworker]) err(`job ${j.id}`, `unknown coworker ${j.coworker}`); });
const locIds = new Set();
D.locations.forEach(l => {
  if (locIds.has(l.id)) err(`location ${l.id}`, 'duplicate id');
  locIds.add(l.id);
  ['name', 'district', 'icon', 'blurb', 'scene'].forEach(k => { if (!l[k]) err(`location ${l.id}`, `missing ${k}`); });
  if (!(l.x >= 0 && l.x <= 100 && l.y >= 0 && l.y <= 100)) err(`location ${l.id}`, 'map position out of range');
});

// Dates
D.dates.forEach(d => {
  const w = `date ${d.id}`;
  if (!E.LOCS[d.loc]) err(w, `unknown loc ${d.loc}`);
  d.slots.forEach(s => { if (!SLOTS.includes(s)) err(w, `slot ${s}`); });
  if (d.on && !E.DAYS.some(day => day.events.some(e => e.name === d.on))) err(w, `holiday "${d.on}" isn't in the calendar`);
  checkLines(w, d.lines);
  checkChoice(w, d.choice);
});

warnings.forEach(w => console.log('warn  ' + w));
errors.forEach(e => console.log('ERROR ' + e));
const lines = D.people.reduce((n, p) => n + Object.values(p.scenes).reduce((a, sc) => a + sc.lines.length, 0), 0);
console.log(`\n${D.people.length} people, ${D.locations.length} locations, ${D.dates.length} date spots, ${lines} rank-scene lines checked.`);
console.log(errors.length ? `${errors.length} error(s).` : 'No errors.');
process.exit(errors.length ? 1 : 0);
