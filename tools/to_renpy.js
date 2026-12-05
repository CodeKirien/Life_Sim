// One-time converter from the old HTML/JS version to Ren'Py.
// Reads the JS content files and writes:
//   game/lifesim/data/*.py     everything that isn't dialogue (schedules, costs, gains, likes, romance rules, ...)
//   game/story/*.rpy           every scene, hangout, date and romance beat as Ren'Py labels
//   game/characters.rpy        a Character per person
// After it has run, the files it wrote are the source. Kept in the repo as a record of how the port was done.
// Running it again OVERWRITES those files and any edits made to them since.
// Usage: the old version is commit 743240e. Check it out next to this one, then point the converter at it:
//   git worktree add ../life-sim-html 743240e
//   node tools/to_renpy.js ../life-sim-html
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const src = path.resolve(process.argv[2] || '.');
const out = path.join(__dirname, '..', 'game');
const html = fs.readFileSync(path.join(src, 'index.html'), 'utf8');
const scripts = [...html.matchAll(/<script src="([^"]+)"><\/script>/g)].map(m => m[1]).filter(s => s.startsWith('js/data/'));
const ctx = { console, Math, Date, JSON, Object, Array, String, Number, Error };
ctx.window = ctx;
vm.createContext(ctx);
scripts.forEach(s => vm.runInContext(fs.readFileSync(path.join(src, s), 'utf8'), ctx, { filename: s }));
const D = ctx.LS.data;
const PEOPLE = Object.fromEntries(D.people.map(p => [p.id, p]));
const write = (rel, text) => { const f = path.join(out, rel); fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, text); console.log('wrote', rel); };

// ── Python literals ──────────────────────────────────────
function py(v, ind = '') {
  if (v === null || v === undefined) return 'None';
  if (v === true) return 'True';
  if (v === false) return 'False';
  if (typeof v === 'number') return String(v);
  if (typeof v === 'string') return pyStr(v);
  const inner = ind + '    ';
  if (Array.isArray(v)) {
    const one = '[' + v.map(x => py(x, '')).join(', ') + ']';
    if (one.length + ind.length < 110 && !one.includes('\n')) return one;
    return '[\n' + v.map(x => inner + py(x, inner)).join(',\n') + ',\n' + ind + ']';
  }
  const keys = Object.keys(v);
  const one = '{' + keys.map(k => pyStr(k) + ': ' + py(v[k], '')).join(', ') + '}';
  if (one.length + ind.length < 110 && !one.includes('\n')) return one;
  return '{\n' + keys.map(k => inner + pyStr(k) + ': ' + py(v[k], inner)).join(',\n') + ',\n' + ind + '}';
}
function pyStr(s) {
  return "'" + String(s).replace(/\\/g, '\\\\').replace(/'/g, "\\'").replace(/\n/g, '\\n') + "'";
}
const clone = x => JSON.parse(JSON.stringify(x));

// ── Data (dialogue stripped out) ─────────────────────────
const choiceData = c => (c ? { options: c.options.map(o => (o.flirt ? { score: o.score, flirt: true } : { score: o.score })) } : null);
function personData(def) {
  const p = clone(def);
  p.scenes = {};
  Object.keys(def.scenes).forEach(r => {
    const sc = def.scenes[r];
    p.scenes[String(r)] = Object.assign({ title: sc.title }, sc.loc ? { loc: sc.loc } : {}, sc.choice ? { choice: choiceData(sc.choice) } : {});
  });
  if (def.gates) p.gates = Object.fromEntries(Object.entries(def.gates).map(([k, v]) => [String(k), v]));
  p.hangouts = def.hangouts.map(h => ({ min: h.min }));
  p.moments = (def.moments || []).map(m => { const c = clone(m); delete c.lines; return c; });
  if (def.romance) {
    const ro = def.romance, r = clone(ro);
    r.confess = { warm: !!ro.confess.warm };
    r.scene10 = { title: ro.scene10.title, choice: choiceData(ro.scene10.choice) };
    ['confessLater', 'first', 'kiss', 'night', 'jealous', 'breakup', 'dumped', 'secretDate', 'dateLoveLine', 'dateHateLine'].forEach(k => { if (ro[k]) r[k] = true; });
    r.dateLines = Object.fromEntries(Object.keys(ro.dateLines || {}).map(k => [k, true]));
    r.dateGeneric = (ro.dateGeneric || []).length;
    p.romance = r;
  }
  return p;
}
function dateData(d) {
  const c = clone(d);
  delete c.lines;
  c.choice = choiceData(d.choice);
  return c;
}

const header = what => `# ${what}\n# Converted from the HTML version by tools/to_renpy.js. Edit freely: this file is the source now.\n# Dialogue for these lives in game/story/*.rpy.\n\n`;
write('lifesim/data/config.py', header('Numbers: money, thresholds, bonuses and the romance rules.') + 'CONFIG = ' + py(D.config) + '\n');
write('lifesim/data/calendar.py', header('The year: start date, holidays, seasons and weather odds.') + 'CALENDAR = ' + py(D.calendar) + '\n');
write('lifesim/data/stats.py', header('The five stats and their rank titles.') + 'STATS = ' + py(D.stats) + '\n');
write('lifesim/data/jobs.py', header('Jobs: shifts, pay, promotion.') + 'JOBS = ' + py(D.jobs) + '\n');
write('lifesim/data/activities.py', header('Things to do. `text` is a line of narration picked at random afterwards.') + 'ACTIVITIES = ' + py(D.activities) + '\n');
write('lifesim/data/events.py', header('Holiday events.') + 'EVENTS = ' + py(D.events) + '\n');
write('lifesim/data/texts.py', header('Phone texts and short narration lines. {name} is the player.') + 'TEXTS = ' + py(D.texts) + '\n');
write('lifesim/data/locations.py', header('The map: places, positions (percent of the map), palettes, and the place labels each one covers.') + 'LOCATIONS = ' + py(D.locations) + '\n');
write('lifesim/data/dates.py', header('Date spots. Their dialogue is in game/story/dates.rpy (label date_<id>).') + 'DATES = ' + py(D.dates.map(dateData)) + '\n');
D.people.forEach(def => write(`lifesim/data/people/${def.id}.py`, header(`${def.name}. Dialogue: game/story/${def.id}.rpy.`) + 'PERSON = ' + py(personData(def)) + '\n'));
write('lifesim/data/people/__init__.py', '');
const order = D.people.map(p => p.id);
write('lifesim/data/__init__.py', `# All the game's data, gathered in one place for the engine.
from lifesim.data.config import CONFIG as config
from lifesim.data.calendar import CALENDAR as calendar
from lifesim.data.stats import STATS as stats
from lifesim.data.jobs import JOBS as jobs
from lifesim.data.activities import ACTIVITIES as activities
from lifesim.data.events import EVENTS as events
from lifesim.data.texts import TEXTS as texts
from lifesim.data.locations import LOCATIONS as locations
from lifesim.data.dates import DATES as dates
from lifesim.data.people import ${order.join(', ')}

# The order here is the order people appear in on the phone and in the review.
people = [${order.map(id => `${id}.PERSON`).join(', ')}]
`);

// ── Ren'Py script ────────────────────────────────────────
const EXPR = ['neutral', 'happy', 'sad', 'angry', 'surprised', 'blush'];
const speakerOf = sp => {
  const [name, expr] = String(sp || '').split(':');
  const def = name && D.people.find(d => d.short === name || d.name === name);
  return { name, expr: expr || null, pid: def ? def.id : null };
};
// Text for a Ren'Py string: escape quotes and Ren'Py's [interpolation] and {tags}; placeholders become variables.
function text(t, subs) {
  let s = String(t).replace(/\\/g, '\\\\').replace(/"/g, '\\"').replace(/\[/g, '[[');
  s = s.replace(/\{(\w+)\}|\{|\}/g, (m, k) => {
    if (!k) return m + m;
    if (subs && k in subs) return subs[k];
    if (k === 'name') return '[player_name]';
    if (k === 'p') return '[p_name]';
    if (k === 'other') return '[other_name]';
    return '{{' + k + '}}';
  });
  return s;
}
const POS = { 1: ['ls_c'], 2: ['ls_l', 'ls_r'], 3: ['ls_l', 'ls_c', 'ls_r'] };
const FIXED = { left: 'ls_l', center: 'ls_c', right: 'ls_r' };

// Writes the lines of one block. The stage starts with `main` (if any) at center, its expression unknown.
// At the end, anyone else who came on is sent off again, so every label leaves the stage as it found it.
function block(lines, opts) {
  const o = [];
  const ind = opts.ind || '    ';
  const main = opts.main || null;
  const subs = opts.subs || {};
  const stage = main ? [main] : [];
  const fixed = {};
  const expr = {};
  const placed = {};
  if (main) placed[main] = 'ls_c';
  const relayout = shown => {
    const pos = POS[stage.length] || POS[3];
    stage.forEach((id, i) => {
      const want = fixed[id] || pos[i] || 'ls_c';
      if (placed[id] !== want || shown === id) {
        o.push(`${ind}show ${id}${shown === id ? ' ' + expr[id] : ''} at ${want}`);
        placed[id] = want;
      }
    });
  };
  const enter = (pid, pos, ex) => {
    if (stage.includes(pid)) {
      if (ex && expr[pid] !== ex) { expr[pid] = ex; o.push(`${ind}show ${pid} ${ex}`); }
      return;
    }
    if (stage.length >= 3) exit(stage.find(id => id !== main));
    stage.push(pid);
    if (pos) fixed[pid] = FIXED[pos];
    expr[pid] = ex || 'neutral';
    relayout(pid);
    o.push(`${ind}with dissolve`);
  };
  const exit = pid => {
    const i = stage.indexOf(pid);
    if (i < 0) return;
    stage.splice(i, 1);
    delete placed[pid]; delete fixed[pid]; delete expr[pid];
    o.push(`${ind}hide ${pid}`);
    relayout(null);
    o.push(`${ind}with dissolve`);
  };
  (lines || []).forEach(l => {
    const sp = l[0];
    if (typeof sp === 'string' && sp[0] === '@') {
      const [cmd, a, b, c] = l;
      if (cmd === '@bg') o.push(`${ind}$ ls_bg(${py(a)}${b ? ', ' + py(b) : ''})`);
      else if (cmd === '@enter') enter(a, b, c);
      else if (cmd === '@exit') exit(a);
      else if (cmd === '@cg') o.push(`${ind}$ ls_cg(${py(a)})`);
      else if (cmd === '@cgoff') o.push(`${ind}$ ls_cg(None)`);
      else if (cmd === '@fade') o.push(`${ind}with Fade(0.8, 0.6, 0.8)`);
      return;
    }
    const p = speakerOf(sp);
    const t = text(l[1], subs);
    if (!p.name) { o.push(`${ind}"${t}"`); return; }
    if (p.name === 'You') { o.push(`${ind}mc "${t}"`); return; }
    if (!p.pid) { o.push(`${ind}"${text(p.name)}" "${t}"`); return; }
    const want = p.expr || (p.pid === main && opts.mood) || 'neutral';
    if (!stage.includes(p.pid)) { enter(p.pid, null, want); o.push(`${ind}${p.pid} "${t}"`); return; }
    if (expr[p.pid] !== want) { expr[p.pid] = want; o.push(`${ind}${p.pid} ${want} "${t}"`); return; }
    o.push(`${ind}${p.pid} "${t}"`);
  });
  // Leave the stage as we found it: only `main`, at center.
  const extras = stage.filter(id => id !== main);
  if (extras.length) {
    extras.forEach(id => o.push(`${ind}hide ${id}`));
    if (main && placed[main] !== 'ls_c') o.push(`${ind}show ${main} at ls_c`);
    o.push(`${ind}with dissolve`);
  }
  return o;
}
const MOOD = { great: 'happy', bad: 'sad' };
// A menu. Each option calls ls_resolve(<id>) as soon as it's picked, then plays its reply.
// show(i, o) returns an `if` condition for the option, or ''.
function menu(choice, opts, show) {
  const o = [`    menu:`];
  if (choice.prompt) o.push(`        "${text(choice.prompt, opts.subs)}"`);
  choice.options.forEach((opt, i) => {
    const id = opt.confess ? '"confess"' : i;
    const flirt = opt.flirt && !/^💗/.test(opt.text) ? '💗 ' : '';
    const cond = show ? show(i, opt) : '';
    o.push(`        "${flirt}${text(opt.text, opts.subs)}"${cond ? ' if ' + cond : ''}:`);
    o.push(`            $ ls_resolve(${id})`);
    const body = block(opt.reply, Object.assign({}, opts, { ind: '            ', mood: MOOD[opt.score] || null }));
    o.push(...body);
  });
  return o;
}
const label = (name, body, comment) => (comment ? `# ${comment}\n` : '') + `label ${name}:\n` + (body.length ? body.join('\n') : '    pass') + '\n    return\n';

const NOTE = `# Converted from the HTML version by tools/to_renpy.js. Edit freely: this file is the source now.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Each label leaves the stage as it found it. Options call ls_resolve(...) the moment they're picked;
# the number is the option's position in the person's data file (game/lifesim/data/people/), so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.
`;
D.people.forEach(def => {
  const pid = def.id, short = def.short, subs = { p: short };
  const parts = [`# ${def.name}: ${def.title}.\n` + NOTE];
  const base = { main: pid, subs };
  for (let r = 1; r <= 10; r++) {
    const sc = def.scenes[r];
    const body = block(sc.lines, base);
    if (sc.choice) body.push(...menu(sc.choice, base, (i, o) => (o.flirt ? `ls_show(${i})` : '')));
    if (r === 9 && def.romance) {
      // The confession: a fourth option, only when they're into you and you're single.
      const cf = def.romance.confess;
      const at = body.lastIndexOf('    menu:');
      const conf = [`        "${text(cf.text, subs)}" if ls_show("confess"):`, `            $ ls_resolve("confess")`, ...block(cf.reply, Object.assign({}, base, { ind: '            ', mood: 'happy' }))];
      if (at < 0) throw new Error(pid + ': Rank 9 has no menu for the confession');
      body.push(...conf);
    }
    parts.push(label(`${pid}_rank${r}`, body, `Rank ${r}: ${sc.title}`));
  }
  def.hangouts.forEach((h, i) => parts.push(label(`${pid}_hangout${i + 1}`, block(h.lines, base), `Hangout, from Rank ${h.min}`)));
  (def.moments || []).forEach(m => parts.push(label(`${pid}_moment_${m.id}`, block(m.lines, base), `Moment: ${m.name} (${m.date}, ${m.slot})`)));
  const ro = def.romance;
  if (ro) {
    parts.push('\n# ── Romance ─────────────────────────────────────────\n');
    const sc = ro.scene10;
    const body = block(sc.lines, base);
    if (sc.choice) body.push(...menu(sc.choice, base, (i, o) => (o.flirt ? `ls_show(${i})` : '')));
    parts.push(label(`${pid}_rank10_romance`, body, `Rank 10, if you're dating: ${sc.title}`));
    if (ro.confess.warm) parts.push(label(`${pid}_confess_warm`, block(ro.confess.warm, Object.assign({}, base, { mood: 'happy' })), 'After the confession, if you flirted at least twice before'));
    const later = ro.confessLater || [['', `You ask ${short} to meet you. Your heart is going hard enough to hear.`], ['You', 'I have to tell you something, and I need you to let me finish.']];
    parts.push(label(`${pid}_confess_phone`, block(later.concat([['You', ro.confess.text.replace(/^💗\s*/, '')]], ro.confess.reply), Object.assign({}, base, { mood: 'blush' })), 'Confessing from the phone, after Rank 9'));
    [['first', 'Milestone: the first date', 'happy'], ['kiss', 'Milestone: the first kiss', 'blush'], ['night', 'Milestone: a night together (fades to black)', 'blush'],
      ['jealous', 'Caught: they found out about [other_name]', 'angry'], ['breakup', 'They end it', 'sad'], ['dumped', 'You end it', 'sad'], ['secretDate', 'Before a secret date', null]].forEach(([k, c, mood]) => {
      if (ro[k]) parts.push(label(`${pid}_${k === 'secretDate' ? 'secret' : k}`, block(ro[k], Object.assign({}, base, { mood })), c));
    });
    if (ro.dateLoveLine) parts.push(label(`${pid}_date_love`, block([ro.dateLoveLine], Object.assign({}, base, { mood: 'happy' })), `A date spot ${short} loves`));
    if (ro.dateHateLine) parts.push(label(`${pid}_date_hate`, block([ro.dateHateLine], Object.assign({}, base, { mood: 'sad' })), `A date spot ${short} hates`));
    Object.keys(ro.dateLines || {}).forEach(k => parts.push(label(`${pid}_date_${k}`, block(ro.dateLines[k], base), `${short}'s lines on the ${k} date`)));
    (ro.dateGeneric || []).forEach((g, i) => parts.push(label(`${pid}_date_generic${i + 1}`, block(g, base), `${short}'s lines on any other date`)));
  }
  write(`story/${def.id}.rpy`, parts.join('\n'));
});

// Shared date scenes. The partner is already on stage; their own lines play from ls_date_person.
const dparts = ['# Date scenes, shared by everyone. [p_name] is who you\'re with.\n' + NOTE];
D.dates.forEach(d => {
  const body = block(d.lines, {});
  body.push('    call ls_date_person');
  body.push(...menu(d.choice, {}, null));
  dparts.push(label(`date_${d.id}`, body, `${d.name} (${d.loc})`));
});
write('story/dates.rpy', dparts.join('\n'));

const sparts = ['# Story beats that aren\'t about one person.\n' + NOTE];
Object.keys(D.story).forEach(k => sparts.push(label(`story_${k}`, block(D.story[k], {}), k)));
write('story/shared.rpy', sparts.join('\n'));

// Characters
const ch = [`# Who speaks. Each person's sprite images are "<id> <expression>" (see images.rpy).
# Converted from the HTML version by tools/to_renpy.js. Edit freely.

define mc = Character("[player_name]", color="#3ef0c0")
`];
D.people.forEach(def => ch.push(`define ${def.id} = Character("${def.short}", image="${def.id}", color="${def.color}")`));
write('characters.rpy', ch.join('\n') + '\n');
