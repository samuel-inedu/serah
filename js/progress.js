// What the learner has done. It is saved in this browser only.
import { LESSONS, PROJECTS, KEY } from './page.js';

const fresh = {
  lvl: 'new',
  mode: 'read',
  ex: {},
  skip: {},
  say: {},
  days: {},
  last: null,
  seen: null,
  files: {},
  pad: 'name = input("Your name? ")\nprint("Hello,", name)',
  name: '',
  repo: '',
  hard: {},
  est: {},
  pace: '30',
};
const state = { ...fresh };
// Saved data can be old, half-written or edited by hand. Keep only what has the shape we expect.
const load = (o) => {
  if (!o || typeof o !== 'object') return;
  for (const k in fresh) {
    const a = fresh[k],
      b = o[k];
    if (b === undefined) continue;
    if (
      a === null
        ? b === null || typeof b === (k === 'last' ? 'object' : 'string')
        : b !== null && typeof a === typeof b && Array.isArray(a) === Array.isArray(b)
    )
      state[k] = b;
  }
  for (const d in state.days) if (!Array.isArray(state.days[d])) delete state.days[d];
  for (const e in state.ex) if (!state.ex[e] || typeof state.ex[e] !== 'object') delete state.ex[e];
};
let pause = null; // a save that is waiting for someone to stop typing
const save = () => {
  clearTimeout(pause);
  pause = null;
  let ok = true;
  try {
    localStorage.setItem(KEY, JSON.stringify(state));
  } catch (e) {
    ok = false;
  }
  document.getElementById('lost').hidden = ok;
};
// Typing calls this. Writing everything on every key is wasted work on a slow phone, so wait for a pause.
const saveSoon = () => {
  clearTimeout(pause);
  pause = setTimeout(saveNow, 400);
};
const saveNow = () => {
  if (pause === null) return; // nothing new, so don't write over what another tab has saved
  save();
};
addEventListener('pagehide', saveNow);
document.addEventListener('visibilitychange', () => document.hidden && saveNow());
// Someone may have two tabs open. Take in what the other one saved, so neither loses work.
addEventListener('storage', (e) => {
  if (e.key !== KEY || !e.newValue) return;
  try {
    load(JSON.parse(e.newValue));
  } catch {
    // Damaged data from elsewhere: keep what this tab has.
  }
});
const today = (d = new Date()) =>
  `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
const passed = (l, i) => !!state.ex[l.id + '.' + i]?.ok;
const count = (l) => l.ex.filter((_, i) => passed(l, i)).length;
const learned = (l) => count(l) === l.ex.length || !!state.skip[l.id];
const built = (p) => !!state.ex['project.' + p.id]?.ok;
const projectOf = (l) => PROJECTS.find((p) => p.after === l.id);
const done = (l) => learned(l) && built(projectOf(l)); // a stop counts only when its project works
const mins = ([a, b]) =>
  b <= 90 ? `${a} to ${b} minutes` : a % 60 === 0 ? `${a / 60} to ${b / 60} hours` : `${a} minutes to ${b / 60} hours`;
const span = (a, b, one) => (a === b ? `${a} ${one}${a === 1 ? '' : 's'}` : `${a} to ${b} ${one}s`);
const left = () => {
  let a = 0,
    b = 0;
  for (const l of LESSONS)
    for (const [ok, t] of [
      [learned(l), l.time],
      [built(projectOf(l)), projectOf(l).time],
    ])
      if (!ok) {
        a += t[0];
        b += t[1];
      }
  return [a, b];
};
const link = (id) => (id.startsWith('project.') ? '#project-' + id.slice(8) : '#' + id.split('.')[0]);
const nextUp = () => LESSONS.find((l) => !done(l));
const log = (item) => {
  const d = (state.days[today()] ||= []);
  if (!d.includes(item)) d.push(item);
};

export {
  state,
  load,
  save,
  today,
  passed,
  count,
  learned,
  built,
  projectOf,
  done,
  mins,
  span,
  left,
  link,
  nextUp,
  log,
  saveSoon,
};
