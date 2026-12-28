// Starts the app and moves between pages.
import { LESSONS, PROJECTS, app, KEY, $, REPO, press } from './page.js';
import { state, load, save, today, saveSoon } from './progress.js';
import { hush, way } from './formats.js';
import { leftText, home } from './home.js';
import { lesson } from './lesson.js';
import { projects, project } from './projects.js';
import { words, terminal } from './extras.js';
import { post } from './share.js';

app.addEventListener('click', (e) => {
  const b = e.target.closest('[data-lvl],[data-mode],[data-pace],[data-copy],[data-compare]');
  if (!b) return;
  if (b.dataset.lvl) {
    state.lvl = b.dataset.lvl;
    press(b, 'lvl');
  }
  if (b.dataset.pace) {
    state.pace = b.dataset.pace;
    press(b, 'pace');
    $('[data-left]').textContent = leftText();
  }
  if (b.dataset.mode) {
    state.mode = b.dataset.mode;
    press(b, 'mode');
    const w = $('[data-way]'),
      l = LESSONS.find((l) => '#' + l.id === location.hash);
    if (w && l) way(w, l);
  }
  if ('copy' in b.dataset) {
    const p = $('.prompt', b.parentNode);
    navigator.clipboard?.writeText(p.textContent).then(
      () => {
        b.textContent = 'Copied';
        setTimeout(() => {
          b.textContent = 'Copy prompt';
        }, 1800);
      },
      () => getSelection().selectAllChildren(p),
    );
  }
  if ('compare' in b.dataset) $('[data-model]').hidden = false;
  save();
});
app.addEventListener('input', (e) => {
  if (e.target.id === 'say') {
    const l = LESSONS.find((l) => '#' + l.id === location.hash);
    if (l) {
      state.say[l.id] = e.target.value;
      saveSoon();
    }
  }
});
function lost() {
  app.innerHTML = /* HTML */ `<section class="in sec">
    <h1>There's nothing at this address</h1>
    <p style="margin-top:14px">The link may be old or have a typing mistake. Your progress is safe.</p>
    <a class="btn main" href="#lessons">Go to the lessons</a>
  </section>`;
}
let first = true;
function route() {
  hush();
  const h = location.hash.slice(1),
    l = LESSONS.find((l) => l.id === h);
  const p = PROJECTS.find((p) => 'project-' + p.id === h);
  l
    ? lesson(l)
    : p
      ? project(p)
      : h === 'projects'
        ? projects()
        : h === 'words'
          ? words()
          : h === 'terminal'
            ? terminal()
            : h === 'post'
              ? post()
              : !h || h === 'lessons'
                ? home()
                : lost();
  document.title =
    l || p
      ? `${(l || p).t} - Manabi Works`
      : {
          projects: 'Projects - Manabi Works',
          words: 'Words to know - Manabi Works',
          terminal: 'Terminal - Manabi Works',
          post: 'Share your day - Manabi Works',
        }[h] || 'Manabi Works: build your way into a tech career';
  document.querySelectorAll('header a').forEach((a) => {
    const on =
      a.hash === '#' + h ||
      (a.hash === '#projects' && p) ||
      (a.hash === '#lessons' && !p && !['terminal', 'post', 'projects', 'words'].includes(h));
    on ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current');
  });
  if (!first) {
    scrollTo(0, 0);
    app.focus({ preventScroll: true });
  }
  first = false;
}
const boot = (d) => {
  try {
    load(JSON.parse(localStorage.getItem(KEY)));
  } catch (e) {}
  if (d?.S) load(d.S);
  route();
  document.head.insertAdjacentHTML('beforeend', '<link rel="stylesheet" href="fonts/fonts.css">'); // the lesson first, then its fonts
  state.seen = today();
  save();
  addEventListener('hashchange', route);
};
if (REPO)
  document
    .querySelector('footer')
    .insertAdjacentHTML(
      'beforeend',
      ` Found a mistake? <a href="${REPO}/issues/new/choose" target="_blank" rel="noopener">Tell us on GitHub</a>. If this helped you, <a href="${REPO}" target="_blank" rel="noopener">a star there</a> helps other people find it.`,
    );
window.claude?.hot?.snapshot?.(() => ({ S: state }));
// `claude` exists only when the page runs inside a Claude artifact. On the web it is skipped.
window.claude?.hot?.ready ? window.claude.hot.ready(boot) : boot(window.claude?.hot?.data);
