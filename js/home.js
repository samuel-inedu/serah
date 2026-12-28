// The front page: the map of lessons, the projects and what comes after Python.
import { LESSONS, app, $, esc, REPO, seg, MODES, LEVELS } from './page.js';
import { state, today, count, learned, projectOf, done, span, left, link, nextUp } from './progress.js';
import { quizHTML, quiz } from './quiz.js';
import { cardsP } from './projects.js';
import { plain } from './share.js';

const PACES = [
  ['30', '30 minutes'],
  ['60', '1 hour'],
  ['120', '2 hours'],
];
const leftText = () => {
  const [a, b] = left(),
    w = +state.pace * 5,
    r = (x) => Math.max(1, Math.round(x));
  return b
    ? `Lessons and projects still to do: about ${span(r(a / 60), r(b / 60), 'hour')}. At your pace, that's ${span(r(a / w), r(b / w), 'week')}. It's a guide, not a deadline.`
    : 'Every lesson and project is done.';
};
const confused = (t) =>
  REPO
    ? ` <a href="${REPO}/issues/new?title=${encodeURIComponent('Confusing: ' + t)}" target="_blank" rel="noopener">Tell us if anything confused you.</a>`
    : '';
const ROAD = [
  [
    'Python',
    'A finished project after every lesson, ending with a tested study companion.',
    '21 to 35 hours',
    'Tell a computer exactly what to do, and find out why when it goes wrong.',
    'First, because every AI app is ordinary code around a model.',
  ],
  [
    'How AI models work',
    'A one-page explainer about a real mistake a model made.',
    '5 to 8 hours',
    'What a model like ChatGPT is really doing when it writes, and why it can be sure and wrong.',
    "Next, because you can't judge an answer if you don't know where it came from.",
  ],
  [
    'Call a model from your code',
    'A tool that turns messy text into tidy data.',
    '5 to 8 hours',
    'Send a question from your own program and get back an answer it can use.',
    'It uses what you learned about APIs, keys and JSON.',
  ],
  [
    'Let it answer from your documents',
    '"Ask my notes" for a school, church or small business.',
    '7 to 10 hours',
    'Find the right page first, then give it to the model with the question. People call this RAG.',
    "A model doesn't know your notes, so you have to hand them over.",
  ],
  [
    'Let it take actions',
    "A helper that does one boring weekly job, and stops when it's unsure.",
    '7 to 10 hours',
    'Give the model a few tools and limits, so it can do a job in steps. People call this an agent.',
    'It comes after RAG because looking something up is the simplest action.',
  ],
  [
    'Prove it works',
    'A test set and a results table for the thing you built.',
    '5 to 8 hours',
    'Test it on many real questions and count the failures. People call these evals.',
    'One good answer proves nothing. This is testing, from lesson 12, for AI.',
  ],
  [
    'Put it online',
    'Your own project live, used by three people without your help.',
    '7 to 10 hours',
    'Make it safe and affordable, and let other people use it.',
    'After testing, because real people will still find what you missed.',
  ],
  [
    'Machine learning',
    'A model trained on data you collected.',
    '',
    'Train models of your own, with the maths behind them.',
    'By now you know what models are for, so the maths has a reason.',
  ],
];
function home() {
  const nx = nextUp(),
    any = Object.keys(state.days).length,
    cur = LESSONS.find((l) => l.id === state.last?.id && !done(l)) || nx,
    toBuild = cur && learned(cur) && projectOf(cur),
    at = cur && state.last?.id === cur.id ? state.last.ex : 0;
  const gap = state.seen ? Math.round((new Date(today()) - new Date(state.seen)) / 864e5) : 0;
  const lastOk = Object.entries(state.ex)
    .filter(([, v]) => v.ok)
    .sort((a, b) => (b[1].at || '').localeCompare(a[1].at || ''))[0];
  const where = !cur
    ? 'You finished every stop. Now build something of your own.'
    : !any && !state.last
      ? ''
      : gap > 3 && lastOk
        ? `Good to see you. Nothing was lost. Last time: ${plain((LESSONS.find((l) => l.id === state.last?.id) || cur).big).replace(/\.$/, '')}. Try the question below, then carry on.`
        : toBuild
          ? `Next: build the ${esc(toBuild.t.toLowerCase())}.`
          : `You stopped at ${esc(cur.t)}, ${esc(cur.ex[at || 0].t)}.`;
  const wk = [...Array(7)].filter((_, i) => state.days[today(new Date(Date.now() - i * 864e5))]?.length).length,
    total = Object.keys(state.days).length;
  const week = total
    ? `<p class="small" style="font-size:16px;margin:16px 0 0">You practised on ${wk} of the last 7 days, and ${total} in all. Three days a week is plenty. Missing one never resets anything.</p>`
    : '';
  app.innerHTML = /* HTML */ `<section class="band hero">
      <div class="in">
        <h1>Build your way into a tech career</h1>
        <p>
          Understand why things work, then build something real after every lesson. It's free. The first route is AI
          engineering, and it starts here, with Python.
        </p>
        <div class="row">
          <a class="btn main" href="${toBuild ? '#project-' + toBuild.id : '#' + (cur ? cur.id : 'terminal')}"
            >${!cur ? 'Open the terminal' : state.last || any ? 'Carry on' : 'Start lesson 1'}</a
          >${gap > 3 && lastOk ? `<a class="btn" href="${link(lastOk[0])}">Redo your last one</a>` : ''}<span
            class="small"
            >${where}</span
          >
        </div>
        ${week}
        <div class="pick">
          <div><span>Where are you starting from?</span>${seg('lvl', LEVELS, state.lvl)}</div>
          <div><span>How do you like to start?</span>${seg('mode', MODES, state.mode)}</div>
          <div><span>Time you have, five days a week</span>${seg('pace', PACES, state.pace)}</div>
        </div>
        <p class="small" data-left style="font-size:16px;margin:16px 0 0" role="status">${leftText()}</p>
        <ol class="map">
          ${LESSONS.map((l) => `<li class="${done(l) ? 'done' : cur && l.id === cur.id ? 'here' : ''}"><a href="#${l.id}"><i></i><span>${esc(l.t)}</span>${done(l) ? '<small>Done</small>' : learned(l) ? '<small>Project left</small>' : cur && l.id === cur.id ? '<small>You are here</small>' : count(l) ? `<small>${count(l)} of 3</small>` : ''}</a></li>`).join('')}
        </ol>
      </div>
    </section>
    ${recall()}
    <section class="in sec">
      <h2>The route to AI engineering</h2>
      <p>
        Python is the first stage, not the goal. Each stage gives you the one thing the next one needs, and leaves you
        with something you built. Nobody can promise you a job. What you'll have is real work that you can open, explain
        and change in front of someone.
      </p>
      <p>
        New tools will keep arriving while you learn. We teach what's underneath first, because a new tool is easier
        once you know what it's doing for you. Stay on one road until you finish it.
      </p>
      <ol class="road">
        ${ROAD.map(([t, make, time, d, w], i) => `<li class="${i ? '' : 'on'}"><h3>${t}${i ? '' : ' <small>Open now</small>'}</h3><p>${d}</p><p><b>You build:</b> ${make}</p><p class="small">${time ? `About ${time}. ` : ''}${w}</p></li>`).join('')}
      </ol>
      <p class="small">
        The later stages aren't lessons here yet. All the times are our own estimates, and we'll correct them as real
        people finish.
      </p>
    </section>
    <section class="in sec">
      <h2>Something to build at every stop</h2>
      <p>
        A real problem, a list of what it must do, and an empty page. A stop counts only when its project works. The
        last one is good enough to show an employer how you work.
      </p>
      ${cardsP()}
    </section>
    <section class="in sec" style="padding-top:0">
      <h2>How a lesson works</h2>
      <div class="three four">
        <div>
          <h3>Understand it</h3>
          <p>
            It starts with something from everyday life, before any technical words. Then read it, listen to it, or
            watch the computer's memory change line by line. If one doesn't click, try another.
          </p>
        </div>
        <div>
          <h3>Practise it</h3>
          <p>
            Fix something, build something, then find the mistake in an answer an AI might give. You type in a real
            editor and terminal.
          </p>
        </div>
        <div>
          <h3>Say it back</h3>
          <p>Explain why it works in your own words. If you can explain it, you won't need to cram it.</p>
        </div>
        <div>
          <h3>Know it already?</h3>
          <p>Pass three quick questions and go straight to the project. If you can build it, you're done there.</p>
        </div>
      </div>
    </section>
    <section class="lime">
      <div class="in sec">
        <h2>Work with AI, and stay the expert</h2>
        <p>
          In one 2026 survey of over 1,100 developers,
          <a href="https://hyrax.dev/blog/sonar-2026-ai-code-trust-behavior-gap" target="_blank" rel="noopener"
            >96% didn't fully trust AI code, but only 48% always checked it</a
          >. Every lesson here practises that check.
        </p>
        <div class="three">
          <div>
            <h3>Know it yourself</h3>
            <ul>
              <li>Reading an error and finding the line</li>
              <li>Saying exactly what "correct" means</li>
              <li>Testing the edges: zero, empty, one too many</li>
              <li>Keeping keys and private data safe</li>
              <li>Explaining any line with your name on it</li>
            </ul>
          </div>
          <div>
            <h3>Hand it to AI</h3>
            <ul>
              <li>First drafts of code you've described clearly</li>
              <li>Explaining an unfamiliar error or library</li>
              <li>Sample data, and odd cases to test</li>
              <li>Tidying code that already has tests</li>
            </ul>
          </div>
          <div>
            <h3>Every time</h3>
            <ul>
              <li>Try it yourself first, even for ten minutes</li>
              <li>Ask for a small piece, not the whole program</li>
              <li>Run it on something you can work out by hand</li>
              <li>Delete any line you can't explain</li>
            </ul>
          </div>
        </div>
      </div>
    </section>
    <section class="in sec">
      <h2>Free things to use next</h2>
      <p class="small">Checked on 27 December 2026. Limits change, so look at each page before you rely on it.</p>
      <dl>
        <div>
          <dt><a href="https://aistudio.google.com" target="_blank" rel="noopener">Google AI Studio</a></dt>
          <dd>
            A free key for calling Gemini models. Google uses what you send on the free tier to improve its products, so
            keep private things out.
          </dd>
        </div>
        <div>
          <dt><a href="https://console.groq.com" target="_blank" rel="noopener">Groq</a></dt>
          <dd>Fast open models. Its limits page lists 100 requests a day for the main chat models.</dd>
        </div>
        <div>
          <dt><a href="https://youtu.be/ajfQWhGQGLE" target="_blank" rel="noopener">Coding with AI agents</a></dt>
          <dd>
            A two-hour freeCodeCamp video from November 2026 on planning, testing and keeping secrets safe. Watch it
            after lesson 12.
          </dd>
        </div>
        <div>
          <dt>
            <a href="https://github.com/microsoft/ai-agents-for-beginners" target="_blank" rel="noopener"
              >AI Agents for Beginners</a
            >
          </dt>
          <dd>Eighteen free lessons from Microsoft. Most samples need an Azure account.</dd>
        </div>
        <div>
          <dt><a href="https://cs50.harvard.edu/python/" target="_blank" rel="noopener">CS50 Python</a></dt>
          <dd>Harvard's full free course. Each lesson here links to the matching part of its video.</dd>
        </div>
        <div>
          <dt><a href="https://futurecoder.io" target="_blank" rel="noopener">futurecoder</a></dt>
          <dd>Another free, open-source Python course that runs in the browser. Good for extra practice.</dd>
        </div>
      </dl>
    </section>`;
  const r = $('#recall');
  if (r) quiz(r, [(r._q = recallQ)]);
}
let recallQ;
function recall() {
  const ds = LESSONS.filter(learned);
  if (!ds.length) return '';
  const d = new Date().getDate(),
    l = ds[d % ds.length];
  recallQ = l.quiz[d % l.quiz.length];
  return `<section class="in sec" id="recall" style="padding-bottom:0"><h2>Do you still have it?</h2><p class="small">One question from ${esc(l.t)}. Trying to remember is what makes it stay.</p>${quizHTML([recallQ], d)}</section>`;
}

export { leftText, confused, home };
