"""When a program stops, the message has to be true. A beginner believes it."""

import functools, http.server, os, re, sys, threading
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTE = "It's a real part of Python"
found = re.search(r'LEFT_OUT = """(.*?)"""', open(os.path.join(ROOT, 'py.js'), encoding='utf-8').read(), re.S)
LEFT_OUT = found.group(1).split() if found else []


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a):
        pass


srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
bad = 0


def need(ok, what):
    global bad
    bad += not ok
    print('OK ' if ok else 'BAD', what)


START = "()=>new Promise(k=>{self.w=new Worker('py.js');w.onmessage=e=>k(e.data.boot)})"
SEND = '([kind,data])=>new Promise(k=>{w.onmessage=e=>k(e.data);w.postMessage({id:1,kind,data})})'
with sync_playwright() as p:
    b = p.chromium.launch()
    g = b.new_page()
    g.goto(f'http://127.0.0.1:{srv.server_port}/404.html')
    need(not g.evaluate(START), 'Python starts')
    run = lambda src: g.evaluate(SEND, ['run', {'src': src, 'in': [], 'files': {}}])['out'].strip()

    for src in ('import datetime', 'from datetime import date', 'import time', 'import xml.etree.ElementTree as ET'):
        last = run(src).split('\n')[-1]
        need(last.startswith('ModuleNotFoundError: No module named') and NOTE in last, f'{src}: says it is real')
    for src in ('import maths', 'import numpy', 'import Datetime', 'import datetimes', 'import json.nothing'):
        out = run(src)
        need('No module named' in out and NOTE not in out, f"{src}: keeps Python's normal message")
    need(run('import math, json, random, os, re, sys\nprint("fine")') == 'fine', 'libraries we have still work')

    # Lesson 1 says to go to the line the error names, so it has to be the line real Python names.
    for src in (
        'x = 1\n  y = 2\nprint(x)',
        '  x = 1\nprint(x)',
        'x = 1\n\n# note\n   y = 2\nprint(x)\nprint(x)',
        'def f():\n    a = 1\n      b = 2\n    return a\nf()',
        'x = [1,\n      2]\n  y = 3\nprint(x)',
        'x = 1\n  y = (2\nprint(x)',
        'x = 1\n  y = 2\nprint("a',
        'if True:\n    x = 1\n  y = 2\nprint(x)',
        'if True:\n    x = 1\n   else:\n    x = 2\n',
        'def f():\nprint(1)\n',
        'while True:\n',
        'def f():\n    if True:',
        'if True\n    x = 1\n',
        'x = (1,\n2\nprint(x)\n',
        'x = 1\ny = "a\nprint(y)',
        'print("a"\n',
    ):
        try:
            compile(src, 'main.py', 'exec')
            want = None
        except SyntaxError as e:
            want = [f'File "main.py", line {e.lineno}', e.text.strip(), f'{type(e).__name__}: {e.msg}']
        got = [line.strip() for line in run(src).split('\n')]
        need(got == want, f'{src!r}: {got}' + ('' if got == want else f' but Python says {want}'))

    lies = [m for m in LEFT_OUT if m not in sys.stdlib_module_names]
    need(LEFT_OUT and not lies, f'every library on the list really comes with Python {lies}')
    here = [m for m in LEFT_OUT if NOTE not in run(f'import {m}')]
    need(LEFT_OUT and not here, f'none of them is in the editor {here}')

    why = g.evaluate(SEND, ['check', {'src': 'import time', 'tests': [[[], 'pass']]}])['res'].get('why', '')
    need("No module named 'time'" in why and NOTE in why, 'Check my answer says so too')
    b.close()
print('PROBLEMS:', bad)
sys.exit(bad)
