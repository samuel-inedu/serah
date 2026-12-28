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

    lies = [m for m in LEFT_OUT if m not in sys.stdlib_module_names]
    need(LEFT_OUT and not lies, f'every library on the list really comes with Python {lies}')
    # Python only works out an assert's message when the check fails. Ours has to, or a right answer can crash.
    for src, want in (
        ('d = {}\nassert True, d["nope"]\nprint("fine")', 'fine'),
        ('bad = []\nassert not bad, bad[0]\nprint("fine")', 'fine'),
        ('def why():\n    print("worked out")\nassert 1, why()\nprint("fine")', 'fine'),
        ('bad = [7]\nassert not bad, bad[0]', 'AssertionError: 7'),
        ('assert 1 == 2, "they differ"', 'AssertionError: they differ'),
        ('assert []', 'AssertionError'),
        ('assert 0, 1 / 0', 'ZeroDivisionError: division by zero'),
        ('class A:\n    def __len__(self): return 0\nassert A(), "empty"', 'AssertionError: empty'),
        ('def ok(x):\n    assert x, "inside"\n    return x\nassert ok(1) == 2, f"got {ok(1)}"', 'AssertionError: got 1'),
        ('def g():\n    assert (yield 1), "nothing sent"\n    yield 2\ni = g()\nprint(next(i), i.send(5))', '1 2'),
        ('x = [1]\nassert (n := len(x)) == 1 and x, n\nprint(n)', '1'),
    ):
        got = run(src).split('\n')
        need(got == [want] or (len(got) > 1 and got[-1] == want and 'Error' in want), f'{src!r}: {got[-1]}')

    here = [m for m in LEFT_OUT if NOTE not in run(f'import {m}')]
    need(LEFT_OUT and not here, f'none of them is in the editor {here}')

    why = g.evaluate(SEND, ['check', {'src': 'import time', 'tests': [[[], 'pass']]}])['res'].get('why', '')
    need("No module named 'time'" in why and NOTE in why, 'Check my answer says so too')
    b.close()
print('PROBLEMS:', bad)
sys.exit(bad)
