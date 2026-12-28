"""Python must never ask the network for a library we don't have. Each try is a wasted trip on a weak signal,
and enough slow ones run past the 5 second limit, so people are told they wrote an endless loop."""

import functools, http.server, os, sys, threading
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROGRAM = """import json, math, random, re, sys
print(json.loads(json.dumps({"cards": [1, 2.5, None, True]})))
print(math.sqrt(16), re.findall("[0-9]+", "a1b22"), random.randint(3, 3))
try:
    json.loads("{oops")
except json.JSONDecodeError as e:
    print(e)
print("finished")"""
EXPECTED = """{'cards': [1, 2.5, None, True]}
4.0 ['1', '22'] 3
Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
finished"""


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a):
        pass


srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
U = f'http://127.0.0.1:{srv.server_port}/'
bad = 0


def need(ok, what):
    global bad
    bad += not ok
    print('OK ' if ok else 'BAD', what)


with sync_playwright() as p:
    b = p.chromium.launch()
    g = b.new_page()
    asked, missing = [], []
    g.on('response', lambda r: (missing if r.status >= 400 else asked).append(r.url.split('?')[0].replace(U, '')))
    g.goto(U + 'index.html#run')
    g.fill('#lab-code', PROGRAM)
    g.click('#lab [data-run]')
    g.locator('.tout', has_text='finished').wait_for()
    out = g.inner_text('.tout')
    need('pylib.js' in asked, 'the test really did see Python being downloaded')
    need(not missing, f'starting Python asks for no missing files {missing}')
    need(EXPECTED in out, 'json, math, random and re give the right answers' + ('' if EXPECTED in out else ': ' + out))
    for name in ('numpy', 'datetime', 'numpy.linalg'):
        top = name.split('.')[0]
        g.fill('#lab-code', f'print("trying {name}")\nimport {name}')
        g.click('#lab [data-run]')
        g.locator('.tout', has_text=f'trying {name}').wait_for()
        need(f"No module named '{top}'" in g.inner_text('.tout'), f'import {name} says it is not here')
    need(not missing, f'a library we do not have is never looked for on the network {missing}')
    b.close()
print('PROBLEMS:', bad)
sys.exit(bad)
