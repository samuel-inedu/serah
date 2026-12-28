// Sends the learner's code to py.js, which runs it away from the page.

let worker = null,
  ready = false,
  calls = {},
  n = 0;
const start = () =>
  (worker ||= new Promise((ok, no) => {
    const w = new Worker('py.js');
    w.onmessage = (e) => {
      if (e.data.ready) e.data.boot ? no(new Error(e.data.boot)) : ((ready = true), ok(w));
      else {
        calls[e.data.id]?.(e.data);
        delete calls[e.data.id];
      }
    };
    w.onerror = (e) => {
      worker = null;
      ready = false;
      no(new Error(e.message || 'Python did not load'));
    };
  }));
// Python is about 0.3 MB, so nobody downloads it until they open an editor. On a weak connection the first run has to wait for it.
const waiting = () => 'Loading Python. This happens once, and a slow connection can take a little while...';
const LOOP = 'Stopped. It ran for too long, so there is probably a loop that never ends.';
async function py(kind, data) {
  let w;
  try {
    w = await start();
  } catch (e) {
    worker = null;
    return {
      out: '',
      res: { state: 'error', ok: false, why: 'Python did not load. Check your connection and try again.' },
      stop: 'Python did not load. Check your connection and try again.',
    };
  }
  return new Promise((r) => {
    const id = ++n,
      t = setTimeout(() => {
        delete calls[id];
        w.terminate();
        worker = null;
        ready = false;
        start().catch(() => {});
        r({ out: '', res: { state: 'error', ok: false, why: LOOP }, stop: LOOP });
      }, 5000);
    calls[id] = (d) => {
      clearTimeout(t);
      if (/too much output/.test(d.err || '')) {
        d.out = d.out.split('\n').slice(0, 12).join('\n') + '\n...\n';
        d.stop = LOOP;
        d.res = { ...d.res, state: 'error', ok: false, why: LOOP };
      }
      r(d);
    };
    w.postMessage({ id, kind, data });
  });
}

export { ready, start, waiting, py };
