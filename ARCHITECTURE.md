# How it works

The site is plain files. No server runs our code, so it costs nothing to host and there's nothing to keep running.

```
 src/*.py  ──build.py──▶  lessons.js ─┐
 (lessons, projects, words)           │
                                      ▼
 index.html ──loads──▶  js/ (every page and button)
                          │        │
              code to run │        │ progress
                          ▼        ▼
          py.js (a web worker)   localStorage
          Brython + pylib.js     (this browser only)
```

## The parts

| File | What it does | Why it's built this way |
|---|---|---|
| `src/lessons_a.py`, `lessons_b.py` | The 12 lessons | Plain text, so anyone can fix a sentence |
| `src/lessons_projects.py`, `lessons_extra.py` | Projects, time frames, everyday pictures, tech words | One project for each lesson, and the build stops if one is missing |
| `src/build.py` | Runs each example in real Python, records every step, writes `lessons.js` | "See it run" shows what Python really did, not what we think it does |
| `src/build_pylib.py`, `pylib_random.py` | Makes `brython.min.js` and `pylib.js` from one official Brython release, with our own short `random` | Anyone can update Brython with one command, and the two files can't come from different versions |
| `js/main.js` | Starts the app and moves between pages | One place to see every page there is |
| `js/page.js`, `js/progress.js` | Shared helpers, and what the learner has done | Everything else builds on these two |
| `js/editor.js`, `js/python.js` | The editor, the terminal, and the messages to the Python runner | Kept apart so either can be replaced |
| `js/lesson.js`, `js/formats.js`, `js/quiz.js` | A lesson, its three formats and its questions | One file for each part you see |
| `js/projects.js`, `js/home.js`, `js/share.js`, `js/extras.js` | The other pages | Open the file named after the page you want to change |
| `py.js` | Runs the learner's code away from the page | An endless loop can be stopped without freezing the page |
| `brython.min.js`, `pylib.js` | Python, written in JavaScript | About 0.3 MB, downloaded only when someone opens an editor |
| `tests/verify.py` | Checks every answer and every starting version | A wrong lesson would teach many people the wrong thing |
| `tests/page.py` | Checks size, labels, tap targets and what happens when things fail | Most learners won't have a fast phone or a good signal |
| `tests/pylib.py` | Checks that Python never looks on the network for a library we don't have | Each try is a wasted trip, and slow ones were mistaken for an endless loop |
| `tests/messages.py` | Checks that error messages are true | A beginner believes what the message says |
| `fonts/` | Our own copies of the fonts | Opening a page never contacts another company's server |

## What happens when someone presses "Check my answer"

1. `js/lesson.js` sends their code and the project's tests to `py.js`.
2. `py.js` runs the code with the test's typed answers and files, then runs the check.
3. If it fails, the learner sees what was expected, in plain words. After three tries, or once they've used the hints, they can see one answer.
4. If it passes, `js/progress.js` saves it, and that day's LinkedIn post updates.

A program that runs for more than 5 seconds is stopped.

## What a finished stop means

`learned` is true when all three exercises pass, or the quick check was three out of three. `built` is true when the project passes. A stop is done only when both are true.

## Saved progress

One item in the browser's storage, called `learning-space-v1` (the project's first name). Exercises are saved as `lesson.number` and projects as `project.id`. Changing those names loses people's progress.

## Limits today

- Checks run in the learner's own browser, so they can be faked. That's fine for learning and not for proving skill to an employer.
- Progress doesn't follow people to another device.
- Brython can't run large libraries such as NumPy.

## What gets added later

| Phase | New part | Why then |
|---|---|---|
| 2 | A service worker, so lessons open offline | Once we know which lessons people finish |
| 3 | Pyodide (full Python in the browser) or the learner's own computer | AI lessons need libraries Brython can't run |
| 3 | The learner's own free AI key, kept in their browser | A key of ours in the page could be stolen |
| 4 | Sign-in and a database, with projects checked again on a server | Progress on any device, and proof that can be trusted |

Phase 4 needs five tables: `profiles`, `progress`, `projects`, `reviews` and `consents`. Each person can read and change only their own rows, apart from what they choose to make public.
