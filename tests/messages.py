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
    here = [m for m in LEFT_OUT if NOTE not in run(f'import {m}')]
    need(LEFT_OUT and not here, f'none of them is in the editor {here}')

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
