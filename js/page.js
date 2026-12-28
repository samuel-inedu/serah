// Things every page uses: the lesson data, safe text, and small bits of interface.

const LESSONS = window.LESSONS,
  PROJECTS = window.PROJECTS,
  app = document.getElementById('app'),
  KEY = 'learning-space-v1';
const $ = (s, r = app) => r.querySelector(s),
  $$ = (s, r = app) => [...r.querySelectorAll(s)];
const esc = (s) =>
  String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const md = (s) => esc(s).replace(/`([^`]+)`/g, '<code>$1</code>');
const VIDEO = 'https://www.youtube.com/watch?v=nLRL_NcnK-4&t=';
// Fill this in once the project is on GitHub, for example 'https://github.com/you/manabi'. The feedback links then appear.
const REPO = '';
const KIND = { fix: 'Fix it', make: 'Build it', ai: "Check the AI's work" };

const seg = (name, opts, val) =>
  `<div class="seg" role="group" aria-label="${name}">${opts.map(([v, t]) => `<button data-${name}="${v}" aria-pressed="${v === val}">${t}</button>`).join('')}</div>`;
const press = (b, name) => $$(`[data-${name}]`).forEach((x) => x.setAttribute('aria-pressed', x === b));
const MODES = [
    ['read', 'Read'],
    ['hear', 'Listen'],
    ['see', 'See it run'],
  ],
  LEVELS = [
    ['new', "I'm new to this"],
    ['some', "I've coded before"],
  ];

export { LESSONS, PROJECTS, app, KEY, $, $$, esc, md, VIDEO, REPO, KIND, seg, press, MODES, LEVELS };
