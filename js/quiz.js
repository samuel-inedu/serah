// Quick questions. The first option in the data is the right one, so the order is mixed here.
import { $, $$, esc, md } from './page.js';

const order = (q, seed) =>
  q[2].map((t, i) => ({ t, i })).sort((a, b) => ((a.i * 7 + seed * 5 + 3) % 11) - ((b.i * 7 + seed * 5 + 3) % 11));
const quizHTML = (qs, seed) =>
  qs
    .map(
      (q, i) =>
        `<div class="q" data-q="${i}"><b>${md(q[0])}</b>${q[1] ? `<pre>${esc(q[1])}</pre>` : '<div style="height:10px"></div>'}<div class="opts">${order(
          q,
          seed + i,
        )
          .map((o) => `<button data-o="${o.i}">${md(o.t)}</button>`)
          .join('')}</div><p class="why" role="status"></p></div>`,
    )
    .join('');
function quiz(root, qs, end) {
  let right = 0,
    answered = 0;
  root.addEventListener('click', (e) => {
    const b = e.target.closest('[data-o]');
    if (!b || b.disabled) return;
    const box = b.closest('.q'),
      q = qs[+box.dataset.q],
      ok = b.dataset.o === '0';
    $$('[data-o]', box).forEach((x) => {
      x.disabled = true;
      if (x.dataset.o === '0') x.classList.add('r');
    });
    if (!ok) b.classList.add('w');
    $('.why', box).innerHTML = `<b>${ok ? 'Yes.' : 'Not this time.'}</b> ${md(q[3])}`;
    right += ok;
    if (++answered === qs.length) end?.(right);
  });
}

export { quizHTML, quiz };
