"""The page has to work for someone on a tired phone with a weak signal. This checks that, so nobody has to remember to."""

import functools, gzip, http.server, json, os, sys, threading
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIRST_PAGE_KB, PYTHON_KB = 130, 340  # sizes after compression; raise one only with a reason in the commit
sent = []


class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a):
        pass

    def do_GET(s):
        p = s.translate_path(s.path.split('?')[0])
        if not os.path.isfile(p):
            s.send_error(404)
            return
        raw = open(p, 'rb').read()
        b = raw if p.endswith('.woff2') else gzip.compress(raw)
        sent.append((os.path.basename(p), len(b)))
        s.send_response(200)
        s.send_header('Content-Type', s.guess_type(p))
        s.send_header('Content-Length', str(len(b)))
        if b is not raw:
            s.send_header('Content-Encoding', 'gzip')
        s.end_headers()
        try:
            s.wfile.write(b)
        except ConnectionError:
            pass  # the browser moved on before it finished


srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
U = f'http://127.0.0.1:{srv.server_port}/index.html'
bad = 0


def need(ok, what):
    global bad
    bad += not ok
    print('OK ' if ok else 'BAD', what)


CHECK = r"""()=>{const o=[],q=s=>[...document.querySelectorAll(s)].filter(e=>e.offsetParent);
q('input,textarea').forEach(e=>e.labels?.length||e.getAttribute('aria-label')||o.push('no label: '+e.id));
q('button,a').forEach(e=>e.innerText.trim()||e.getAttribute('aria-label')||o.push('no name: '+e.outerHTML.slice(0,60)));
q('button,.btn,summary').forEach(e=>e.getBoundingClientRect().height<43.5&&o.push('too small to tap: '+e.innerText.slice(0,30)));
const rgb=c=>(c.match(/[\d.]+/g)||[]).map(Number),mix=(a,b)=>{const t=a[3]??1;return [0,1,2].map(i=>a[i]*t+b[i]*(1-t))};
const back=e=>{const c=[];for(;e;e=e.parentElement){const b=rgb(getComputedStyle(e).backgroundColor);if((b[3]??1)>0){c.push(b);if((b[3]??1)===1)break}}return c.reverse().reduce((x,y)=>mix(y,x),[255,255,255])};
const lum=c=>{const [r,g,b]=c.map(v=>(v/=255)<=.03928?v/12.92:((v+.055)/1.055)**2.4);return .2126*r+.7152*g+.0722*b};
q('h1,h2,h3,h4,p,li,a,button,small,span,b,dt,dd,label,code,summary,em').forEach(e=>{if(![...e.childNodes].some(n=>n.nodeType===3&&n.data.trim())||e.closest(':disabled,[aria-hidden=true]'))return;const s=getComputedStyle(e),bg=back(e),x=lum(mix(rgb(s.color),bg)),y=lum(bg),v=(Math.max(x,y)+.05)/(Math.min(x,y)+.05),big=parseFloat(s.fontSize)>=24||(parseFloat(s.fontSize)>=18.6&&+s.fontWeight>=700);if(v<(big?3:4.5))o.push(`hard to read (${v.toFixed(1)}): ${e.innerText.trim().slice(0,30)}`)});
if(q('h1').length!==1)o.push('needs one h1');if(document.documentElement.scrollWidth>innerWidth)o.push('scrolls sideways');return o}"""
with sync_playwright() as p:
    b = p.chromium.launch()
    c = b.new_context(viewport={'width': 360, 'height': 740}, is_mobile=True, has_touch=True)
    g = c.new_page()
    outside, errors = [], []
    g.on(
        'request',
        lambda r: U.rsplit('/', 1)[0] in r.url or r.url.startswith(('blob:', 'data:')) or outside.append(r.url),
    )
    g.on('pageerror', lambda e: errors.append(str(e)))
    g.on('console', lambda m: m.type == 'error' and errors.append(m.text))
    g.goto(U)
    g.wait_for_timeout(700)
    kb = sum(n for _, n in sent) / 1024
    need(kb <= FIRST_PAGE_KB, f'first page is {kb:.0f} KB, limit {FIRST_PAGE_KB}')
    need(not any('brython' in f for f, _ in sent), 'Python is not downloaded until someone opens an editor')
    sent.clear()
    g.goto(U + '#run')
    g.fill('#lab-code', 'print("Lesson 1")\nprint("I can read errors")\nprint("done")')
    g.click('#lab [data-run]')
    g.locator('.tout', has_text='done').wait_for()
    kb = sum(n for f, n in sent if f in ('py.js', 'brython.min.js', 'pylib.js')) / 1024
    need(0 < kb <= PYTHON_KB, f'Python is {kb:.0f} KB, limit {PYTHON_KB}')
    g.evaluate("()=>{const b=document.querySelector('[data-check]');b.click();b.click();b.click()}")
    g.wait_for_selector('text=It passes')
    need(
        g.evaluate("Object.values(JSON.parse(localStorage['learning-space-v1']).days)[0].length") == 1,
        'three fast taps on Check count once',
    )
    ids = g.evaluate(
        "[...LESSONS.map(l=>l.id),...PROJECTS.map(p=>'project-'+p.id),'lessons','projects','words','terminal','post']"
    )
    titles = set()
    wrong = 0
    for scheme in ('light', 'dark'):
        g.emulate_media(color_scheme=scheme)
        for h in ids:
            g.goto(U + '#' + h)
            g.wait_for_timeout(60)
            found = g.evaluate(CHECK)
            titles.add(g.title())
            if found:
                wrong += 1
                print('   ', scheme, h, found)
    need(not wrong, f'{len(ids)} pages, light and dark: labels, names, tap size, contrast and sideways scrolling')
    need(len(titles) == len(ids), 'every page has its own title')
    g.goto(U + '#no-such-page')
    need('nothing at this address' in g.inner_text('main'), 'a wrong address says so')
    # someone types code where their name should go
    nasty = '<img src=x onerror=alert(1)>'
    lessons = g.evaluate("LESSONS.map(l => l.id)")
    boxes = [f'{l}.{i}' for l in lessons for i in range(3)] + g.evaluate("PROJECTS.map(p => 'project.' + p.id)")
    today = g.evaluate("new Date().toLocaleDateString('en-CA')")
    saved = dict(
        name=nasty,
        repo=nasty,
        pad=nasty,
        hard={today: nasty},
        days={today: ['run.0']},
        say={l: nasty for l in lessons},
        ex={e: dict(code=nasty) for e in boxes},
    )
    saved['ex']['run.0'] = dict(ok=True, code=nasty, best=nasty)
    v = b.new_context().new_page()
    v.add_init_script(f"localStorage['learning-space-v1'] ||= {json.dumps(json.dumps(saved))}")
    hurt = []
    for h in ids:
        v.goto(U + '#' + h)
        v.wait_for_timeout(40)
        if v.locator('img[src=x]').count():
            hurt.append(h)
    need(not hurt and nasty in v.input_value('#ptext'), f'code typed as text stays text {hurt}')
    # two tabs: work done in one must survive using the other
    two = b.new_context()
    one, other = two.new_page(), two.new_page()
    one.goto(U + '#run')
    other.goto(U + '#run')
    other.fill('#lab-code', 'print("Lesson 1")\nprint("I can read errors")\nprint("done")')
    other.click('[data-check]')
    other.wait_for_selector('text=It passes')
    one.wait_for_timeout(200)
    one.fill('#lab-code', 'print("first tab")')
    one.fill('#say', 'typed in the first tab')
    one.wait_for_timeout(600)
    one.close()
    kept = other.evaluate("JSON.parse(localStorage['learning-space-v1'])")
    need(
        kept['ex'].get('run.0', {}).get('ok') and kept['say'].get('run') and 'first tab' in kept['ex']['run.0']['code'],
        'two open tabs keep each other\'s work',
    )
    # saved data that is damaged must not lock anyone out
    broken = []
    for junk in (
        '{',
        'null',
        '[]',
        '"x"',
        json.dumps(dict(ex=None, days={'2026-01-01': 5}, last='x', say=3, lvl=9, files=[])),
        json.dumps(dict(ex={'run.0': None}, days=None, last={'id': 'gone', 'ex': 7}, mode='x')),
    ):
        q = b.new_context().new_page()
        fails = []
        q.on('pageerror', lambda e: fails.append(str(e)))
        q.add_init_script(f"localStorage['learning-space-v1']={json.dumps(junk)}")
        for h in ('lessons', 'run', 'post', 'project-board'):
            q.goto(U + '#' + h)
            q.wait_for_timeout(60)
            q.locator('h1').count() or fails.append('blank ' + h)
        if fails:
            broken.append((junk[:40], fails[0][:90]))
    need(not broken, f'damaged saved data never stops the site opening {broken}')
    head = g.evaluate(
        "['link[rel=icon]','meta[name=description]','meta[property=\"og:image\"]','meta[http-equiv]'].filter(s=>!document.querySelector(s))"
    )
    need(not head, f'icon, description, link picture and security policy are there {head}')
    need(
        all(
            os.path.exists(os.path.join(ROOT, f))
            for f in ('404.html', 'icon.svg', 'docs/share.png', 'docs/icon-180.png')
        ),
        'not-found page and pictures exist',
    )
    need(not outside, f'no requests to anyone else\'s server {outside[:2]}')
    need(not errors, f'no page errors {errors[:2]}')
    # things going wrong
    g = b.new_context().new_page()
    g.route('**/brython*', lambda r: r.abort())
    g.goto(U + '#run')
    g.wait_for_timeout(500)
    g.click('#lab [data-run]')
    g.locator('.tout', has_text='did not load').wait_for()
    need(True, 'says so when Python cannot be downloaded')
    g = b.new_context().new_page()
    g.add_init_script("Storage.prototype.setItem=()=>{throw new Error('full')}")
    g.goto(U + '#run')
    need(g.is_visible('#lost'), 'warns people when their work is not being saved')
    g = b.new_context().new_page()
    g.add_init_script(
        "const W=Worker;window.Worker=class{constructor(...a){setTimeout(()=>{const w=new W(...a);w.onmessage=e=>this.onmessage(e);w.onerror=e=>this.onerror(e);this.w=w},1500)}postMessage(m){this.w.postMessage(m)}terminate(){this.w?.terminate()}}"
    )
    g.goto(U + '#run')
    g.click('#lab [data-run]')
    need('Loading Python' in g.inner_text('.tout'), 'explains the wait on a slow connection')
    # Start over must never lose someone's work
    for page, first in (('run', 'print("Lesson 1)'), ('project-board', '')):
        g = b.new_context(viewport={'width': 360, 'height': 600}).new_page()
        g.goto(U + '#' + page)
        back = g.get_by_role('button', name='Bring my code back')
        code = lambda: g.input_value('#lab-code')
        g.click('[data-reset]')
        nothing_yet = not back.is_visible()
        g.fill('#lab-code', 'print("old work")')
        g.evaluate("document.querySelector('#lab').scrollIntoView()")
        g.click('[data-reset]')
        cleared = code().startswith(first) and 'old work' not in code()
        offered = back.is_visible() and g.evaluate(
            "document.querySelector('[data-back]').getBoundingClientRect().bottom <= innerHeight"
        )
        if offered:
            g.fill('#lab-code', 'print("new work")')
            g.click('[data-hint]')
            back.click()
            returned = 'old work' in code()
            back.click()
            swapped = 'new work' in code()
            back.click()
            g.wait_for_timeout(600)
            g.reload()
        need(
            nothing_yet and cleared and offered and returned and swapped and 'old work' in code(),
            f'Start over can be undone, and typing something new first loses nothing ({page})',
        )
    b.close()
print('PROBLEMS:', bad)
sys.exit(bad)
