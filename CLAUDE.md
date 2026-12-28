# Serah

A free path into a tech career, taught through two things: understanding and practice. The first route is AI engineering, and Python is only its first stage, so never describe Serah as a Python course. If a change serves neither, question it.

The owner is learning Python and AI engineering while building this. Explain each change in plain words before making it, and say why. Don't assume they know a term. Ask before anything becomes public or is deleted.

Read `ENGINEERING.md` for the standard this project is held to, `ARCHITECTURE.md` for how it works and `PLAN.md` for what comes next. If there's a `private/` folder, it holds the owner's own plan and roadmap. Read it, but never copy it into a public file. People learn on the site, and the GitHub repo's job is to send them there, so don't copy lessons into the README.

## How it fits together

- `index.html` is the page and its styles. `js/` is the behaviour, in small files with one job each. `js/main.js` starts it. No framework, and nothing to build for the page itself.
- `src/lessons_a.py` and `src/lessons_b.py` hold the lessons. `src/lessons_extra.py` holds the everyday pictures, the reason each clean solution is written that way, and four bigger projects. `src/lessons_projects.py` holds the other eight, the time frames, each project's MVP, the tech words and the "What really happens when" answers. `src/build.py` runs each example in real Python, records every step for the "See it run" view, and writes `lessons.js`. Never edit `lessons.js` by hand.
- `py.js` runs learners' code in a web worker using Brython. It has practice versions of files, `requests` and `os.environ`. A program that runs over 5 seconds is stopped.
- `pylib.js` is a small part of Brython's standard library. `random` in it is our own short version, from `src/pylib_random.py`. `src/build_pylib.py` makes `pylib.js` and `brython.min.js`, so never edit those by hand.
- Progress is in localStorage under `learning-space-v1`, from before the project was called Serah. Keep that key and the exercise ids (`lesson.index`), or people lose their progress.

## Who works here

Four separate sessions share this repo: research, front end, back end and testing. Your first message says which one you are and which files are yours. Stay inside them, and use GitHub issues to ask the others for changes. If nobody gave you a role, ask the owner before you change anything.

## How we build

The learner doesn't care which tools we used. They care that it works on an old phone, on a weak signal, with 4% battery. Judge every change from there.

- **Understand before you add.** Before suggesting a library, framework or service, say what problem it solves, what it does underneath, what it adds to the download, and whether a few lines of our own would do. Then wait for the owner's yes. "Everyone uses it" isn't a reason.
- **Find the cause before you fix it.** Say what the browser is actually doing and which step is wrong. Adding a package or a delay to hide a problem isn't a fix.
- **Know what it costs.** Download only what this page needs now. Ask nobody else's server for anything while a page loads. `tests/page.py` holds the size limits. Raise one only when the owner agrees the reason is worth a learner's data.
- **Plan for things going wrong.** For anything a person can press, decide what they see when it's slow, when it fails, when it's empty and when they press it twice. Never fail silently.
- **Use the web's own parts.** Real buttons, links, labels and headings, in order, that work with a keyboard. Things to tap are at least 44 pixels high.
- **Treat all input as unsafe.** Anything a person typed goes through `esc` or `md` before it reaches the page. Saved sign-ins, once there are any, never go in localStorage.
- **Don't ship the usual vibe-coding mistakes.** Check the change against the second table in `ENGINEERING.md`. When you add something it covers, such as sign-in or a database, do the phase 4 column first and test it.
- **Prove the test can fail.** After adding a check, break the thing on purpose and see it caught.
- **Start with the smallest version that works,** and give the owner a time range, not a promise.
- **Leave them able to explain it.** After a change, say in plain words what happens from the tap to the result. If the owner couldn't repeat it, it isn't finished.

## Teach what's underneath first

- Say what problem something was made to solve before showing how to use it.
- Teach the idea in plain Python first. Bring in a framework only after learners have built the small version, and say what it now does for them. In the AI stages, that means a model call, a document search and an agent loop by hand before any AI framework.
- One tool for each job. Mention others in a line, and never teach three ways to do the same thing.
- Go lower, into memory, networks or the browser, when it explains something the learner has just seen happen. Don't add it to look advanced.
- No "this tool is dead" news, and nothing that makes people feel behind.
- Add a question to `UNDER` in `src/lessons_projects.py` when a lesson hides an important process.

## Rules for every lesson

- Open with a picture from everyday life, with no technical words in it. Then name the idea.
- Give the reason before the rule. Say why it's built that way.
- Write three versions of the same idea: `read`, `say` (for the ear, with no symbols) and `see` (code with a note per line).
- Three quick questions. The first option is always the right one, and the page shuffles them.
- Three exercises: `fix`, `make` and `ai`. The `make` one adds to the study companion project. The `ai` one runs without an error but does the wrong thing, or has a risk.
- Never say AI-style code came from a real AI tool. We wrote it for practice.
- Failure messages say what was expected, in plain words, and don't give the answer away.
- Plain English, short sentences, and nothing that makes a beginner feel stupid.

## Rules for every project

- Every lesson has exactly one, and a stop isn't done until its project passes. People who skip a lesson still build it. The build fails if one is missing.
- Give a real problem and a list of what it must do. Never give steps to copy.
- Name the MVP (the smallest version worth running) and a time frame as a range. Say it's a guide, not a deadline.
- Use only what earlier lessons taught. Check every need automatically.
- End with ideas that make it the learner's own.

## Mistakes other platforms made

- Too much hand-holding: people pass every lesson and still can't start from an empty page.
- Too little help: beginners get stuck alone and leave. Always have a hint, then an answer after three tries.
- Old content: put a checked date beside anything that changes.
- Streaks that punish: missing a day never resets anything here.

## Before you say it's done

Run `python src/build.py`, then `python tests/verify.py` and `python tests/page.py`. Both must end with `PROBLEMS: 0`. The first means every solution passes, every starting version fails, and the examples match real Python. The second means the page is still light, works without anyone else's server, and copes when things fail. If you changed `py.js` or the Python library, run `python tests/pylib.py` and `python tests/messages.py` too. Then try the change in a browser at 375 pixels wide. Before anything goes public, go through the list in `ENGINEERING.md`.

## Don't

- Add tracking, accounts or data collection without the owner's clear decision. Any use of learner data needs separate consent that is off by default, and never includes under-18s.
- Put an API key in any file.
- Add a paid service. Learners never pay.
