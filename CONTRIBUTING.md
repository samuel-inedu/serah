# Help make it better

You don't need to be an expert. Beginners spot confusing lessons best.

**Something confused you?** Open an issue and say which lesson, what you expected and what happened.

**Want to change a lesson?**

1. Lessons 1 to 6 are in `src/lessons_a.py`, and 7 to 12 are in `src/lessons_b.py`. Projects are in `src/lessons_projects.py` and `src/lessons_extra.py`. Never edit `lessons.js` by hand.
2. Follow the lesson and project rules in [CLAUDE.md](CLAUDE.md). They're for people too.
3. Run these. Every test should end with `PROBLEMS: 0`.

```
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
python src/build.py
python tests/verify.py
python tests/page.py
python tests/pylib.py
python tests/messages.py
```

4. Look at your change in the browser: run `python -m http.server 8000` and open http://localhost:8000. Double-clicking `index.html` won't work.
5. Open a pull request that says what was confusing before and why this is clearer.

**Used AI to help?** That's fine. Say so, and only send lines you can explain.

**Who owns what:** you keep the rights to anything you send. By sending it, you confirm that you may share it, and you let Serah's owner use, change and license it as part of Serah, including in paid work.

Be kind. Someone's first question here might be their first question anywhere.
