// Turns a day of practice into a LinkedIn post and a picture.
import { LESSONS, PROJECTS, app, $, $$, esc } from './page.js';
import { state, done, nextUp, saveSoon } from './progress.js';

const dayInfo = (date) => {
  const items = state.days[date] || [],
    ls = [...new Set(items.map((x) => x.split('.')[0]))].map((id) => LESSONS.find((l) => l.id === id)).filter(Boolean);
  const exs = items
    .filter((x) => !x.endsWith('.skip'))
    .map((x) => {
      const [id, i] = x.split('.'),
        l = LESSONS.find((l) => l.id === id);
      return l && { l, i: +i, e: l.ex[+i] };
    })
    .filter(Boolean);
  return { ls, exs };
};
const builtOn = (date) =>
  (state.days[date] || [])
    .filter((x) => x.startsWith('project.'))
    .map((x) => PROJECTS.find((p) => 'project.' + p.id === x))
    .filter(Boolean);
const plain = (s) => s.replace(/`/g, '');
const DID = { fix: 'Fixed', make: 'Built', ai: 'Found the mistake in a practice AI answer' };
function post() {
  const days = Object.keys(state.days)
    .filter((d) => state.days[d].length)
    .sort();
  if (!days.length) {
    const l = nextUp() || LESSONS[0];
    app.innerHTML = /* HTML */ `<section class="in sec">
      <h1>Share your day</h1>
      <p style="margin-top:14px">
        Pass one exercise and your first post is ready: what you learned, what you practised and a picture to go with
        it.
      </p>
      <a class="btn main" href="#${l.id}">Go to ${esc(l.t)}</a>
    </section>`;
    return;
  }
  let date = days[days.length - 1];
  app.innerHTML = /* HTML */ `<section class="in sec">
    <h1>Share your day</h1>
    <p style="margin-top:14px">
      It only lists exercises that passed. Change anything you like. Nothing is posted until you press Post on LinkedIn.
    </p>
    <div class="row" style="margin:0 0 26px">
      ${days
        .slice(-7)
        .map((d) => `<button data-day="${d}" aria-pressed="${d === date}">Day ${days.indexOf(d) + 1}</button>`)
        .join('')}
    </div>
    <div class="share">
      <div>
        <label>Your name, for the picture<input id="pname" value="${esc(state.name)}" autocomplete="name" /></label
        ><label
          >What confused you, and what fixed it?<input
            id="phard"
            placeholder="I kept getting 57 instead of 12, until..." /></label
        ><label
          >Your GitHub link, if you have one<input
            id="prepo"
            value="${esc(state.repo)}"
            inputmode="url"
            placeholder="https://github.com/..." /></label
        ><label>Your post<textarea id="ptext"></textarea></label>
      </div>
      <div>
        <img id="pimg" alt="Picture for your post" />
        <div class="row" style="margin-top:16px">
          <a class="btn main" id="plink" target="_blank" rel="noopener" href="https://www.linkedin.com/feed/"
            >Copy post and open LinkedIn</a
          ><button id="psave">Save picture</button>
        </div>
        <p class="small" id="pmsg" role="status" style="margin-top:14px">
          On LinkedIn, start a post, paste the text and add the picture.
        </p>
      </div>
    </div>
  </section>`;
  const T = $('#ptext'),
    text = () => {
      const { ls, exs } = dayInfo(date),
        no = days.indexOf(date) + 1,
        say = ls.map((l) => state.say[l.id]).find((x) => x && x.trim().length > 15),
        hard = (state.hard[date] || '').trim();
      return [
        `Day ${no} on my way to AI engineering. Right now I'm learning Python.`,
        ls.length && 'What I learned:\n' + ls.map((l) => `• ${l.t}. ${plain(l.big)}`).join('\n'),
        builtOn(date).length &&
          'What I built:\n' +
            builtOn(date)
              .map((p) => `• ${p.t}. ${p.did}.`)
              .join('\n'),
        exs.length &&
          'What I practised:\n' +
            exs
              .map((x) => `• ${x.e.k === 'ai' ? DID.ai : DID[x.e.k] + ': ' + x.e.t}`)
              .filter((x, i, a) => a.indexOf(x) === i)
              .join('\n'),
        hard && 'What confused me at first: ' + hard,
        say && 'In my own words: ' + say.trim(),
        state.repo.trim() && 'My code: ' + state.repo.trim(),
        '#AIEngineering #Python #LearningInPublic',
      ]
        .filter(Boolean)
        .join('\n\n');
    };
  let typed = false,
    blob = null;
  const fill = () => {
      if (!typed) T.value = text();
    },
    pic = async () => {
      blob = await card(date, days.indexOf(date) + 1);
      const im = $('#pimg');
      if (im) {
        if (im.src) URL.revokeObjectURL(im.src);
        im.src = URL.createObjectURL(blob);
      }
    };
  T.oninput = () => {
    typed = true;
  };
  $('#phard').value = state.hard[date] || '';
  $('#phard').oninput = (e) => {
    state.hard[date] = e.target.value;
    saveSoon();
    fill();
  };
  $('#prepo').oninput = (e) => {
    state.repo = e.target.value;
    saveSoon();
    fill();
  };
  let t;
  $('#pname').oninput = (e) => {
    state.name = e.target.value;
    saveSoon();
    clearTimeout(t);
    t = setTimeout(pic, 300);
  };
  $$('[data-day]').forEach((b) => {
    b.classList.toggle('main', b.dataset.day === date);
    b.onclick = () => {
      date = b.dataset.day;
      $$('[data-day]').forEach((x) => {
        x.setAttribute('aria-pressed', x === b);
        x.classList.toggle('main', x === b);
      });
      $('#phard').value = state.hard[date] || '';
      typed = false;
      fill();
      pic();
    };
  });
  $('#plink').addEventListener('click', () => {
    const m = $('#pmsg'),
      ok = () => {
        m.textContent = 'Copied. On LinkedIn, start a post, paste it, add the picture and press Post.';
      },
      no = () => {
        T.focus();
        T.select();
        m.textContent = "Couldn't copy by itself. The text is selected, so copy it, then open LinkedIn.";
      };
    try {
      navigator.clipboard.writeText(T.value).then(ok, no);
    } catch (e) {
      no();
    }
  });
  $('#psave').onclick = async () => {
    if (!blob) return;
    const m = $('#pmsg'),
      filename = `python-day-${days.indexOf(date) + 1}.png`;
    if (window.claude?.use) {
      try {
        const d = await window.claude.use('downloads');
        if (d) {
          await d.save({ filename, data: blob });
          m.textContent = 'Saved.';
          return;
        }
      } catch (e) {}
      m.textContent = 'Press and hold the picture, or right-click it, to save it.';
      return;
    }
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = filename;
    a.click();
    m.textContent = 'Saved to your downloads.';
  };
  fill();
  pic();
}
async function card(date, no) {
  const W = 1200,
    H = 1200,
    c = document.createElement('canvas');
  c.width = W;
  c.height = H;
  const g = c.getContext('2d');
  const D = '"Inter Tight",Inter,system-ui,sans-serif',
    B = 'Inter,system-ui,sans-serif',
    M = '"JetBrains Mono",ui-monospace,monospace';
  try {
    await Promise.all(
      ['700 90px "Inter Tight"', '600 34px Inter', '400 34px Inter', '400 26px "JetBrains Mono"'].map((f) =>
        document.fonts.load(f),
      ),
    );
  } catch (e) {}
  const { ls, exs } = dayInfo(date),
    pr = builtOn(date),
    wrap = (t, font, w, max) => {
      g.font = font;
      const out = [];
      let line = '';
      for (const x of t.split(' ')) {
        if (g.measureText(line + x).width > w && line) {
          out.push(line.trim());
          line = '';
        }
        line += x + ' ';
      }
      out.push(line.trim());
      if (out.length > max) {
        out.length = max;
        out[max - 1] = out[max - 1].replace(/\W*$/, '') + '...';
      }
      return out;
    };
  g.fillStyle = '#00463c';
  g.fillRect(0, 0, W, H);
  g.textBaseline = 'alphabetic';
  g.fillStyle = '#e6f5c8';
  g.font = `600 34px ${B}`;
  g.fillText('On my way to AI engineering', 80, 118);
  g.textAlign = 'right';
  g.fillStyle = '#cfe3da';
  g.font = `400 30px ${B}`;
  const [y, m, d] = date.split('-').map(Number);
  g.fillText(
    new Date(y, m - 1, d).toLocaleDateString('en', { day: 'numeric', month: 'long', year: 'numeric' }),
    W - 80,
    118,
  );
  g.textAlign = 'left';
  g.fillStyle = '#fff';
  g.font = `700 150px ${D}`;
  g.fillText('Day ' + no, 74, 280);
  let Y = 368;
  const list = [...pr.map((p) => ({ t: 'Built: ' + p.t, big: p.big })), ...ls].slice(0, 3);
  for (const l of list) {
    g.fillStyle = '#fff';
    g.font = `700 46px ${D}`;
    g.fillText(wrap(l.t, g.font, W - 160, 1)[0], 80, Y);
    Y += 46;
    g.fillStyle = '#dcebe4';
    for (const t of wrap(plain(l.big), `400 32px ${B}`, W - 160, list.length > 1 ? 1 : 2)) {
      g.fillText(t, 80, Y);
      Y += 42;
    }
    Y += 26;
  }
  // a piece of the learner's own code
  const top = Math.max(Y, 500),
    bottom = 960,
    last = pr[pr.length - 1],
    own = last ? { e: last } : [...exs].reverse().find((x) => x.e.k === 'make') || exs[exs.length - 1],
    src = own && (state.ex[last ? 'project.' + last.id : own.l.id + '.' + own.i]?.best || '');
  g.fillStyle = '#06201b';
  g.beginPath();
  g.roundRect(80, top, W - 160, bottom - top, 20);
  g.fill();
  g.save();
  g.beginPath();
  g.rect(80, top, W - 180, bottom - top);
  g.clip();
  if (src) {
    g.fillStyle = '#8fb3a8';
    g.font = `600 26px ${B}`;
    g.fillText(own.e.t, 116, top + 52);
    const rows = src
      .replace(/\t/g, '    ')
      .split('\n')
      .filter((x) => x.trim())
      .slice(0, Math.floor((bottom - top - 90) / 40));
    g.fillStyle = '#e6f5c8';
    g.font = `400 26px ${M}`;
    rows.forEach((r, i) => g.fillText(r.length > 60 ? r.slice(0, 58) + '...' : r, 116, top + 100 + i * 40));
  } else {
    g.fillStyle = '#e6f5c8';
    g.font = `600 34px ${B}`;
    g.fillText('Passed the quick check', 116, top + 80);
  }
  g.restore();
  // the line, with every stop reached so far
  const x0 = 98,
    x1 = W - 98,
    yy = 1030;
  g.fillStyle = '#2b6b5f';
  g.fillRect(x0, yy - 5, x1 - x0, 10);
  const total = LESSONS.filter(done).length;
  LESSONS.forEach((l, i) => {
    const x = x0 + ((x1 - x0) * i) / (LESSONS.length - 1),
      ok = done(l),
      now = ls.includes(l);
    g.beginPath();
    g.arc(x, yy, now ? 20 : 14, 0, 7);
    g.fillStyle = now ? '#ff6f59' : ok ? '#e6f5c8' : '#00463c';
    g.fill();
    g.lineWidth = 6;
    g.strokeStyle = now ? '#fff' : ok ? '#e6f5c8' : '#2b6b5f';
    g.stroke();
  });
  g.fillStyle = '#fff';
  g.font = `600 32px ${B}`;
  g.fillText(state.name.trim().slice(0, 36) || 'Learning in public', 80, 1122);
  g.textAlign = 'right';
  g.fillStyle = '#cfe3da';
  g.font = `400 30px ${B}`;
  g.fillText(
    exs.length + pr.length
      ? `${exs.length + pr.length} passed today, ${total} of ${LESSONS.length} lessons done`
      : `${total} of ${LESSONS.length} lessons done`,
    W - 80,
    1122,
  );
  g.textAlign = 'left';
  return new Promise((r) => c.toBlob(r, 'image/png'));
}

export { plain, post };
