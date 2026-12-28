// The three ways into an idea: read it, listen to it, or watch it run.
import { $, $$, esc, md } from './page.js';
import { state } from './progress.js';

let stopTalking = () => {};
const hush = () => {
  stopTalking();
  stopTalking = () => {};
};
const wayHTML = (l) =>
  ({
    read: `<div class="idea">${l.read.map((p) => `<p>${md(p)}</p>`).join('')}</div>`,
    hear: `<div class="row"><button class="main" data-play>Play</button><button data-slow aria-pressed="false">Slower</button><span class="small" data-voice role="status">Uses your device's own voice. Tap any line to start there.</span></div><ol class="say">${l.say.map((s, i) => `<li data-s="${i}">${esc(s)}</li>`).join('')}</ol>`,
    see: `<div class="see"><div><pre></pre><div class="scr"><h4>On screen</h4><pre data-out></pre></div></div><div class="mem" aria-live="polite"></div></div><p class="note" role="status"></p><div class="row"><button data-prev>Back</button><button class="main" data-next>Next line</button><span class="small" data-at></span></div>`,
  })[state.mode];
function way(root, l) {
  stopTalking();
  root.innerHTML = `<p class="pic">${esc(l.pic)}</p>` + wayHTML(l);
  if (state.mode === 'hear') {
    const synth = window.speechSynthesis,
      play = $('[data-play]', root),
      slow = $('[data-slow]', root),
      info = $('[data-voice]', root),
      li = $$('.say li', root);
    let at = 0,
      on = false,
      run = 0;
    const mark = () => li.forEach((x, i) => x.classList.toggle('on', on && i === at));
    const halt = () => {
      run++;
      on = false;
      synth?.cancel();
      play.textContent = at ? 'Carry on' : 'Play';
      mark();
    };
    const go = () => {
      const me = ++run;
      synth.cancel();
      if (at >= l.say.length) {
        at = 0;
        halt();
        return;
      }
      on = true;
      play.textContent = 'Pause';
      mark();
      const u = new SpeechSynthesisUtterance(l.say[at]);
      u.lang = 'en';
      u.rate = slow.getAttribute('aria-pressed') === 'true' ? 0.78 : 0.97;
      const v = synth.getVoices().filter((v) => v.lang.startsWith('en'));
      u.voice = v.find((v) => /natural|enhanced|premium|google/i.test(v.name)) || v[0] || null;
      let began = false;
      u.onstart = () => {
        began = true;
      };
      u.onend = () => {
        if (me === run) {
          at++;
          go();
        }
      };
      setTimeout(() => {
        if (me === run && !began) {
          halt();
          info.textContent = "This browser won't play its voice here. Try Chrome, Edge or Safari. The words are below.";
        }
      }, 4000);
      synth.speak(u);
    };
    if (!synth) {
      play.disabled = slow.disabled = true;
      info.textContent = 'This browser has no built-in voice. The words are below.';
    }
    play.onclick = () => (on ? halt() : go());
    slow.onclick = () => {
      slow.setAttribute('aria-pressed', slow.getAttribute('aria-pressed') !== 'true');
      slow.classList.toggle('main');
      if (on) go();
    };
    li.forEach((x, i) => {
      x.style.cursor = 'pointer';
      x.onclick = () => {
        if (synth) {
          at = i;
          go();
        }
      };
    });
    stopTalking = halt;
  }
  if (state.mode === 'see') {
    const code = l.see.split('\n'),
      F = l.frames;
    let i = 0;
    const kind = (v) =>
      /^['"]/.test(v)
        ? 'text'
        : /^-?\d/.test(v)
          ? 'number'
          : /^(True|False)$/.test(v)
            ? 'true or false'
            : v[0] === '['
              ? 'list'
              : v[0] === '{'
                ? 'dictionary'
                : 'object';
    const boxes = (vars, old) => {
      const g = [];
      for (const [k, v, id] of vars) {
        const same = id != null && g.find((x) => x.id === id);
        same ? same.k.push(k) : g.push({ k: [k], v, id });
      }
      return g
        .map((b) => {
          const isNew = b.k.some((k) => {
            const o = old.find((x) => x[0] === k);
            return !o || o[1] !== b.v || o[2] !== b.id;
          });
          return `<div class="box${isNew ? ' new' : ''}">${b.k.map((k) => `<b>${esc(k)}</b>`).join('')}<span>${esc(b.v)}</span><em>${kind(b.v)}</em></div>`;
        })
        .join('');
    };
    const draw = () => {
      const f = F[i],
        p = F[i - 1];
      $('.see pre', root).innerHTML = code
        .map((c, k) => `<span class="${k + 1 === f.l ? (f.e ? 'bad' : 'on') : ''}">${esc(c) || ' '}</span>`)
        .join('');
      $('.mem', root).innerHTML =
        f.s
          .map(([name, vars], d) => {
            const old = p?.s[d]?.[0] === name ? p.s[d][1] : [],
              b = boxes(vars, old);
            return `<h4>${name ? 'Inside ' + esc(name) : 'In memory'}</h4>${b || '<p class="small">Nothing yet.</p>'}`;
          })
          .join('') +
        Object.entries(f.d)
          .map(
            ([k, v]) =>
              `<h4>On disk: ${esc(k)}</h4><div class="box"><span style="white-space:pre-wrap">${esc(v) || 'empty'}</span></div>`,
          )
          .join('');
      $('[data-out]', root).innerHTML = esc(f.o) + (f.e ? `<span style="color:#ffa595">${esc(f.e)}</span>` : '');
      $('.note', root).innerHTML = md(f.n);
      $('[data-at]', root).textContent = `Step ${i + 1} of ${F.length}`;
      $('[data-prev]', root).disabled = !i;
      $('[data-next]', root).textContent = i === F.length - 1 ? 'Start again' : 'Next line';
    };
    $('[data-prev]', root).onclick = () => {
      i--;
      draw();
    };
    $('[data-next]', root).onclick = () => {
      i = (i + 1) % F.length;
      draw();
    };
    draw();
  }
}

export { hush, way };
