// One lesson, and the practice box that projects use too.
import { LESSONS, app, $, $$, esc, md, VIDEO, KIND, seg, MODES } from './page.js';
import { state, save, today, passed, count, learned, built, projectOf, mins, log, saveSoon } from './progress.js';
import { ready, py } from './python.js';
import { labHTML, lab } from './editor.js';
import { quizHTML, quiz } from './quiz.js';
import { way } from './formats.js';
import { confused } from './home.js';

function lesson(l) {
  const no = LESSONS.indexOf(l),
    nx = LESSONS[no + 1],
    pj = projectOf(l),
    some = state.lvl === 'some';
  state.last = { id: l.id, ex: state.last?.id === l.id ? state.last.ex || 0 : 0 };
  save();
  const check = `<section class="step" id="check"><div class="in sec"><h2>${some ? 'Know this already?' : 'Guess before you run'}</h2><p>${some ? 'Get all three right and you can go straight to the project.' : 'Say your answer in your head first. A wrong guess shows you exactly what to look at again.'}</p><div data-quiz>${quizHTML(l.quiz, no)}</div><div class="msg" data-end role="status" hidden></div></div></section>`;
  app.innerHTML = /* HTML */ `<section class="band lhead">
      <div class="in">
        <a href="#lessons">All lessons</a>
        <h1 style="margin-top:14px">${esc(l.t)}</h1>
        <p>${md(l.big)}</p>
        <p style="font-size:16px;color:#cfe3da">
          About ${mins(l.time)}, then ${mins(pj.time)} to build the ${esc(pj.t.toLowerCase())}.
        </p>
      </div>
    </section>
    ${some ? check : ''}
    <section class="step">
      <div class="in sec">
        <div class="row" style="justify-content:space-between;margin-bottom:20px">
          <h2 style="margin:0">Why it works</h2>
          ${seg('mode', MODES, state.mode)}
        </div>
        <div data-way></div>
      </div>
    </section>
    ${some ? '' : check}
    <section class="step" id="practice">
      <div class="in sec">
        <h2>Practise</h2>
        <div class="tabs" role="group" aria-label="Exercises"></div>
        <div data-ex></div>
      </div>
    </section>
    <section class="step">
      <div class="in sec">
        <h2>Words people use at work</h2>
        <p class="small">
          The small things tutorials often skip. There are more on the <a href="#words">words page</a>.
        </p>
        <dl>${l.terms.map(([t, d]) => `<div><dt>${md(t)}</dt><dd>${md(d)}</dd></div>`).join('')}</dl>
      </div>
    </section>
    <section class="step">
      <div class="in sec">
        <h2>Say it back</h2>
        <p>${md(l.why[0])}</p>
        <label for="say" class="small">Your own words. Nobody marks this.</label
        ><textarea id="say" rows="4" style="max-width:760px;display:block;margin:6px 0 12px">
${esc(state.say[l.id] || '')}</textarea
        ><button data-compare>Compare with one answer</button>
        <div class="msg" data-model hidden style="max-width:760px">
          <p>${md(l.why[1])}</p>
          <p class="small">
            Same idea in different words is a pass. If yours missed the reason, go back to "Why it works" and try
            another format.
          </p>
        </div>
      </div>
    </section>
    <section class="lime">
      <div class="in sec">
        <h2>You and AI on this one</h2>
        <div class="three">
          <div>
            <h3>Know it yourself</h3>
            <ul>
              ${l.ai.keep.map((x) => `<li>${md(x)}</li>`).join('')}
            </ul>
          </div>
          <div>
            <h3>Hand it to AI</h3>
            <ul>
              ${l.ai.give.map((x) => `<li>${md(x)}</li>`).join('')}
            </ul>
          </div>
          <div>
            <h3>Then check</h3>
            <ul>
              ${l.ai.check.map((x) => `<li>${md(x)}</li>`).join('')}
            </ul>
          </div>
        </div>
        <h3 style="margin-top:26px">A prompt that helps you learn</h3>
        <div class="prompt" style="background:var(--bg)">${esc(l.ai.prompt)}</div>
        <button data-copy>Copy prompt</button>
      </div>
    </section>
    ${l.own.length ? `<section class="step"><div class="in sec"><h2>On your own computer</h2><ol style="margin:0;padding-left:22px;max-width:70ch">${l.own.map((x) => `<li style="margin-bottom:8px">${md(x)}</li>`).join('')}</ol></div></section>` : ''}
    <section class="in sec">
      <h2 data-fin></h2>
      <div class="row">
        <a class="btn" href="#post" data-post>Share it on LinkedIn</a
        ><a class="btn${built(pj) ? '' : ' main'}" href="#project-${pj.id}"
          >${built(pj) ? 'Open' : 'Now build'}: ${esc(pj.t)}</a
        >${nx ? `<a class="btn${built(pj) ? ' main' : ''}" href="#${nx.id}">Next: ${esc(nx.t)}</a>` : ''}<a
          class="btn"
          href="${VIDEO}${l.vid}s"
          target="_blank"
          rel="noopener"
          >Watch the matching video</a
        >
      </div>
      <p class="small" style="margin-top:14px">
        The video is Harvard's CS50 Python lecture on freeCodeCamp, starting at the right part.${confused(l.t)}
      </p>
    </section>`;
  const fin = () => {
    $('[data-fin]').textContent =
      built(pj) && learned(l)
        ? 'This stop is done. You can use it.'
        : count(l) === 3
          ? `All three passed. Now build the ${pj.t.toLowerCase()}.`
          : state.skip[l.id]
            ? `You know this one. Now build the ${pj.t.toLowerCase()}.`
            : `${count(l)} of 3 exercises passed`;
    $('[data-post]').hidden = !count(l);
  };
  way($('[data-way]'), l);
  quiz($('[data-quiz]'), l.quiz, (right) => {
    const m = $('[data-end]');
    m.hidden = false;
    if (right === 3 && some && !learned(l)) {
      state.skip[l.id] = today();
      log(l.id + '.skip');
      save();
      fin();
    }
    m.classList.toggle('ok', right === 3);
    m.innerHTML =
      right === 3
        ? some
          ? `<p><b>Three out of three.</b> You can skip the lesson and go straight to its project. The last exercise is still worth two minutes, because it catches experienced people too.</p><a class="btn main" href="#project-${pj.id}">Build the ${esc(pj.t.toLowerCase())}</a>`
          : '<p><b>Three out of three.</b> Now go and use it.</p>'
        : `<p><b>${right} of 3.</b> ${some ? 'Worth a quick look below.' : 'Good, now you know which part to look at again.'}</p>`;
  });
  exercise(l, state.last.ex, fin);
  fin();
}
function exercise(l, i, fin) {
  const e = l.ex[i],
    id = l.id + '.' + i;
  state.last = { id: l.id, ex: i };
  save();
  const tabs = () => {
    $('.tabs').innerHTML = l.ex
      .map(
        (x, k) =>
          `<button data-t="${k}" aria-pressed="${k === i}" class="${passed(l, k) ? 'tick' : ''}">${KIND[x.k]}</button>`,
      )
      .join('');
    $$('[data-t]').forEach((b) => (b.onclick = () => exercise(l, +b.dataset.t, fin)));
  };
  tabs();
  practice(
    $('[data-ex]'),
    id,
    e,
    `${e.k === 'ai' ? '' : `<h3>${esc(e.t)}</h3>`}${e.p ? `<p style="margin-top:8px">Say you asked an AI: "${esc(e.p)}" It gives you the code below. We wrote it for practice, with the kind of mistake AI tools make.</p>` : ''}<p style="margin-top:8px">${md(e.q)}</p>`,
    () => {
      tabs();
      fin();
      const nxt = l.ex.findIndex((_, k) => !passed(l, k));
      setTimeout(() =>
        $('[data-go]')?.addEventListener('click', (x) => {
          exercise(l, +x.currentTarget.dataset.go, fin);
          $('#practice').scrollIntoView();
        }),
      );
      return [
        e.k === 'ai'
          ? 'You caught it by checking, which is the skill that matters.'
          : 'Before you move on, say out loud why it works.',
        nxt > -1 ? `<button class="main" data-go="${nxt}">Next: ${KIND[l.ex[nxt].k]}</button>` : '',
      ];
    },
  );
}
// One editor, terminal and checker, used by exercises and projects.
function practice(box, id, e, intro, onPass) {
  // Look it up each time: another tab may have replaced the saved data since this page opened.
  const mine = () => (state.ex[id] ||= {});
  let tries = 0,
    hint = 0,
    old = e.s; // what Start over cleared, so it can come back
  box.innerHTML = `${intro}${labHTML('lab', '<button data-reset>Start over</button>')}
<div class="row" style="margin-top:14px"><button class="main" data-check>Check my answer</button><button data-hint>Give me a hint</button><button data-answer hidden>Show one answer</button><button data-back hidden>Bring my code back</button></div><div data-msg role="status"></div>`;
  const ed = lab($('#lab'), {
      code: mine().code ?? e.s,
      files: e.F || {},
      onEdit: (v) => {
        mine().code = v;
        saveSoon();
      },
    }),
    msg = $('[data-msg]'),
    say = (h, ok) => {
      msg.innerHTML = `<div class="msg${ok ? ' ok' : ''}">${h}</div>`;
    };
  const code = `<pre class="prompt" style="background:var(--bg)">${esc(e.a)}</pre>`;
  $('[data-reset]').onclick = () => {
    if (ed.code === e.s) return;
    old = ed.code;
    ed.code = e.s;
    $('[data-back]').hidden = false;
    say('<p>You\'re back at the start. If you didn\'t mean to, press "Bring my code back".</p>');
    msg.scrollIntoView({ block: 'nearest' }); // on a phone it lands just below the screen
  };
  // Swap, so anything typed since Start over isn't lost either.
  $('[data-back]').onclick = (ev) => {
    [ed.code, old] = [old, ed.code];
    const more = old !== e.s;
    ev.currentTarget.hidden = !more;
    say(`<p>Your code is back.${more ? ' Press the button again for what you typed after starting over.' : ''}</p>`);
    if (!more) ed.focus();
  };
  $('[data-hint]').onclick = () => {
    say(`<p>${md(e.h[Math.min(hint, e.h.length - 1)])}</p>`);
    hint++;
    if (hint >= e.h.length) $('[data-answer]').hidden = false;
  };
  $('[data-answer]').onclick = () => {
    say(`<p>One way to do it. Read it, close it, then write yours from memory.</p>${code}`);
    mine().saw = true;
    save();
  };
  $('[data-check]').onclick = async (ev) => {
    const b = ev.currentTarget;
    b.disabled = true;
    b.textContent = ready ? 'Checking...' : 'Loading Python...';
    const src = ed.code,
      r = await py('check', { src, tests: e.T });
    if (!b.isConnected) return;
    b.disabled = false;
    b.textContent = 'Check my answer';
    if (r.res.ok) {
      const first = !mine().ok;
      Object.assign(mine(), { ok: true, at: mine().at || new Date().toISOString(), code: src, best: src });
      if (first) log(id);
      save();
      const [words, more] = onPass();
      say(
        `<p><b>It passes.</b> ${words}</p><details><summary>Compare yours with a clean version</summary>${code}${e.c ? `<p><b>Why it's written this way:</b> ${md(e.c)}</p>` : ''}<p>Yours can look different and still be good. Which one would be easier to change next month?</p></details><div class="row">${more}<a class="btn" href="#post">Share it on LinkedIn</a></div>`,
        true,
      );
    } else {
      tries++;
      if (tries >= 3) $('[data-answer]').hidden = false;
      say(
        `<p><b>Not yet.</b> ${md(r.res.why)}</p>${r.res.in?.length ? `<p class="small">Tested by typing: ${r.res.in.map((x) => `<code>${esc(x) || 'nothing'}</code>`).join(' then ')}</p>` : ''}`,
      );
    }
  };
}

export { lesson, practice };
