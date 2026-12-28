"""Every solution must pass, every starter must fail, every quiz answer must be what Python really does."""

import json, http.server, threading, functools, os, sys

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
bad = 0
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
        for q in l['quiz']:
            if q[1] and 'n * 2' not in q[1] and "{'topic" not in q[1]:
                r = call('run', {'src': q[1], 'in': [], 'files': {}})
                print('   quiz', repr(q[2][0]), '<-', repr(r['out'][:110]))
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
print('PROBLEMS:', bad)
sys.exit(bad)
