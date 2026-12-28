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

    for src, want in (
        ('from random import randit', "ImportError: cannot import name 'randit' from 'random'. Did you mean: 'randint'?"),
        ('from random import (\n  choice,\n  shufle as s)', "ImportError: cannot import name 'shufle' from 'random'. Did you mean: 'shuffle'?"),
        ('from math import squareroot', "ImportError: cannot import name 'squareroot' from 'math'"),
        ('from json import lods', "ImportError: cannot import name 'lods' from 'json'. Did you mean: 'loads'?"),
        ('from requests import gett', "ImportError: cannot import name 'gett' from 'requests'. Did you mean: 'get'?"),
        ('import random\nrandom.randit(1, 2)', "AttributeError: module 'random' has no attribute 'randit'. Did you mean: 'randint'?"),
        ('"hi".uper()', "AttributeError: 'str' object has no attribute 'uper'. Did you mean: 'upper'?"),
        ('import math\nmath.squareroot(4)', "AttributeError: module 'math' has no attribute 'squareroot'"),
        ('import json.nothing', "ModuleNotFoundError: No module named 'json.nothing'"),
        ('from maths import sqrt', "ModuleNotFoundError: No module named 'maths'"),
        ('raise ModuleNotFoundError("my own")', 'ModuleNotFoundError: my own'),
        ('raise ImportError("my own")', 'ImportError: my own'),
        ('class A:\n    def __dir__(self): return 1 / 0\nA().foo', "AttributeError: 'A' object has no attribute 'foo'"),
        ('raise AttributeError("my own")', 'AttributeError: my own'),
        ('try:\n    from math import nope\nexcept ImportError as e:\n    print(e)', "cannot import name 'nope' from 'math'"),
        ('from math import sqrt as s, floor\nprint(s(9), floor(2.5))', '3.0 2'),
        # One letter is never a misspelling of another. Here `self.` is what's missing.
        ('class Card:\n    def __init__(self, q, a):\n        self.q = q\n        a = a\nprint(Card(1, 2).a)', "AttributeError: 'Card' object has no attribute 'a'"),
        ('a = 3\nb = 4\nprint(c)', "NameError: name 'c' is not defined"),
        ('import os\nos.enviro', "AttributeError: module 'os' has no attribute 'enviro'. Did you mean: 'environ'?"),
        ('import requests.exceptions\nprint("fine")', 'fine'),
        ('import requests\nrequests.gett("x")', "AttributeError: module 'requests' has no attribute 'gett'. Did you mean: 'get'?"),
        ('import os\nos.path.exist("x")', "AttributeError: module 'os.path' has no attribute 'exist'. Did you mean: 'exists'?"),
        ('import os.path\nprint(os.path.exists("x"))', 'False'),
    ):
        last = run(src).split('\n')[-1]
        need(last == want, f'{src!r}: {last}')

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

    why = g.evaluate(SEND, ['check', {'src': 'import time', 'tests': [[[], 'pass']]}])['res'].get('why', '')
    need("No module named 'time'" in why and NOTE in why, 'Check my answer says so too')

    # Our checks answer a learner's quiz like a person would, from what's on the screen. A quiz that works has to pass.
    g.add_script_tag(url='lessons.js')
    ASK = 'input(card["q"] + " ")'
    SHOW = {
        'inside input': ASK,
        'with print': '(print(card["q"]), input("> "))[1]',
        'with nothing in input': '(print("Question:", card["q"]), input())[1]',
        'in capitals': 'input(card["q"].upper() + " ")',
        'over two lines': 'input(card["q"].replace(" ", chr(10), 1) + " ")',
    }
    for name, find in (
        ('quiz project', 'PROJECTS.find(p => p.id == "quizgame")'),
        ('lesson 5', 'LESSONS.find(l => l.id == "collections").ex.find(e => e.a.includes("Score:"))'),
    ):
        job = g.evaluate(find)
        need(job['a'].count(ASK) == 1, f'{name}: the given answer asks with {ASK}')

        def check(src):
            r = g.evaluate(SEND, ['check', {'src': src, 'tests': job['T']}])['res']
            return 'passes' if r['ok'] else r['why']

        for how, code in SHOW.items():
            got = check(job['a'].replace(ASK, code))
            need(got == 'passes', f'{name}, question shown {how}: {got}')
        # The first question is also part of the second one, so the answer has to come from the whole question.
        alike = 'cards[0]["q"] = "What is a list"\ncards[1]["q"] = "What is a list index?"\n'
        got = check(job['a'].replace(']\n', ']\n' + alike, 1).replace(ASK, SHOW['with print']))
        need(got == 'passes', f'{name}, two questions that look alike: {got}')
        got = check(job['a'].replace('card["a"]', '"text"'))
        need(got != 'passes', f'{name}, a quiz that marks answers wrongly fails: {got}')
        got = check(job['a'].replace(ASK, 'input("> ")'))
        need("couldn't see" in got, f'{name}, a quiz that never shows its question is told so: {got}')
    b.close()
print('PROBLEMS:', bad)
sys.exit(bad)
