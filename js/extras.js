// Two small pages: words to know, and the free terminal.
import { app, $, esc, md } from './page.js';
import { state, save, saveSoon } from './progress.js';
import { labHTML, lab } from './editor.js';

function words() {
  app.innerHTML = /* HTML */ `<section class="in sec">
      <h1>Words you're expected to know</h1>
      <p style="margin-top:14px">
        Nobody knows everything in tech. But if you say you build things, people will expect these. Say what each one
        means out loud, then open it and check.
      </p>
      <div class="words">
        ${window.TERMS.map(([t, d, pic]) => `<details><summary>${esc(t)}</summary><p>${esc(d)}</p><p class="small">${esc(pic)}</p></details>`).join('')}
      </div>
    </section>
    <section class="lime">
      <div class="in sec">
        <h2>What really happens when...</h2>
        <p>
          Anyone can name ten tools. These questions show whether you know what's going on underneath. Try each one out
          loud before you open it.
        </p>
        ${window.UNDER.map(([q, steps, why]) => `<details class="under"><summary>${esc(q)}</summary><ol class="need">${steps.map((x) => `<li>${md(x)}</li>`).join('')}</ol><p><b>Why it matters:</b> ${md(why)}</p></details>`).join('')}
      </div>
    </section>`;
}

function terminal() {
  app.innerHTML = /* HTML */ `<section class="in sec">
    <h1>Terminal</h1>
    <p style="margin-top:12px">
      Write anything you like and run it. Files you save stay here for next time. Click beside the <code>$</code> and
      type <code>help</code> to see the commands.
    </p>
    ${labHTML('pad')}
  </section>`;
  lab($('#pad'), {
    code: state.pad,
    files: state.files,
    shell: true,
    onEdit: (v) => {
      state.pad = v;
      saveSoon();
    },
    onRun: (r, d) => {
      state.files = { ...d };
      save();
    },
  });
}

export { words, terminal };
