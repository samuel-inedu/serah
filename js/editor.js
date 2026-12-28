// The code editor and the terminal beside it.
import { $, esc } from './page.js';
import { ready, start, waiting, py } from './python.js';

const KEYWORDS =
  /^(and|as|assert|break|class|continue|def|del|elif|else|except|finally|for|from|global|if|import|in|is|lambda|None|not|or|pass|raise|return|self|True|False|try|while|with|yield)$/;
const paint = (src) =>
  src.replace(
    /(#[^\n]*)|([fr]?"(?:\\.|[^"\\\n])*"?|[fr]?'(?:\\.|[^'\\\n])*'?)|\b(\d+(?:\.\d+)?)\b|([A-Za-z_]\w*)|([\s\S])/g,
    (m, c, s, d, w) =>
      c
        ? `<span class="c">${esc(c)}</span>`
        : s
          ? `<span class="s">${esc(s)}</span>`
          : d
            ? `<span class="n">${d}</span>`
            : w && KEYWORDS.test(w)
              ? `<span class="k">${w}</span>`
              : esc(m),
  );
const labHTML = (
  id,
  extra = '',
) => `<div class="lab" id="${id}"><div><div class="bar"><span>main.py</span>${extra}<button class="main" data-run>Run</button></div>
<div class="keys" aria-label="Symbols">${['Tab', '(', ')', '"', "'", ':', '=', '[', ']', '{', '}', '_', '+', '#'].map((k) => `<button data-key="${esc(k)}">${esc(k)}</button>`).join('')}</div>
<div class="ed"><div class="nums" aria-hidden="true"></div><div class="wrap"><pre aria-hidden="true"></pre><textarea id="${id}-code" aria-label="Your code" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" wrap="off"></textarea></div></div></div>
<div class="term"><div class="bar"><span>Terminal</span><button data-clear>Clear</button></div><div class="tout" role="log" aria-label="Terminal"></div></div></div>`;

function lab(root, { code, files = {}, onEdit, onRun, shell }) {
  start().catch(() => {}); // get Python ready; running the code reports any problem
  const ta = $('textarea', root),
    pre = $('.ed pre', root),
    nums = $('.nums', root),
    out = $('.tout', root);
  let disk = { ...files },
    job = 0;
  const draw = () => {
    pre.innerHTML = paint(ta.value) + '\n';
    nums.textContent = ta.value
      .split('\n')
      .map((_, i) => i + 1)
      .join('\n');
    const h = Math.max(ta.value.split('\n').length * 26 + 50, 0);
    ta.style.height = h + 'px';
    $('.ed', root).style.height = 'auto';
    sync();
  };
  const sync = () => {
    pre.style.transform = `translate(${-ta.scrollLeft}px,${-ta.scrollTop}px)`;
    pre.style.width = ta.scrollWidth + 'px';
    pre.style.overflow = 'visible';
  };
  const put = (t) => {
    ta.focus();
    if (!document.execCommand || !document.execCommand('insertText', false, t)) {
      ta.setRangeText(t, ta.selectionStart, ta.selectionEnd, 'end');
      ta.dispatchEvent(new Event('input'));
    }
  };
  ta.value = code;
  draw();
  ta.addEventListener('scroll', sync);
  ta.addEventListener('input', () => {
    draw();
    onEdit?.(ta.value);
  });
  let esc1 = false; // Escape then Tab leaves the editor, for keyboard users
  ta.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      esc1 = true;
      return;
    }
    if (e.key === 'Tab' && !esc1 && !e.shiftKey) {
      e.preventDefault();
      put('    ');
    } else if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) {
      e.preventDefault();
      run();
    } else if (e.key === 'Enter') {
      const line = ta.value.slice(0, ta.selectionStart).split('\n').pop();
      e.preventDefault();
      put('\n' + line.match(/^ */)[0] + (/:\s*(#.*)?$/.test(line) ? '    ' : ''));
    } else if (e.key === 'Backspace' && ta.selectionStart === ta.selectionEnd) {
      const line = ta.value.slice(0, ta.selectionStart).split('\n').pop();
      if (line && !line.trim() && line.length % 4 === 0) {
        e.preventDefault();
        ta.setSelectionRange(ta.selectionStart - 4, ta.selectionStart);
        if (!document.execCommand?.('delete')) {
          ta.setRangeText('', ta.selectionStart, ta.selectionEnd, 'end');
          ta.dispatchEvent(new Event('input'));
        }
      }
    }
    esc1 = false;
  });
  root.addEventListener('mousedown', (e) => {
    if (e.target.dataset.key) e.preventDefault();
  });
  root.addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    if (b.dataset.key) put(b.dataset.key === 'Tab' ? '    ' : b.dataset.key);
    if ('run' in b.dataset) run();
    if ('clear' in b.dataset) {
      job++;
      past = '';
      out.innerHTML = '';
      prompt();
    }
  });
  let past = '';
  const html = (text, stop, bad) => {
    const i = bad
      ? Math.max(
          text.lastIndexOf('Traceback (most'),
          text.lastIndexOf('  File "main.py"') > -1 && !text.includes('Traceback (most')
            ? text.lastIndexOf('  File "main.py"')
            : -1,
        )
      : -1;
    return (
      (i < 0 ? esc(text) : esc(text.slice(0, i)) + `<span class="e">${esc(text.slice(i))}</span>`) +
      (stop ? `\n<span class="e">${esc(stop)}</span>\n` : '')
    );
  };
  const bottom = () => {
    out.scrollTop = out.scrollHeight;
  };
  async function run() {
    const me = ++job,
      src = ta.value,
      before = { ...disk },
      answers = [],
      seed = 1 + Math.floor(Math.random() * 1e9);
    const head = past + `<span class="p">$ python main.py</span>\n`;
    out.innerHTML = head + (ready ? 'Running...' : waiting());
    for (;;) {
      const r = await py('run', { src, in: answers, files: before, seed });
      if (me !== job) return;
      if (r.res.state === 'input') {
        out.innerHTML =
          head +
          html(r.out) +
          '<input id="' +
          root.id +
          '-in" aria-label="Type your answer and press Enter" autocapitalize="off" autocomplete="off" enterkeyhint="send">';
        bottom();
        const box = $('input', out);
        box.focus({ preventScroll: true });
        const a = await new Promise((k) =>
          box.addEventListener('keydown', (e) => {
            if (e.key === 'Enter') {
              e.preventDefault();
              k(box.value);
            }
          }),
        );
        if (me !== job) return;
        answers.push(a);
        continue;
      }
      if (r.res.files) disk = r.res.files;
      const body = r.out && !r.out.endsWith('\n') ? r.out + '\n' : r.out;
      out.innerHTML =
        head +
        html(body, r.stop, r.res.state === 'error') +
        (body || r.stop ? '' : '<span class="p">It ran, but showed nothing on screen.</span>\n');
      if (shell) past = out.innerHTML;
      prompt();
      bottom();
      onRun?.(r, disk);
      return;
    }
  }
  function prompt() {
    if (!shell) return;
    out.insertAdjacentHTML(
      'beforeend',
      '<span class="p">$ </span><input class="cmd" id="shell-in" aria-label="Terminal command" autocapitalize="off" autocomplete="off" spellcheck="false" enterkeyhint="go">',
    );
    const box = $('input', out);
    box.addEventListener('keydown', (e) => {
      if (e.key !== 'Enter') return;
      e.preventDefault();
      const c = box.value.trim(),
        [cmd, ...a] = c.split(/\s+/),
        f = a[0];
      let t = '';
      if (/^(python3?|py)$/.test(cmd) && f === 'main.py') {
        run().then(() => $('#shell-in')?.focus({ preventScroll: true }));
        return;
      }
      if (cmd === 'clear' || cmd === 'cls') {
        past = '';
        out.innerHTML = '';
        prompt();
        $('input', out).focus();
        return;
      }
      if (cmd === 'ls' || cmd === 'dir') t = ['main.py', ...Object.keys(disk)].join('  ');
      else if (cmd === 'cat' || cmd === 'type')
        t = f === 'main.py' ? ta.value : f in disk ? disk[f] : `${cmd}: ${f || ''}: No such file`;
      else if (cmd === 'rm' || cmd === 'del') {
        if (f in disk) {
          delete disk[f];
          onRun?.(null, disk);
        } else t = `${cmd}: ${f || ''}: No such file`;
      } else if (cmd === 'pwd') t = '/home/you/project';
      else if (/^(python3?|py)$/.test(cmd)) t = "python: can't open file '" + (f || '') + "'. Try: python main.py";
      else if (cmd === 'pip' || c.includes('-m pip'))
        t = 'Installing needs a terminal on your own computer. Lesson 10 shows how.';
      else if (cmd === 'help')
        t =
          'python main.py   run your program\nls               list your files\ncat log.txt      show what is in a file\nrm log.txt       delete a file for good\nclear            clear the screen';
      else if (cmd) t = `${cmd}: command not found. Type help to see what works here.`;
      past += `<span class="p">$ </span>${esc(c)}\n${t ? esc(t.replace(/\n$/, '')) + '\n' : ''}`;
      out.innerHTML = past;
      prompt();
      $('input', out).focus({ preventScroll: true });
      bottom();
    });
  }
  prompt();
  return {
    run,
    get code() {
      return ta.value;
    },
    set code(v) {
      ta.value = v;
      draw();
      onEdit?.(v);
    },
    focus: () => ta.focus(),
  };
}

export { labHTML, lab };
