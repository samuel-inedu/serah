"""Turns the lessons into ../lessons.js. The step-by-step pictures come from really running each program in Python."""

import sys, io, json, os, types, copy, tempfile
from lessons_a import A
from lessons_b import B
from lessons_extra import PIC, CLEAN, P
from lessons_projects import S, WORDS, LESSON_TIME, PLAN, UNDER

ORDER = [l['id'] for l in A + B]
P = sorted(P + S, key=lambda p: ORDER.index(p['after']))
assert [p['after'] for p in P] == ORDER, 'every lesson needs exactly one project'
for p in P:
    p['time'], p['mvp'] = PLAN[p['id']][:2], PLAN[p['id']][2]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(tempfile.mkdtemp())

fake = types.ModuleType('requests')


class R:
    status_code = 200

    def json(self):
        return {'fact': 'range(5) gives five numbers, 0 to 4.'}


fake.get = lambda *a, **k: R()


def show(v):
    if isinstance(v, R):
        return 'response: 200'
    if type(v).__name__ == 'Card':
        return 'Card(' + ', '.join(f'{k}={x!r}' for k, x in vars(v).items()) + ')'
    return repr(v)


def visible(d, objs):
    r = []
    for k, v in d.items():
        if k.startswith('__') or isinstance(v, (types.ModuleType, types.FunctionType, type, io.IOBase)):
            continue
        r.append(
            [
                k,
                show(v),
                objs.setdefault(id(v), len(objs)) if isinstance(v, (list, dict)) and not isinstance(v, str) else None,
            ]
        )
    return r


def trace(src, notes):
    frames, out, keepalive, objs = [], io.StringIO(), [], {}
    seen = {}
    code = compile(src, 'see', 'exec')
    disk = lambda: {f: open(f).read() for f in os.listdir('.')}

    def snap(line, frame, err=None):
        stack = []
        f = frame
        while f and f.f_code.co_filename == 'see':
            if f.f_code.co_name == 'Card':
                f = f.f_back
                continue
            for v in f.f_locals.values():
                keepalive.append(v)
            stack.append([None if f.f_code.co_name == '<module>' else f.f_code.co_name, visible(f.f_locals, objs)])
            f = f.f_back
        n = notes.get(line, '')
        if isinstance(n, list):
            n = n[min(seen.get(line, 0), len(n) - 1)]
        seen[line] = seen.get(line, 0) + 1
        frames.append(dict(l=line, s=stack[::-1], o=out.getvalue(), d=disk(), n=n, e=err))

    pend = []

    def tr(frame, ev, arg):
        if frame.f_code.co_filename != 'see':
            return None
        if ev == 'line' or ev == 'return' or ev == 'exception':
            if pend:  # the previous line has now finished: show the result under it
                pass
        if ev == 'line':
            pend.append((frame.f_lineno, frame))
            flush(frame)
        return tr

    # A frame is drawn when a line FINISHES, so its effect is visible beside its note.
    last = [None]

    def flush(frame):
        line = frame.f_lineno
        if last[0] is not None:
            snap(last[0], frame)
        last[0] = line

    old = sys.stdout
    sys.stdout = out
    err = None
    g = {'__name__': 'see'}
    sys.modules['requests'] = fake
    sys.settrace(tr)
    try:
        exec(code, g)
    except Exception as e:
        err = type(e).__name__ + ': ' + str(e)
    finally:
        sys.settrace(None)
        sys.stdout = old
    n = notes.get(last[0], '')
    if isinstance(n, list):
        n = n[min(seen.get(last[0], 0), len(n) - 1)]
    frames.append(dict(l=last[0], s=[[None, visible(g, objs)]], o=out.getvalue(), d=disk(), n=n, e=err))
    for f in os.listdir('.'):
        os.remove(f)
    r = []
    for f in frames:
        if f['n'] and (not r or f != r[-1]):
            r.append(f)
    return r


L = []
for l in A + B:
    l = copy.deepcopy(l)
    l['frames'] = trace(l['see'], l.pop('notes'))
    l['pic'] = PIC[l['id']]
    l['time'] = LESSON_TIME[l['id']]
    for e, why in zip(l['ex'], CLEAN[l['id']]):
        e['c'] = why
    L.append(l)
json.dump({'L': L, 'P': P}, open(os.path.join(ROOT, 'tests', 'lessons.json'), 'w'))
with open(os.path.join(ROOT, 'lessons.js'), 'w') as f:
    f.write(
        '// Made by src/build.py from src/lessons_a.py and src/lessons_b.py. Projects and pictures are in src/lessons_extra.py and src/lessons_projects.py. Edit those, not this file.\nwindow.LESSONS = [\n'
        + ',\n'.join(json.dumps(l, ensure_ascii=False) for l in L)
        + '\n];\nwindow.PROJECTS = [\n'
        + ',\n'.join(json.dumps(p, ensure_ascii=False) for p in P)
        + '\n];\nwindow.TERMS = '
        + json.dumps(WORDS, ensure_ascii=False)
        + ';\nwindow.UNDER = '
        + json.dumps(UNDER, ensure_ascii=False)
        + ';\n'
    )
if '-v' in sys.argv:
    for l in L:
        print('##', l['id'])
        for f in l['frames']:
            print('  ', f['l'], f['s'], '| out', repr(f['o']), '|', f['d'] or '', '|', f['n'][:60], f['e'] or '')
