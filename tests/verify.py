"""Every solution must pass, every starter must fail, every quiz answer must be what Python really does."""

import json, http.server, threading, functools, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright

D = json.load(open(os.path.join(ROOT, 'tests', 'lessons.json')))
L, P = D['L'], D['P']


class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a):
        pass


srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
JS = """()=>new Promise(r=>{let n=0,cb={};const mk=()=>new Promise(k=>{const w=new Worker('py.js');w.onmessage=e=>{if(e.data.ready)k(w);else{cb(e.data)}}});
window.call=async(kind,data)=>{window.W=window.W||await mk();return new Promise(k=>{const t=setTimeout(()=>{W.terminate();window.W=null;k({out:'TIMEOUT',res:{ok:false,why:'TIMEOUT'}})},6000);cb=d=>{clearTimeout(t);k(d)};W.postMessage({id:++n,kind,data})})};r()})"""


def wordings(parts):
    """The ways a quiz option may describe what appeared, in order."""
    if not parts:
        return {'Nothing', 'Nothing at all'}
    *some, last = parts
    if not some:
        return {'An error' if last == 'an error' else last, 'Only ' + last}
    return {', '.join(some) + ', then ' + last} | ({some[0] + ' and ' + last} if len(some) == 1 else set())


def truths(ask, code):
    """Runs a quiz question's code and returns every option that would be right, or None if we can't tell."""
    if ask == 'Is this valid JSON?':
        try:
            json.loads(code)
            return {'Yes'}
        except ValueError:
            return {'No, JSON needs double quotes'} if "'" in code else set()
    typed = re.findall(r'Someone types (\S+)\.', ask)
    had = re.search(r'^(\S+) has (\d+) lines\.', ask)
    r = call('run', {'src': code, 'in': typed, 'files': {had[1]: 'x\n' * int(had[2])} if had else {}})
    if had:
        n = r['res']['files'][had[1]].count('\n')
        return {f'{n} lines' if n else 'Nothing'}
    if ask == 'What does the file look like after this?':
        (text,) = r['res']['files'].values()
        rows = text.splitlines()
        return {f'{text}, on one line' if len(rows) == 1 else ' and '.join(rows) + ', on two lines'}
    if not ask.endswith(('What does this show?', 'What happens here?')):
        return None
    if r['out'] == 'TIMEOUT' or 'too much output' in (r.get('err') or ''):
        return {'It never stops'}
    shown = re.split(r'^(?:Traceback \(most|  File ")', r['out'], flags=re.M)[0]
    parts = [x.strip() for x in shown.splitlines()][len(typed) :]  # the first lines are the question and what was typed
    return wordings(parts + ['an error'] * (r['res']['state'] == 'error'))


bad = ran = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto(f'http://127.0.0.1:{srv.server_port}/lessons.js')
    pg.evaluate(JS)
    call = lambda k, d: pg.evaluate('([k,d])=>call(k,d)', [k, d])
    for l in L:
        for e in l['ex']:
            good = call('check', {'src': e['a'], 'tests': e['T']})
            st = call('check', {'src': e['s'], 'tests': e['T']})
            run = call('run', {'src': e['a'], 'in': e.get('i', []), 'files': e.get('F', {})})
            ok = good['res'].get('ok') and not st['res'].get('ok') and run['res']['state'] == 'ok'
            bad += not ok
            print(
                'OK ' if ok else 'BAD',
                l['id'],
                e['k'],
                '' if good['res'].get('ok') else 'SOLUTION: ' + str(good),
                '| starter:',
                st['res'].get('why'),
                '' if run['res']['state'] == 'ok' else run,
            )
        for ask, code, options, _ in l['quiz']:
            if not code:
                continue
            true = truths(ask, code)
            # "Only an error, no A" says the same as "Only an error"
            right = [o for o in options if o.split(', no ')[0] in (true or ())]
            ok = right == options[:1]
            ran += 1
            bad += not ok
            why = f'| {ask} It would be right to say: {true or "not sure, so teach truths() this question"}'
            print('OK ' if ok else 'BAD', l['id'], 'quiz', repr(options[0]), '' if ok else why)
        r = call('run', {'src': l['see'], 'in': [], 'files': {}})
        o = l['frames'][-1]['o']
        same = r['out'] == o or bool(l['frames'][-1]['e'])
        bad += not same
        print('   see', 'same as real Python' if same else ('DIFF', r['out'], o))
    for e in P:
        good = call('check', {'src': e['a'], 'tests': e['T']})
        st = call('check', {'src': e['s'], 'tests': e['T']})
        run = call('run', {'src': e['a'], 'in': e.get('i', []), 'files': e.get('F', {})})
        ok = good['res'].get('ok') and not st['res'].get('ok') and run['res']['state'] in ('ok', 'input')
        bad += not ok
        print(
            'OK ' if ok else 'BAD',
            'project',
            e['id'],
            '' if good['res'].get('ok') else 'SOLUTION: ' + str(good),
            '| starter:',
            st['res'].get('why'),
        )
    b.close()
rest = sum(len(l['quiz']) for l in L) - ran
print(f'{ran} quiz answers checked by running their code. {rest} have no code, so a person has to read them.')
print('PROBLEMS:', bad)
sys.exit(bad)
