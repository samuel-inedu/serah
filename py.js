// Runs learners' Python inside the browser, in a background worker, so a runaway loop can't freeze the page.
// Python itself is Brython (BSD licence). Files, `requests` and environment variables are practice versions.
let buf = '';
self.pyout = (s) => {
  buf += s;
  if (buf.length > 60000) throw new Error('too much output');
};
self.pyresult = '';
self.pyrand = Math.random;
const seeded = (a) => () => {
  a = (a + 0x6d2b79f5) | 0;
  let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
};
importScripts('brython.min.js', 'pylib.js');
// When a line is indented too far, Brython finds it, reads on to the end, and then names the end instead.
// Name the line it found. A line that isn't indented enough was only called "invalid syntax", so say what's wrong too.
const parser = __BRYTHON__._PyPegen;
const explain = parser.set_syntax_error;
parser.set_syntax_error = (p, t) => {
  const why = t.num_type === __BRYTHON__.py_tokens.INDENT ? 'unexpected indent' : t.message;
  if (!/indent/.test(why)) return explain(p, t);
  const { IndentationError } = __BRYTHON__.builtins;
  const place = [t.lineno, t.col_offset, t.end_lineno, t.end_col_offset, t.line];
  return __BRYTHON__.raise_error_known_location(IndentationError, p.filename, ...place, why);
};
// Every library we have is in pylib.js. Brython would also look for missing ones on the network, several requests each,
// so on a slow connection `import numpy` ran out of time and was called an endless loop. Now it looks only in pylib.js.
const { finders } = __BRYTHON__;
finders.stdlib_static = finders.path = finders.VFS;
// For `from random import randit`, Brython looks for a library called `random.randit` and then says that's missing.
// Python says the name is wrong, so we do too.
const B = __BRYTHON__;
const load = B.$__import__;
B.$__import__ = (lib, globals, locals, names) => {
  try {
    return load(lib, globals, locals, names);
  } catch (err) {
    const name = [...(names || [])].find((n) => err.name === lib + '.' + n);
    if (!name || !B.imported[lib]) throw err;
    B.RAISE(B.builtins.ImportError, `cannot import name '${name}' from '${lib}'`);
  }
};
const RUNNER = `
from browser import self as w
import sys, json as _json, re as _re
_modules = sys.modules

class _Out:
    def write(self, s):
        w.pyout(str(s)); return len(str(s))
    def flush(self): pass
sys.stdout = sys.stderr = _Out()

class _NeedInput(BaseException): pass
FILES = {}

class _File:
    def __init__(self, path, mode):
        self.path, self.mode, self.closed, self.pos = path, mode, False, 0
        m = mode.replace('t', '').replace('+', '')
        if m == 'r':
            if path not in FILES:
                raise FileNotFoundError("[Errno 2] No such file or directory: '%s'" % path)
        elif m == 'w': FILES[path] = ''
        elif m == 'a': FILES.setdefault(path, '')
        elif m == 'x':
            if path in FILES: raise FileExistsError("[Errno 17] File exists: '%s'" % path)
            FILES[path] = ''
        else: raise ValueError("invalid mode: '%s'" % mode)
        self.m = m
    def _ok(self, reading):
        if self.closed: raise ValueError('I/O operation on closed file.')
        if reading and self.m != 'r': raise OSError('not readable')
        if not reading and self.m == 'r': raise OSError('not writable')
    def read(self, n=-1):
        self._ok(True)
        t = FILES[self.path][self.pos:]
        if n is not None and n >= 0: t = t[:n]
        self.pos += len(t); return t
    def readline(self):
        self._ok(True)
        t = FILES[self.path]; i = t.find(chr(10), self.pos)
        e = len(t) if i < 0 else i + 1
        r = t[self.pos:e]; self.pos = e; return r
    def readlines(self): return list(self)
    def __iter__(self): return self
    def __next__(self):
        r = self.readline()
        if not r: raise StopIteration
        return r
    def write(self, s):
        self._ok(False)
        if not isinstance(s, str): raise TypeError('write() argument must be str, not ' + type(s).__name__)
        FILES[self.path] += s; return len(s)
    def writelines(self, ls):
        for x in ls: self.write(x)
    def flush(self): pass
    def close(self): self.closed = True
    def __enter__(self): return self
    def __exit__(self, *a): self.close()

def _open(path, mode='r', *a, **k): return _File(str(path), mode)

class _Mod: pass

class _Resp:
    def __init__(self, code, body): self.status_code, self._b, self.text = code, body, _json.dumps(body); self.ok = code < 400
    def json(self): return _json.loads(self.text)
    def raise_for_status(self):
        if not self.ok: raise requests.HTTPError('%s error' % self.status_code)
class _RequestError(OSError): pass
class _HTTPError(_RequestError): pass
class _Timeout(_RequestError): pass
class _ConnectionError(_RequestError): pass
requests = _Mod()
requests.__name__ = 'requests'
requests.RequestException, requests.HTTPError, requests.Timeout, requests.ConnectionError = _RequestError, _HTTPError, _Timeout, _ConnectionError
requests.exceptions = requests
requests.count = 0
requests.flaky = 0
def _reset(): requests.count = 0; requests.flaky = 0
def _get(url, timeout=None, **k):
    requests.count += 1
    if not url.startswith('https://practice.test/'):
        raise _ConnectionError('This page only has a practice internet. Try https://practice.test/fact')
    p = url[len('https://practice.test/'):]
    if p == 'fact': return _Resp(200, {'fact': 'range(5) gives five numbers, 0 to 4.'})
    if p == 'busy': return _Resp(429, {'error': 'Too many requests'})
    if p == 'flaky':
        requests.flaky += 1
        if requests.flaky % 3: return _Resp(429, {'error': 'Too many requests'})
        return _Resp(200, {'fact': 'It worked on the third try.'})
    if p.startswith('weather/'):
        city = p[8:]
        if city == 'lagos': return _Resp(200, {'city': 'Lagos', 'temp': 31, 'rain': True})
        if city == 'abuja': return _Resp(200, {'city': 'Abuja', 'temp': 29, 'rain': False})
        if city == 'kano': return _Resp(429, {'error': 'Too many requests'})
        if city == 'jos': raise _Timeout('Read timed out.')
        return _Resp(404, {'error': 'Not found'})
    if p == 'slow': raise _Timeout('Read timed out.')
    return _Resp(404, {'error': 'Not found'})
requests.get, requests.reset = _get, _reset

osmod = _Mod(); osmod.__name__ = 'os'; osmod.environ = {}
osmod.getenv = lambda k, d=None: osmod.environ.get(k, d)
osmod.listdir = lambda p='.': sorted(FILES)
def _remove(p):
    if p not in FILES: raise FileNotFoundError("[Errno 2] No such file or directory: '%s'" % p)
    del FILES[p]
osmod.remove = _remove
osmod.path = _Mod(); osmod.path.__name__ = 'os.path'; osmod.path.exists = lambda p: p in FILES

def _fresh():
    _modules['requests'] = requests; _modules['os'] = osmod; _modules['os.path'] = osmod.path; _modules['requests.exceptions'] = requests

def _near(name, names):
    if len(name) < 2: return None  # any other single letter would look close
    best, score = None, 3
    for n in names:
        if n.startswith('_') or abs(len(n) - len(name)) > 2: continue
        d = list(range(len(n) + 1))
        for i, x in enumerate(name, 1):
            p = d[:]; d = [i] + [0] * len(n)
            for j, y in enumerate(n, 1): d[j] = min(p[j] + 1, d[j-1] + 1, p[j-1] + (x != y))
        if d[-1] < score and d[-1] < max(2, len(name) // 2 + 1): best, score = n, d[-1]
    return best

# Libraries that come with Python on any computer, but aren't in pylib.js. Take one off this list if you add it there.
LEFT_OUT = """abc argparse array ast asyncio base64 bisect calendar cmath collections colorsys concurrent configparser
contextlib copy csv dataclasses datetime decimal difflib email fractions functools getpass glob graphlib hashlib heapq
html http inspect io itertools logging multiprocessing operator pathlib pickle platform pprint queue secrets shutil
socket sqlite3 statistics string struct subprocess tempfile textwrap threading time timeit tkinter tomllib traceback
turtle typing unittest urllib uuid warnings webbrowser xml zipfile zlib zoneinfo""".split()

def _message(e, ns):
    m = str(e)
    if isinstance(e, KeyError) and e.args: m = repr(e.args[0])
    if isinstance(e, TypeError):
        r = _re.match("unsupported operand type.s. for .: 'str' and '(.+)'", m)
        if r and '+' in m: m = 'can only concatenate str (not "%s") to str' % r.group(1)
    if isinstance(e, ModuleNotFoundError) and (e.name or '').split('.')[0] in LEFT_OUT:
        m += ". It's a real part of Python, but this small editor leaves it out. It works in Python on your own computer."
    if m == 'string indices must be integers': m += ", not 'str'"
    if isinstance(e, AttributeError) and isinstance(e.obj, _Mod): m = m.replace("'_Mod' object", "module '%s'" % e.obj.__name__)
    if 'Did you mean' not in m:
        r = _re.match("cannot import name '(.+)' from '(.+)'", m) if isinstance(e, ImportError) else None
        name, there = (r.group(1), _modules.get(r.group(2))) if r else (e.name, e.obj) if isinstance(e, AttributeError) else (None, None)
        try: n = name and there is not None and _near(name, dir(there))
        except Exception: n = None  # their own class can break dir()
        if n: m += ". Did you mean: '%s'?" % n
    if isinstance(e, NameError) and 'Did you mean' not in m:
        r = _re.match("name '(.+)' is not defined", m)
        if r:
            n = _near(r.group(1), [k for k in ns] + dir(__builtins__))
            if n: m = m.rstrip('.') + ". Did you mean: '%s'?" % n
    return m

def _say(s): w.pyout(s + chr(10))

def _error(e, src, ns):
    lines = src.split(chr(10))
    if isinstance(e, SyntaxError):
        n = min(e.lineno or 1, len(src.splitlines()) or 1); m = str(e.msg)  # never a line after the last one
        line = lines[n-1] if 0 < n <= len(lines) else ''
        for i, l in enumerate(lines, 1):
            q = None; k = 0
            if chr(34)*3 in src or chr(39)*3 in src or m.startswith(('unexpected indent', 'unindent')): break
            while k < len(l):
                c = l[k]
                if q:
                    if c == chr(92): k += 1
                    elif c == q: q = None
                elif c in chr(34) + chr(39): q = c
                elif c == '#': break
                k += 1
            if q:
                m = 'unterminated string literal (detected at line %d)' % i; n = i; line = l; break
        _say('  File "main.py", line %d' % n); _say('    ' + line.strip()); _say(type(e).__name__ + ': ' + m); return
    _say('Traceback (most recent call last):')
    tb = e.__traceback__
    seen = []
    while tb:
        f = tb.tb_frame.f_code
        if f.co_filename == 'main.py': seen.append((tb.tb_lineno, f.co_name))
        tb = tb.tb_next
    for n, name in seen[-6:]:
        _say('  File "main.py", line %d, in %s' % (n, name))
        if 0 < n <= len(lines): _say('    ' + lines[n-1].strip())
    m = _message(e, ns)
    _say(type(e).__name__ + (': ' + m if m else ''))

class _NoQuestion(BaseException): pass

def _flat(s): return ' '.join(str(s).lower().split())

def _asked(cards, shown):
    """Which card is being asked? The last question on the screen. If two end together, the longer one."""
    shown = _flat(shown); best = None
    for i, c in enumerate(cards if isinstance(cards, list) else []):
        q = _flat(c['q']) if isinstance(c, dict) and 'q' in c and 'a' in c else ''
        at = shown.rfind(q) if q else -1
        if at >= 0 and (best is None or (at + len(q), len(q)) > best[0]): best = ((at + len(q), len(q)), i)
    return None if best is None else best[1]

def _program(src, answers, files, env, auto=False):
    """Runs one program. Returns (namespace, state)."""
    FILES.clear(); FILES.update(files); _reset(); _fresh()
    osmod.environ.clear(); osmod.environ.update(env)
    it = iter(answers)
    ns = {'__name__': '__main__', 'open': _open}
    missed = []; read = 0; lost = 0; found = False
    def _input(prompt=''):
        nonlocal read, lost, found
        w.pyout(str(prompt))
        if auto:
            # Answer like a person would, from everything shown since the last answer.
            i = _asked(ns.get('cards'), w.pyget()[read:]); r = ''
            if i is None:
                lost += 1
                if lost == 30: raise _NoQuestion()
            else:
                lost = 0; found = True; r = ns['cards'][i]['a']
                if auto == 'cards-miss' and i < 2 and i not in missed: missed.append(i); r = 'not this'
            _say(r); read = len(w.pyget()); return r
        for v in it:
            _say(v); return v
        raise _NeedInput()
    ns['input'] = _input
    try:
        exec(compile(src, 'main.py', 'exec'), ns)
        for k in list(ns):
            if k.startswith('test_') and callable(ns[k]):
                try: ns[k](); _say('PASSED  ' + k)
                except BaseException as e:
                    _say('FAILED  ' + k + '  ' + type(e).__name__ + (': ' + _message(e, ns) if str(e) else ''))
    except _NeedInput: return ns, 'input'
    except _NoQuestion: return ns, 'hidden'
    except SystemExit: return ns, 'ok'
    except BaseException as e:
        _error(e, src, ns); return ns, 'error'
    return ns, 'hidden' if lost and not found and ns.get('cards') else 'ok'

def _entry(kind, payload):
    d = _json.loads(payload)
    if kind == 'run':
        ns, state = _program(d['src'], d['in'], d['files'], {})
        w.pyresult = _json.dumps({'state': state, 'files': FILES})
        return
    # check: every test is [inputs, code, files, env]
    for t in d['tests']:
        ins, code = t[0], t[1]
        w.pyclear()
        ns, state = _program(d['src'], [] if isinstance(ins, str) else ins, t[2] if len(t) > 2 else {}, t[3] if len(t) > 3 else {}, ins if isinstance(ins, str) else False)
        out = w.pyget()
        fail = None
        if state == 'error': fail = 'It stopped with an error: ' + out.strip().split(chr(10))[-1]
        elif state == 'input': fail = 'It asked for more answers than expected. Count your input lines.'
        elif state == 'hidden': fail = "Your program asked for an answer, but I couldn't see a question from your cards on the screen. Show the card's q before you ask."
        else:
            tns = dict(ns=ns, out=out, src=d['src'], files=FILES, requests=requests, ZeroDivisionError=ZeroDivisionError)
            try: exec(code, tns)
            except AssertionError as e: fail = str(e) or 'Not quite yet.'
            except BaseException as e: fail = 'It stopped with an error: ' + type(e).__name__ + ': ' + str(e)
        if fail:
            w.pyresult = _json.dumps({'ok': False, 'why': fail, 'in': ins if isinstance(ins, list) and len(ins) < 6 else []}); return
    w.pyresult = _json.dumps({'ok': True})
w.pyentry = _entry
`;
self.pyclear = () => {
  buf = '';
};
self.pyget = () => buf;
// Brython turns `assert test, message` into one call given both parts, so the message was worked out even when the test
// passed, and could crash a right answer. Now the message is only reached when the test fails.
const { Assert } = __BRYTHON__.ast;
const write = Assert.prototype.to_js;
Assert.prototype.to_js = function (scopes) {
  if (__BRYTHON__.is_none(this.msg)) return write.call(this, scopes);
  const part = (node, js) => ({ value: Object.create(node, { to_js: { value: (s) => js(node.to_js(s)) } }) });
  const test = part(this.test, (js) => `$B.passed = $B.$bool(${js})`);
  const msg = part(this.msg, (js) => `$B.passed || (${js})`);
  return write.call(Object.create(this, { test, msg }), scopes);
};
let boot = null;
try {
  __BRYTHON__.runPythonSource(RUNNER, 'runner');
} catch (x) {
  boot = String((x && x.args) || x);
}
const show = (x) => {
  try {
    return JSON.stringify(x.args || x.message || String(x));
  } catch (e) {
    return String(x);
  }
};
onmessage = (e) => {
  const { id, kind, data } = e.data;
  buf = '';
  self.pyresult = '';
  // The same seed gives the same dice when a program is replayed after each typed answer.
  self.pyrand = data.seed ? seeded(data.seed) : Math.random;
  try {
    self.pyentry(kind, JSON.stringify(data));
    postMessage({ id, out: buf, res: JSON.parse(self.pyresult || '{}') });
  } catch (x) {
    postMessage({
      id,
      out: buf,
      res: kind === 'check' ? { ok: false, why: 'It stopped: ' + show(x) } : { state: 'error', files: data.files },
      err: show(x),
    });
  }
};
postMessage({ ready: true, boot });
