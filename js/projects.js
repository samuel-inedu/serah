// The list of projects, and one project.
import { LESSONS, PROJECTS, app, $, $$, esc, md, press } from './page.js';
import { state, save, learned, built, mins } from './progress.js';
import { practice } from './lesson.js';

const GUESS = ['Under 30 minutes', '30 to 60 minutes', '1 to 2 hours', 'Over 2 hours'];
const whenP = (p) => `After lesson ${LESSONS.findIndex((l) => l.id === p.after) + 1}`;
const cardsP = () =>
  `<ol class="road proj">${PROJECTS.map((p) => `<li class="${built(p) ? 'ok' : learned(LESSONS.find((l) => l.id === p.after)) ? 'on' : ''}"><h3><a href="#project-${p.id}">${esc(p.t)}</a></h3><p>${esc(p.big)}</p><p class="small">${built(p) ? 'Built' : learned(LESSONS.find((l) => l.id === p.after)) ? "You're ready for this one" : whenP(p)}. About ${mins(p.time)}.</p></li>`).join('')}</ol>`;
function projects() {
  app.innerHTML = /* HTML */ `<section class="in sec">
    <h1>Projects</h1>
    <p style="margin-top:14px">
      No steps to copy here. You get a real problem and a list of what it must do, and you work out how. Each one uses
      only what you've already learned. The times are a guide, not a deadline.
    </p>
    ${cardsP()}
  </section>`;
}
function project(p) {
  const nxt = PROJECTS[PROJECTS.indexOf(p) + 1],
    back = LESSONS[LESSONS.findIndex((l) => l.id === p.after) + 1];
  app.innerHTML = /* HTML */ `<section class="band lhead">
      <div class="in">
        <a href="#projects">All projects</a>
        <h1 style="margin-top:14px">${esc(p.t)}</h1>
        <p>${esc(p.big)}</p>
      </div>
    </section>
    <section class="step">
      <div class="in sec">
        <p style="font-size:19px">${esc(p.story)}</p>
        <h2 style="margin-top:26px">What it must do</h2>
        <ol class="need">
          ${p.need.map((x) => `<li>${md(x)}</li>`).join('')}
        </ol>
        <p class="small">
          Before you type, say in plain words what happens first, next and last.
          ${learned(LESSONS.find((l) => l.id === p.after)) ? '' : `This is easier ${whenP(p).toLowerCase()}, <a href="#${p.after}">${esc(LESSONS.find((l) => l.id === p.after).t)}</a>.`}
        </p>
        <div class="three" style="margin-top:26px">
          <div>
            <h3>Your MVP</h3>
            <p>${md(p.mvp)}</p>
            <p class="small">
              MVP means minimum viable product, the simplest version that works. Run that first, then add the rest of
              the list one line at a time.
            </p>
          </div>
          <div>
            <h3>Your estimate</h3>
            <p>How long do you think it will take you?</p>
            <div class="opts" role="group" aria-label="Your estimate">
              ${GUESS.map((g) => `<button data-est="${g}" aria-pressed="${state.est[p.id] === g}">${g}</button>`).join('')}
            </div>
            <p class="small" style="margin-top:12px">
              We'd say ${mins(p.time)}. An estimate is an honest range, not a deadline, and people at work are asked for
              one all the time.
            </p>
          </div>
        </div>
      </div>
    </section>
    <section class="step">
      <div class="in sec">
        <h2>Build it</h2>
        <div data-ex></div>
      </div>
    </section>
    <section class="in sec">
      <h2>Make it yours</h2>
      <p>The checks prove it works. These make it your own, which is what people will ask you about.</p>
      <ul class="need">
        ${p.own.map((x) => `<li>${md(x)}</li>`).join('')}
      </ul>
      <div class="row">
        ${back ? `<a class="btn" href="#${back.id}">Next lesson: ${esc(back.t)}</a>` : ''}${nxt ? `<a class="btn" href="#project-${nxt.id}">Next project: ${esc(nxt.t)}</a>` : ''}
      </div>
    </section>`;
  practice($('[data-ex]'), 'project.' + p.id, p, '', () => [
    'You built that from a list of needs, the way it happens at work. Now change something in it that nobody asked for.' +
      (state.est[p.id]
        ? ` You guessed ${state.est[p.id].toLowerCase()}. How close was that? Checking is how estimates get better.`
        : ''),
    back ? `<a class="btn main" href="#${back.id}">Next lesson: ${esc(back.t)}</a>` : '',
  ]);
  $$('[data-est]').forEach(
    (b) =>
      (b.onclick = () => {
        state.est[p.id] = b.dataset.est;
        press(b, 'est');
        save();
      }),
  );
}

export { cardsP, projects, project };
