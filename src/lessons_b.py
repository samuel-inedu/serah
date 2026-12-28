# Lessons 7-12
B = []
B.append(
    dict(
        id="handling",
        t="When things go wrong",
        vid=14830,
        big="Fix your own mistakes. Handle the world's.",
        read=[
            "Some errors are your bug, like a misspelt name. Fix those. Others come from outside: someone types \"ten\", a file is missing, the internet drops. You can't fix those, so you plan for them.",
            "`try` means: attempt this, and if it goes wrong in the way I named, do this instead of stopping. The program then carries on.",
            "Name the error you expect, like `except ValueError`. A bare `except:` catches everything, including your own typos, and hides them. The program looks fine and gives wrong answers, which is worse than a crash.",
            "Keep the `try` small. Put only the risky line in it. The less you wrap, the more certain you are about what went wrong.",
        ],
        say=[
            "There are two kinds of trouble in a program.",
            "The first kind is yours. You spelt a name wrong. Go and fix it.",
            "The second kind comes from outside. Somebody types the word ten instead of the number. You can't stop that happening. So you plan for it.",
            "That's what try and except are for. Try this. If it fails in this particular way, do that instead.",
            "The important words there are, this particular way. Name the error you expect.",
            "If you catch everything, you'll catch your own mistakes too, and never hear about them.",
            "A loud crash is annoying. A quiet wrong answer is dangerous.",
        ],
        see='text = "ten"\ntry:\n    n = int(text)\n    print("Got", n)\nexcept ValueError:\n    print("Digits only, please")\nprint("Still running")',
        notes={
            1: "Someone typed a word instead of a number.",
            2: "Python remembers there's a plan if something fails.",
            3: "`int` can't turn \"ten\" into a number. That's a `ValueError`. Python leaves the `try` right here, so line 4 never runs.",
            5: "Does this match the error? Yes.",
            6: "Do the plan.",
            7: "No crash. The program carries on.",
        },
        terms=[
            ("Exception", "The proper word for an error that happens while running."),
            ("Raise", "To cause an exception on purpose: `raise ValueError(\"minutes can't be negative\")`."),
            ("Validate", "Check that input makes sense before using it."),
            ("Silent failure", "Something went wrong and nobody was told. The hardest kind of bug to find."),
            ("Fail fast", "Stop at the first sign of trouble, close to the cause."),
            ("`finally`", "Lines that run either way, error or not."),
        ],
        quiz=[
            (
                "What does this show?",
                'try:\n    print("A")\n    int("x")\n    print("B")\nexcept ValueError:\n    print("C")',
                ["A, then C", "A, B, then C", "Only C"],
                "A runs, then `int(\"x\")` fails. Python leaves the `try` at once, so B is skipped.",
            ),
            (
                "Why is a bare `except:` risky?",
                "",
                ["It hides your own typos too", "It makes the program slower", "It only works once"],
                "It catches every kind of error, including ones that mean your code is wrong.",
            ),
            (
                "What does this show?",
                'try:\n    print(1 / 0)\nexcept ValueError:\n    print("Oops")',
                ["An error", "Oops", "Nothing"],
                "Dividing by zero is a `ZeroDivisionError`. The plan was for a `ValueError`, so it doesn't match.",
            ),
        ],
        ex=[
            dict(
                k="fix",
                t="Survive a wrong answer",
                q="If someone types `abc`, show `Please type a whole number` instead of crashing. Numbers should still work.",
                s='minutes = int(input("Minutes: "))\nprint("Saved", minutes)',
                a='try:\n    minutes = int(input("Minutes: "))\n    print("Saved", minutes)\nexcept ValueError:\n    print("Please type a whole number")',
                i=["abc"],
                h=[
                    "Run it and read the last line. What's the error called?",
                    "Put both lines under `try:`, then add `except ValueError:`.",
                ],
                T=[
                    (
                        ["abc"],
                        'assert "Please type a whole number" in out, "Typing abc should show: Please type a whole number"\nassert "Saved" not in out, "It shouldn\'t say Saved when the answer was wrong."',
                    ),
                    (["25"], 'assert "Saved 25" in out, "Typing 25 should still show Saved 25."'),
                ],
            ),
            dict(
                k="make",
                t="A careful converter",
                q="Write `to_minutes(text)`. It returns the whole number in the text. If the text isn't a whole number, or it's below zero, it returns `None`.",
                s='',
                a='def to_minutes(text):\n    try:\n        n = int(text)\n    except ValueError:\n        return None\n    if n < 0:\n        return None\n    return n\n\nprint(to_minutes("25"), to_minutes("abc"), to_minutes("-5"))',
                h=[
                    "Only `int(text)` can fail, so only that line goes in the `try`.",
                    "`except ValueError:` then `return None`. After that, check `if n < 0`.",
                ],
                T=[
                    (
                        [],
                        'f=ns.get("to_minutes")\nassert f, "I can\'t find a function called to_minutes."\nassert f("25")==25, "to_minutes of 25 should give the number 25."\nassert f(" 40 ")==40, "Spaces around the number should be fine."\nassert f("abc") is None, "to_minutes of abc should give None."\nassert f("") is None, "Empty text should give None."\nassert f("-5") is None, "A number below zero should give None."\nassert f("0")==0, "Zero is a whole number, so it should give 0."',
                    )
                ],
            ),
            dict(
                k="ai",
                t="Check the AI's work",
                p="Write percent(right, total). If total is 0, give back 0 instead of crashing.",
                q="It never crashes. But try 3 out of 4. The real problem is hidden. Find it, fix it, and name the error you expect.",
                s='def percent(right, total):\n    try:\n        return round(right / totl * 100)\n    except:\n        return 0\n\nprint(percent(3, 4))',
                a='def percent(right, total):\n    try:\n        return round(right / total * 100)\n    except ZeroDivisionError:\n        return 0\n\nprint(percent(3, 4))',
                h=[
                    "Take the `try` away for a moment and run it. What does Python tell you?",
                    "Fix the spelling, then catch only `ZeroDivisionError`.",
                ],
                T=[
                    (
                        [],
                        'f=ns["percent"]\nassert f(3,4)==75, "3 out of 4 should be 75."\nassert f(0,0)==0, "A total of 0 should still give 0."\ntry:\n    f("a",2)\n    hid=True\nexcept TypeError:\n    hid=False\nassert not hid, "It still hides every other kind of error. Catch only the one you expect: ZeroDivisionError."',
                    )
                ],
            ),
        ],
        why=(
            "Why can a program that never crashes be worse than one that does?",
            "A crash tells you something's wrong and where. If errors are swallowed, the program carries on with wrong answers and nobody knows.",
        ),
        ai=dict(
            keep=["Deciding which failures to expect and what the user should see", "Refusing code that hides errors"],
            give=["Listing what could go wrong with a line", "Writing friendly messages for people"],
            prompt="Look at this code. List what could go wrong from outside: bad input, missing files, no internet. For each, name the exact Python exception. Don't write a bare except.\n\n[paste your code]",
            check=[
                "Look for `except:` or `except Exception` with nothing after it. That's a warning sign.",
                "Cause the failure on purpose and see what happens.",
            ],
        ),
        own=[],
    )
)

B.append(
    dict(
        id="files",
        t="Saving to files",
        vid=25222,
        big="Variables vanish when the program ends. Files stay.",
        read=[
            "Variables live in memory, which is fast but is cleared when your program ends. Files live on the disk and are still there tomorrow. Saving means copying from one to the other.",
            "When you open a file you say what you want to do. `\"r\"` reads. `\"a\"` adds to the end. `\"w\"` writes from scratch, and it empties the file the moment you open it, even if you then write nothing.",
            "Use `with open(...) as f:`. Python often holds your writing in memory for a moment because writing to disk in one go is faster. Closing the file pushes it out. `with` closes it for you, even if there's an error.",
            "`write` doesn't start a new line by itself. You add `\\n`, one character that means new line.",
        ],
        say=[
            "Imagine doing sums on a whiteboard. That's memory. Quick, but it's wiped when you leave.",
            "A file is your notebook. It's still there tomorrow.",
            "To write in the notebook, you open it, and you say how.",
            "A, for add, puts your words at the end.",
            "W, for write, tears out every page first. The moment you open it. That one has cost a lot of people their work.",
            "And always use the word with. It closes the notebook for you when you're done.",
            "That matters, because until it's closed, your words might not be on the page yet.",
        ],
        see='with open("log.txt", "w") as f:\n    f.write("Did: loops\\n")\nwith open("log.txt", "a") as f:\n    f.write("Did: lists\\n")\nwith open("log.txt") as f:\n    print(f.read())',
        notes={
            1: [
                "Open for writing. The file is now empty, whatever was in it before.",
                "The `with` ends, the file closes, and the words reach the disk.",
            ],
            2: "Write a line. It may still be waiting in memory.",
            3: ["Open again to add. Nothing is wiped.", "Closed again. Now there are two lines."],
            4: "This goes on the end.",
            5: ["No mode means read.", "Closed."],
            6: "Read it all back.",
        },
        terms=[
            ("Memory and disk", "Memory is the working space, cleared at the end. Disk is storage that stays."),
            ("Path", "Where a file is, like `notes/log.txt`. A plain name means the folder you ran the program from."),
            ("Mode", "What you plan to do with the file: `r`, `w` or `a`."),
            ("Buffer", "A waiting area in memory before writing to disk."),
            (
                "Encoding",
                "The rule for turning letters into bytes. Add `encoding=\"utf-8\"` so accents and symbols survive on any computer.",
            ),
            ("`.gitignore`", "A file listing what Git shouldn't share, like private logs."),
        ],
        quiz=[
            (
                "log.txt has 50 lines. What's in it after this?",
                'f = open("log.txt", "w")\nf.close()',
                ["Nothing", "50 lines", "51 lines"],
                "Opening with `\"w\"` empties the file straight away.",
            ),
            (
                "What does the file look like after this?",
                'with open("a.txt", "w") as f:\n    f.write("one")\n    f.write("two")',
                ["onetwo, on one line", "one and two, on two lines", "Only two"],
                "`write` doesn't add new lines. You need `\\n`.",
            ),
            (
                "Your program ends. What happens to its variables?",
                "",
                ["They're gone", "They're saved in the .py file", "They're kept for next time"],
                "Variables live in memory. Only what you wrote to a file stays.",
            ),
        ],
        ex=[
            dict(
                k="fix",
                t="The log that forgets",
                q="Each run should add a line to `log.txt`. Right now it only ever keeps the newest. Run it twice to see, then fix it.",
                s='did = input("What did you do? ")\nwith open("log.txt", "w") as f:\n    f.write(did + "\\n")\nwith open("log.txt") as f:\n    print(f.read())',
                a='did = input("What did you do? ")\nwith open("log.txt", "a") as f:\n    f.write(did + "\\n")\nwith open("log.txt") as f:\n    print(f.read())',
                i=["loops"],
                h=["What does the mode `\"w\"` do to a file that already exists?", "Use `\"a\"` to add."],
                T=[
                    (
                        ["lists"],
                        'assert files.get("log.txt")=="loops\\nlists\\n", "log.txt already had loops in it. After adding lists, both should be there."',
                        {"log.txt": "loops\n"},
                    ),
                    (
                        ["first"],
                        'assert files.get("log.txt")=="first\\n", "It should also work when there is no log yet."',
                    ),
                ],
            ),
            dict(
                k="make",
                t="Your three-line log",
                q="This is the part that stops you losing track. Ask three questions: what you did, where you're stuck, and what's next. Add three lines to `log.txt`, starting `Did: `, `Stuck: ` and `Next: `.",
                s='',
                a='did = input("Did? ")\nstuck = input("Stuck on? ")\nnext_step = input("Next? ")\nwith open("log.txt", "a") as f:\n    f.write(f"Did: {did}\\n")\n    f.write(f"Stuck: {stuck}\\n")\n    f.write(f"Next: {next_step}\\n")\nprint("Saved")',
                i=["lesson 8", "modes", "lesson 9"],
                h=[
                    "Ask with three `input` lines first. Then open the file once.",
                    "Inside the `with`: `f.write(f\"Did: {did}\\n\")`, and the same for the others.",
                ],
                T=[
                    (
                        ["files", "modes", "json"],
                        't=files.get("log.txt") or ""\nassert t.endswith("Did: files\\nStuck: modes\\nNext: json\\n"), "log.txt should end with three lines: Did: files, Stuck: modes, Next: json. Check the spaces and the new lines."\nassert t.startswith("Did: old\\n"), "The older lines were wiped. Add to the file instead."',
                        {"log.txt": "Did: old\n"},
                    )
                ],
            ),
            dict(
                k="ai",
                t="Check the AI's work",
                p="Read log.txt and print the last line, so I know what to do next.",
                q="It should show `Next: lesson 9`. It runs, but shows a blank line. Find out why and fix it.",
                s='with open("log.txt") as f:\n    lines = f.read().split("\\n")\nprint(lines[-1])',
                a='with open("log.txt") as f:\n    lines = f.read().strip().split("\\n")\nprint(lines[-1])',
                F={"log.txt": "Did: lesson 8\nNext: lesson 9\n"},
                h=[
                    "Add `print(lines)` to see what's really in the list.",
                    "The file ends with a new line, so there's an empty piece after it. `.strip()` before `.split(\"\\n\")` removes it.",
                ],
                T=[
                    (
                        [],
                        'assert out.strip()=="Next: lesson 9", "It should show Next: lesson 9."',
                        {"log.txt": "Did: lesson 8\nNext: lesson 9\n"},
                    ),
                    (
                        [],
                        'assert out.strip()=="Next: rest", "It should also work when the file doesn\'t end with a new line."',
                        {"log.txt": "Did: files\nNext: rest"},
                    ),
                ],
            ),
        ],
        why=(
            "Why is `\"w\"` dangerous on a file you care about?",
            "It empties the file as soon as it's opened, before you've written anything. If you wanted to add, the old contents are already gone. Use `\"a\"` to add.",
        ),
        ai=dict(
            keep=["Knowing which lines in your program can destroy data", "Keeping a copy of anything that matters"],
            give=["Writing the code that reads a particular layout", "Explaining a file format you haven't seen"],
            prompt="Before you give me code that writes, moves or deletes files, tell me in one sentence what it could destroy and how I'd get it back.",
            check=[
                "Search for `\"w\"`, `remove` and `delete` before you run it.",
                "Try it on a copy of the file first.",
            ],
        ),
        own=[],
    )
)

B.append(
    dict(
        id="json",
        t="JSON, the language of APIs",
        vid=17505,
        big="JSON is text that describes data. You have to turn it back into data.",
        read=[
            "A file or the internet can only carry text or bytes. It can't carry a Python dictionary. JSON is an agreed way to write lists and dictionaries as text, so any language can read them.",
            "It looks like Python but it's still text. `'{\"minutes\": 25}'` is a row of characters. You can't ask it for `[\"minutes\"]` until `json.loads` turns it into a dictionary.",
            "`dumps` goes from data to text and `loads` goes from text to data. The s stands for string. For files, `dump` and `load` do both steps at once.",
            "This matters a lot in AI work. When you ask a model for structured answers, what comes back is JSON text. It can be broken or missing parts, so you turn it into data and then check it before you trust it.",
        ],
        say=[
            "Say you want to post a chair. It won't fit in the letterbox. So you write instructions for building one, and post those.",
            "JSON is those instructions. It's text that describes your data.",
            "Dumps turns your data into text. Loads turns the text back into data. The s is for string.",
            "The mistake everyone makes is trying to sit on the instructions.",
            "The text looks just like a dictionary, but it isn't one yet. You have to load it first.",
            "Why learn this for AI? Because when a model gives your program an answer, this is usually the shape it comes in.",
            "And sometimes a piece is missing. So load it, then check it.",
        ],
        see='import json\nsession = {"topic": "loops", "minutes": 25}\ntext = json.dumps(session)\nback = json.loads(text)\nprint(back["minutes"] + 5)',
        notes={
            1: "Bring in Python's own JSON tools.",
            2: "A real dictionary in memory.",
            3: "Now a text copy. Look at the quotes round the whole thing.",
            4: "Turned back into a dictionary. It's a new one, equal to the first.",
            5: "Because it's data again, the number works as a number.",
        },
        terms=[
            ("Parse", "Turn text into data your program can use."),
            ("Serialise", "The opposite: turn data into text so it can be saved or sent."),
            ("Schema", "A description of what the data should look like: which keys, which types."),
            ("Payload", "The data being sent in a request or a reply."),
            ("`null`, `true`, `false`", "JSON's spelling of `None`, `True` and `False`."),
            ("Structured output", "Asking an AI model to reply in a fixed shape, usually JSON."),
        ],
        quiz=[
            (
                "What does this show?",
                'import json\nt = json.dumps([1, 2])\nprint(len(t))',
                ["6", "2", "An error"],
                "`t` is the text `[1, 2]`, which is six characters long, counting the space.",
            ),
            (
                "Which line turns JSON text into a dictionary?",
                "",
                ["json.loads(text)", "json.dumps(text)", "dict(text)"],
                "loads means load from a string.",
            ),
            (
                "Is this valid JSON?",
                "{'topic': 'loops'}",
                ["No, JSON needs double quotes", "Yes", "No, it needs a semicolon"],
                "Python accepts either kind of quote. JSON only accepts double quotes.",
            ),
        ],
        ex=[
            dict(
                k="fix",
                t="It's still text",
                q="This should show `25`. Fix it.",
                s='import json\nreply = \'{"topic": "loops", "minutes": 25}\'\nprint(reply["minutes"])',
                a='import json\nreply = \'{"topic": "loops", "minutes": 25}\'\ndata = json.loads(reply)\nprint(data["minutes"])',
                h=[
                    "What type is `reply`? Look at the outer quotes.",
                    "Turn it into data first: `data = json.loads(reply)`.",
                ],
                T=[
                    (
                        [],
                        'assert out.strip()=="25", "It should show 25."\nassert "loads" in src, "Turn the text into data with json.loads, so it works for any reply."',
                    )
                ],
            ),
            dict(
                k="make",
                t="Remember every session",
                q="Write two functions. `load_sessions(path)` returns the list saved in a JSON file, or an empty list if there's no file yet. `add_session(path, topic, minutes)` adds `{\"topic\": ..., \"minutes\": ...}` to that list and saves it.",
                s='import json\n',
                a='import json\n\ndef load_sessions(path):\n    try:\n        with open(path) as f:\n            return json.load(f)\n    except FileNotFoundError:\n        return []\n\ndef add_session(path, topic, minutes):\n    sessions = load_sessions(path)\n    sessions.append({"topic": topic, "minutes": minutes})\n    with open(path, "w") as f:\n        json.dump(sessions, f)\n\nadd_session("sessions.json", "files", 30)\nprint(load_sessions("sessions.json"))',
                h=[
                    "A missing file raises `FileNotFoundError`. Catch exactly that and return `[]`.",
                    "To add: load the list, append to it, then open with `\"w\"` and use `json.dump(sessions, f)`.",
                ],
                T=[
                    (
                        [],
                        'L=ns.get("load_sessions"); A=ns.get("add_session")\nassert L and A, "I need both functions: load_sessions and add_session."\nassert L("new.json")==[], "With no file yet, load_sessions should return an empty list."\nA("t.json","loops",25)\nA("t.json","lists",40)\nassert L("t.json")==[{"topic":"loops","minutes":25},{"topic":"lists","minutes":40}], "After adding loops for 25 and lists for 40, loading should give both, in order."',
                    )
                ],
            ),
            dict(
                k="ai",
                t="Check the AI's work",
                p="Write read_card(text). The text comes from an AI model and should be JSON with q and a. Return the dictionary, or None if it's not usable.",
                q="It works when the model behaves. Models don't always. Make it return `None` for broken JSON and for a missing `q` or `a`.",
                s='import json\n\ndef read_card(text):\n    return json.loads(text)\n\nprint(read_card(\'{"q": "2+2?", "a": "4"}\'))',
                a='import json\n\ndef read_card(text):\n    try:\n        card = json.loads(text)\n    except json.JSONDecodeError:\n        return None\n    if not isinstance(card, dict) or "q" not in card or "a" not in card:\n        return None\n    return card\n\nprint(read_card(\'{"q": "2+2?", "a": "4"}\'))',
                h=[
                    "Broken JSON raises `json.JSONDecodeError`, which is a kind of `ValueError`.",
                    "After loading, check `\"q\" in card and \"a\" in card`.",
                ],
                T=[
                    (
                        [],
                        'f=ns["read_card"]\nassert f(\'{"q":"x","a":"y"}\')=={"q":"x","a":"y"}, "A good card should come back as a dictionary."\ntry:\n    r=f("Sure! Here is your card:")\nexcept ValueError:\n    raise AssertionError("The model replied with a sentence instead of JSON, and the program crashed.")\nassert r is None, "A reply that isn\'t JSON should give None."\nassert f(\'{"q":"x"}\') is None, "This card has no a, so it should give None."\nassert f("[1, 2]") is None, "This is valid JSON, but it\'s a list, not a card. It should give None."',
                    )
                ],
            ),
        ],
        why=(
            "`text` looks exactly like a dictionary, but `text[\"minutes\"]` fails. Why?",
            "It's a row of characters that describes a dictionary. Python only sees text. `json.loads` reads the description and builds the real dictionary.",
        ),
        ai=dict(
            keep=[
                "Deciding the exact shape you need",
                "Checking data at the door, before the rest of your program uses it",
            ],
            give=[
                "Turning messy text into JSON for you to check",
                "Writing sample data to test with, including broken examples",
            ],
            prompt="Turn these notes into a JSON list. Each item has q (a question) and a (a short answer). Use only facts in the notes. If a note is unclear, leave it out and tell me.\n\n[paste your notes]",
            check=[
                "Does it load with `json.loads`?",
                "Does every item have every key?",
                "Are the facts from your notes, or did it add some?",
            ],
        ),
        own=[],
    )
)

B.append(
    dict(
        id="libraries",
        t="Using other people's code",
        vid=17505,
        big="One project, one box of libraries.",
        read=[
            "Someone has already solved most common problems. A library is their code, ready to use. `import` brings it into your program.",
            "Some libraries come with Python, like `random`, `math` and `json`. That's the standard library. Others live on a public site called PyPI, and `pip` downloads them.",
            "Two projects can need different versions of the same library. So each project gets its own box, called a virtual environment. What you install in one box can't break another.",
            "Check the name before you install. Installing runs someone else's code on your computer. AI tools sometimes suggest libraries that don't exist, and people have put harmful code under names like those. Look it up on pypi.org first.",
        ],
        say=[
            "You don't build your own oven to bake bread. You use one that works.",
            "Libraries are like that. Code that other people wrote, that you can bring in with one word. Import.",
            "Some come with Python already. For the rest, there's a tool called pip that fetches them.",
            "Now, imagine two recipes. One needs a hot oven, the other a cool one. You can't use one oven for both at once.",
            "That's why each project gets its own box of libraries. It's called a virtual environment.",
            "One more thing, and it's important. Check the name before you install anything.",
            "AI tools sometimes make up library names, and people have put harmful code under made-up names. So look it up first.",
        ],
        see='import math\ncards = 10\nper_day = 3\ndays = cards / per_day\nprint(days)\nprint(math.ceil(days))',
        notes={
            1: "Bring in the `math` library. Now `math.` gives you its tools.",
            2: "Ten cards to learn.",
            3: "Three a day.",
            4: "Divide them.",
            5: "Not a useful number of days.",
            6: "`ceil` rounds up. You didn't have to write that yourself.",
        },
        terms=[
            ("Module and package", "A module is one file of code. A package is a folder of them."),
            ("PyPI", "The public store of Python packages, at pypi.org. You say it pie-pee-eye."),
            ("Dependency", "Something your project needs in order to work."),
            (
                "Pin a version",
                "Write down the exact version, like `requests==2.32.0`, so it works the same everywhere.",
            ),
            ("Virtual environment", "A project's own box of libraries, usually a folder called `.venv`."),
            ("Open source", "Code anyone can read and reuse, under the rules of its licence."),
        ],
        quiz=[
            (
                "Which of these comes with Python, with nothing to install?",
                "",
                ["random", "requests", "pytest"],
                "`random` is in the standard library. The other two come from PyPI.",
            ),
            (
                "Why give each project its own virtual environment?",
                "",
                ["So versions can't clash", "So code runs faster", "So it works offline"],
                "One project's libraries can't break another's.",
            ),
            (
                "An AI suggests `pip install easy-quiz-maker-pro`. What first?",
                "",
                ["Look it up on pypi.org", "Install it and see", "Rename it"],
                "Installing runs other people's code. Check that it exists, who made it and that people use it.",
            ),
        ],
        ex=[
            dict(
                k="fix",
                t="The wrong name",
                q="This should round 6.2 up and show `7`. Read the error and fix it.",
                s='import maths\nprint(maths.ceil(6.2))',
                a='import math\nprint(math.ceil(6.2))',
                h=["Which name does Python say it can't find?", "The library is called `math`, with no s."],
                T=[
                    (
                        [],
                        'assert out.strip()=="7", "It should show 7."\nassert "ceil" in src, "Use the library to do the rounding."',
                    )
                ],
            ),
            dict(
                k="make",
                t="Pick cards at random",
                q="Write `pick(cards, n)`. It returns `n` different cards in random order and leaves `cards` unchanged. If there are fewer than `n`, return them all.",
                s='import random\n',
                a='import random\n\ndef pick(cards, n):\n    n = min(n, len(cards))\n    return random.sample(cards, n)\n\nprint(pick(["a", "b", "c", "d"], 2))',
                h=[
                    "`random.sample(cards, n)` picks n different ones and doesn't change the list.",
                    "It fails if n is too big. `min(n, len(cards))` keeps it safe.",
                ],
                T=[
                    (
                        [],
                        'f=ns.get("pick")\nassert f, "I can\'t find a function called pick."\nc=list("abcdef")\nr=f(c,3)\nassert isinstance(r,list) and len(r)==3, "pick(cards, 3) should return a list of 3."\nassert len(set(r))==3 and all(x in c for x in r), "The cards should all be different and come from the list."\nassert c==list("abcdef"), "The original list changed. It should stay the same."\nassert sorted(f(["x","y"],5))==["x","y"], "Asking for 5 when there are only 2 should return both."\nassert len(set(tuple(f(c,3)) for _ in range(40)))>3, "It keeps picking the same cards. It should be random."',
                    )
                ],
            ),
            dict(
                k="ai",
                t="Check the AI's work",
                p="Write roll() that gives the total of two normal dice.",
                q="It gives numbers from 2 to 12, so it looks right. But with real dice, 7 comes up far more often than 2. Count some rolls, then fix it.",
                s='import random\n\ndef roll():\n    return random.randint(2, 12)\n\nrolls = [roll() for _ in range(2000)]\nprint("Sevens:", rolls.count(7))\nprint("Twos:", rolls.count(2))',
                a='import random\n\ndef roll():\n    return random.randint(1, 6) + random.randint(1, 6)\n\nrolls = [roll() for _ in range(2000)]\nprint("Sevens:", rolls.count(7))\nprint("Twos:", rolls.count(2))',
                h=[
                    "There's one way to roll a 2 but six ways to roll a 7. Does the code know that?",
                    "Roll two dice, each from 1 to 6, and add them.",
                ],
                T=[
                    (
                        [],
                        'f=ns["roll"]\nr=[f() for _ in range(3000)]\nassert min(r)>=2 and max(r)<=12, "Two dice can only make 2 to 12."\nassert r.count(7)>2.5*r.count(2), "Sevens should come up about six times as often as twos. Right now every total is equally likely."',
                    )
                ],
            ),
        ],
        why=(
            "Why not just install every library in one place for all your projects?",
            "Projects can need different versions of the same library. Updating it for one could break another. A separate environment for each keeps them apart, and shows exactly what each one needs.",
        ),
        ai=dict(
            keep=["Deciding whether you need a library at all", "Checking a package is real, used and looked after"],
            give=[
                "Suggesting two or three libraries and comparing them",
                "Finding the right function in a library you've chosen",
            ],
            prompt="I need to [job] in Python. Can the standard library do it? If not, suggest up to three well-known packages, with a reason for each. I'll check them on pypi.org.",
            check=[
                "Does the package exist on pypi.org, with recent releases and a real project page?",
                "Does the function exist in its documentation?",
            ],
        ),
        own=[
            "In your project folder, make a box: `python -m venv .venv`",
            "Step into it. Mac or Linux: `source .venv/bin/activate`. Windows: `.venv\\Scripts\\activate`",
            "Install something: `python -m pip install requests`",
            "Write down what you used: `python -m pip freeze > requirements.txt`",
            "Add `.venv` to your `.gitignore` file, so you don't upload it.",
        ],
    )
)

B.append(
    dict(
        id="apis",
        t="Talking to other programs",
        vid=17505,
        big="Check the status before you trust the reply.",
        read=[
            "An API is a way for one program to ask another for something. Your program sends a request to an address, and a response comes back. Every hosted AI model you'll use works this way.",
            "A response has two parts: a status code that says how it went, and a body with the data. 200 means fine. 401 means your key is wrong. 404 means it isn't there. 429 means slow down. 500 and up means trouble on their side.",
            "Networks fail all the time, so plan for it. Set a timeout so you don't wait forever. If you get a 429, wait a bit and try again, but only a few times.",
            "An API key is a password that can spend your money or your free limit. Never write it in your code. Git keeps old versions, so deleting it later doesn't remove it. Keep it in an environment variable, outside the code.",
        ],
        say=[
            "An API is like a waiter. You give your order, they take it to the kitchen, and something comes back.",
            "What comes back has two parts. A number that says how it went, and the food itself.",
            "Two hundred means all good. Four oh four means, we don't have that. Four twenty-nine means, slow down, you're asking too often.",
            "Always look at the number before you eat.",
            "Most AI apps are built on this. Your program sends a question to a model, and the answer comes back the same way.",
            "To use most of them, you need a key. Treat it like your bank card.",
            "Never write it inside your code. If it goes on GitHub, somebody will find it. Even if you delete it later, the old version is still there.",
        ],
        see='import requests\nr = requests.get("https://practice.test/fact", timeout=10)\nprint(r.status_code)\nif r.status_code == 200:\n    data = r.json()\n    print(data["fact"])',
        notes={
            1: "`requests` is a popular library for this. Here it's a practice copy that never leaves this page.",
            2: "Send the request and wait for the reply, for 10 seconds at most.",
            3: "First, how did it go?",
            4: "200 means it worked, so it's safe to go on.",
            5: "The body is JSON text. `.json()` turns it into a dictionary.",
            6: "Now use it.",
        },
        terms=[
            ("Endpoint", "One particular address an API answers at."),
            ("Status code", "The three-digit number that says how a request went."),
            ("Rate limit", "How many requests you may send in a given time."),
            ("Timeout", "How long you'll wait before giving up."),
            (
                "Environment variable",
                "A value kept by your computer's settings, not in your code. Read it with `os.environ`.",
            ),
            (
                "GET and POST",
                "GET asks for something. POST sends something. Asking an AI model a question is usually a POST.",
            ),
        ],
        quiz=[
            (
                "You get status 429. What does it mean?",
                "",
                ["You're sending too many requests", "The page doesn't exist", "Your key is wrong"],
                "429 means slow down. Wait, then try again.",
            ),
            (
                "You put a key on GitHub, then deleted it a minute later. Is it safe now?",
                "",
                ["No, cancel the key and make a new one", "Yes, it's deleted", "Yes, if the repo is small"],
                "Old versions stay in Git's history, and bots watch for keys all day.",
            ),
            (
                "Why set a timeout?",
                "",
                ["So your program can't hang forever", "So it runs faster", "So the reply is shorter"],
                "Without one, a request to a silent server can wait and wait.",
            ),
        ],
        ex=[
            dict(
                k="fix",
                t="Look before you use it",
                q="`get_fact` should return the fact when it works, and `Try again later` when the status isn't 200. Right now it crashes when the server is busy.",
                s='import requests\n\ndef get_fact(url):\n    r = requests.get(url, timeout=10)\n    return r.json()["fact"]\n\nprint(get_fact("https://practice.test/fact"))\nprint(get_fact("https://practice.test/busy"))',
                a='import requests\n\ndef get_fact(url):\n    r = requests.get(url, timeout=10)\n    if r.status_code != 200:\n        return "Try again later"\n    return r.json()["fact"]\n\nprint(get_fact("https://practice.test/fact"))\nprint(get_fact("https://practice.test/busy"))',
                h=[
                    "Print `r.status_code` for the busy address.",
                    "Before `.json()`: `if r.status_code != 200:` then `return \"Try again later\"`.",
                ],
                T=[
                    (
                        [],
                        'f=ns["get_fact"]\nassert "range" in f("https://practice.test/fact"), "The working address should still return its fact."\nassert f("https://practice.test/busy")=="Try again later", "When the status is 429, it should return Try again later."\nassert f("https://practice.test/nothing")=="Try again later", "When the status is 404, it should return Try again later too."',
                    )
                ],
            ),
            dict(
                k="make",
                t="Try again, but not forever",
                q="Write `ask(url)`. If the status is 200, return the fact. If it's 429, try again, up to 3 tries in total. For anything else, or after 3 tries, return `None`. The address `https://practice.test/flaky` works on the third try.",
                s='import requests\n',
                a='import requests\n\ndef ask(url):\n    for attempt in range(3):\n        r = requests.get(url, timeout=10)\n        if r.status_code == 200:\n            return r.json()["fact"]\n        if r.status_code != 429:\n            return None\n    return None\n\nprint(ask("https://practice.test/flaky"))',
                h=[
                    "`for attempt in range(3):` gives you three tries. `return` leaves the loop as soon as it works.",
                    "Inside: 200 returns the fact. Anything that isn't 429 returns None. After the loop, return None.",
                ],
                T=[
                    (
                        [],
                        'f=ns.get("ask")\nassert f, "I can\'t find a function called ask."\nrequests.reset()\nassert f("https://practice.test/flaky"), "The flaky address works on the third try, so ask should return its fact."\nrequests.reset()\nassert f("https://practice.test/busy") is None, "The busy address never works, so ask should return None."\nassert requests.count==3, "It should try the busy address exactly 3 times. It tried %d." % requests.count\nrequests.reset()\nassert f("https://practice.test/nothing") is None and requests.count==1, "A 404 won\'t get better, so try once and return None."',
                    )
                ],
            ),
            dict(
                k="ai",
                t="Check the AI's work",
                p="Get my API key ready so I can call the model.",
                q="It works, but putting this on GitHub would give your key away. Read it from the environment variable `API_KEY`. If it isn't set, show `Set API_KEY first`.",
                s='API_KEY = "sk-practice-12345"\nprint("Key ready, ends in", API_KEY[-3:])',
                a='import os\n\nkey = os.environ.get("API_KEY")\nif key:\n    print("Key ready, ends in", key[-3:])\nelse:\n    print("Set API_KEY first")',
                h=[
                    "You need `import os`, then `os.environ.get(\"API_KEY\")`.",
                    "`.get` gives None when it isn't set, so check with `if key:`.",
                ],
                T=[
                    (
                        [],
                        'assert "sk-" not in src, "The key is still written in the code. Take it out."\nassert "Set API_KEY first" in out, "When API_KEY isn\'t set, it should show: Set API_KEY first"',
                    ),
                    (
                        [],
                        'assert "ends in 789" in out, "When API_KEY is set, it should show Key ready, ends in, and its last three characters."',
                        {},
                        {"API_KEY": "abc789"},
                    ),
                ],
            ),
        ],
        why=(
            "Why isn't deleting a key from your code enough, once it's been on GitHub?",
            "Git keeps every old version, so the key is still in the history. Someone may also have copied it already. The only safe fix is to cancel that key and make a new one.",
        ),
        ai=dict(
            keep=["Protecting your keys", "Knowing the main status codes and what to do for each"],
            give=[
                "Reading long API documentation and pointing to the part you need",
                "Writing a first version of a request",
            ],
            prompt="I want to call [API]. Point me to the official page for this endpoint, then show the smallest working example. Read the key from an environment variable, set a timeout and check the status code.",
            check=[
                "Compare the address and the names with the official page. APIs change, and AI answers can be out of date.",
                "Never paste a real key into a chat.",
            ],
        ),
        own=[
            "Make a free key at Google AI Studio (aistudio.google.com). The free tier doesn't cost anything, but Google uses what you send on it to improve its products, so don't send anything private.",
            "Save it as an environment variable, never in your code.",
            "Add `.env` to `.gitignore` before your first commit.",
        ],
    )
)

B.append(
    dict(
        id="tests",
        t="Tests, and a first class",
        vid=22155,
        big="Write down what you expect, then let the computer check it.",
        read=[
            "A test is a bit of code that runs your code and compares the result with what you expected. `assert` means: this must be true, so stop if it isn't.",
            "Tests let you change things without fear. Change a line, run the tests, and you know in a second if you broke something that used to work.",
            "They're also the best way to check code you didn't write, including code from AI. But write the test from what you want, not from what the code does. If you copy the code's answer into the test, you've only proved it does what it does.",
            "A class ties data to the functions that work on it. `Card` is the plan and each card you make is an object. `self` means this particular one.",
        ],
        say=[
            "How do you know your code works? You ran it once, and it looked fine.",
            "Next week you change something small. Is it still fine? Are you going to try everything again by hand?",
            "That's what tests are for. You write down what you expect, once. Then the computer checks it every time, in a second.",
            "And this is how you use AI safely. You write what you want as tests. It writes the code. The tests decide.",
            "One warning. Write the test from what you want, not by copying what the code gave you.",
            "Then there are classes. A class is a plan, like a plan for a house. From one plan, you can build many houses.",
            "The word self just means, this house. This one, right here.",
        ],
        see='class Card:\n    def __init__(self, q, a):\n        self.q = q\n        self.a = a\n    def check(self, reply):\n        return reply.strip().lower() == self.a\n\nc = Card("Starts a decision?", "if")\nassert c.check(" IF ")\nprint("Passed")',
        notes={
            1: "Python learns the plan for a card.",
            2: "This part of the plan runs when a card is made.",
            5: "Every card will be able to check a reply.",
            8: "Make a card from the plan. This runs `__init__`.",
            3: "`self` is this new card. Tie `q` to it.",
            4: "And its answer.",
            9: "Call `check` on this card. We expect True.",
            6: "Tidy the reply, then compare it with this card's own answer.",
            10: "The assert was true, so nothing stopped.",
        },
        terms=[
            (
                "`pytest`",
                "The most popular tool for running Python tests. It finds functions whose names start with `test_`.",
            ),
            ("Regression", "Something that used to work and now doesn't."),
            ("Object", "One thing made from a class. Also called an instance."),
            ("`__init__`", "The function that sets up a new object. People say dunder init, for double underscore."),
            ("Code review", "Someone else reads your change before it's added. With AI code, that someone is you."),
            (
                "CI",
                "Continuous integration. A service that runs your tests every time you push. GitHub Actions is one.",
            ),
        ],
        quiz=[
            (
                "What does this show?",
                'assert 2 + 2 == 5\nprint("Done")',
                ["An error", "Done", "False"],
                "The claim is false, so `assert` stops the program with an `AssertionError`.",
            ),
            (
                "What does `self` mean?",
                "",
                ["The particular object you're working with", "The class itself", "The person running the program"],
                "In `c.check(...)`, `self` is `c`.",
            ),
            (
                "AI writes a function and its tests, and they all pass. What do you know?",
                "",
                [
                    "The code does what the tests say, which may not be what you want",
                    "The code is correct",
                    "The code has no bugs",
                ],
                "If the tests have the same misunderstanding as the code, they pass together.",
            ),
        ],
        ex=[
            dict(
                k="fix",
                t="Make the tests pass",
                q="The tests are right. The function isn't. Fix `percent` without touching the tests.",
                s='def percent(right, total):\n    return right / total\n\ndef test_half():\n    assert percent(1, 2) == 50\n\ndef test_rounds():\n    assert percent(2, 3) == 67\n\ndef test_none_yet():\n    assert percent(0, 0) == 0',
                a='def percent(right, total):\n    if total == 0:\n        return 0\n    return round(right / total * 100)\n\ndef test_half():\n    assert percent(1, 2) == 50\n\ndef test_rounds():\n    assert percent(2, 3) == 67\n\ndef test_none_yet():\n    assert percent(0, 0) == 0',
                h=[
                    "Read each test as a sentence: 1 out of 2 must be 50.",
                    "Deal with a total of 0 first, then use `round(right / total * 100)`.",
                ],
                T=[
                    (
                        [],
                        'assert "FAILED" not in out, "At least one test still fails. Run it to see which."\nassert ns["percent"](1,4)==25 and ns["percent"](0,0)==0, "percent(1, 4) should be 25."\nassert "percent(2, 3) == 67" in src and "percent(0, 0) == 0" in src and "percent(1, 2) == 50" in src, "Leave the tests as they were and change only the function."',
                    )
                ],
            ),
            dict(
                k="make",
                t="Your companion becomes a class",
                q="Write a class `Quiz`. `add(q, a)` stores a card. `answer(q, reply)` returns True or False, ignoring capitals and spaces at the ends. It also keeps count in `asked` and `right`. Then write at least three tests, with names starting `test_`.",
                s='class Quiz:\n    def __init__(self):\n        self.cards = {}\n        self.asked = 0\n        self.right = 0\n',
                a='class Quiz:\n    def __init__(self):\n        self.cards = {}\n        self.asked = 0\n        self.right = 0\n\n    def add(self, q, a):\n        self.cards[q] = a\n\n    def answer(self, q, reply):\n        self.asked += 1\n        ok = reply.strip().lower() == self.cards[q].strip().lower()\n        if ok:\n            self.right += 1\n        return ok\n\ndef test_right_answer():\n    z = Quiz()\n    z.add("Starts a decision?", "if")\n    assert z.answer("Starts a decision?", " IF ") is True\n\ndef test_wrong_answer():\n    z = Quiz()\n    z.add("Starts a decision?", "if")\n    assert z.answer("Starts a decision?", "for") is False\n\ndef test_counts():\n    z = Quiz()\n    z.add("Q", "a")\n    z.answer("Q", "a")\n    z.answer("Q", "b")\n    assert z.asked == 2 and z.right == 1',
                h=[
                    "`add` is one line: `self.cards[q] = a`. Don't forget `self` as the first parameter.",
                    "In `answer`: add 1 to `self.asked`, compare, add 1 to `self.right` if it matches, then return the result.",
                ],
                T=[
                    (
                        [],
                        'Q=ns.get("Quiz")\nassert Q, "I can\'t find a class called Quiz."\nz=Q()\nassert hasattr(z,"add") and hasattr(z,"answer"), "Quiz needs two methods: add and answer."\nz.add("Q1","If")\nassert z.answer("Q1"," if ") is True, "A right answer in small letters with spaces should return True."\nassert z.answer("Q1","for") is False, "A wrong answer should return False."\nassert (z.asked,z.right)==(2,1), "After one right and one wrong, asked should be 2 and right should be 1."\nassert Q().asked==0, "A new Quiz should start from zero."\nt=[k for k in ns if k.startswith("test_")]\nassert len(t)>=3, "Write at least three tests. I found %d." % len(t)\nassert "FAILED" not in out, "One of your own tests fails."',
                    )
                ],
            ),
            dict(
                k="ai",
                t="Check the AI's work",
                p="Write longest(words) that returns the longest word, with a test.",
                q="The test passes, but only by luck. Add a second test that shows the bug, then fix the function.",
                s='def longest(words):\n    return max(words)\n\ndef test_longest():\n    assert longest(["a", "bb", "ccc"]) == "ccc"',
                a='def longest(words):\n    return max(words, key=len)\n\ndef test_longest():\n    assert longest(["a", "bb", "ccc"]) == "ccc"\n\ndef test_not_alphabetical():\n    assert longest(["zoo", "apple"]) == "apple"',
                h=[
                    "`max` on text picks the last one in alphabetical order. Which list would show that?",
                    "Try `longest([\"zoo\", \"apple\"])`. To fix it, tell max what to compare: `max(words, key=len)`.",
                ],
                T=[
                    (
                        [],
                        't=[k for k in ns if k.startswith("test_")]\nassert len(t)>=2, "Add a second test, with a name starting test_."\nassert ns["longest"](["zoo","apple"])=="apple", "The longest of zoo and apple is apple."\nassert "FAILED" not in out, "One of the tests fails. Check what it expects."',
                    )
                ],
            ),
        ],
        why=(
            "AI wrote a function and its tests, and everything passes. Why isn't that enough?",
            "The tests may share the same misunderstanding as the code. Tests prove something only when they come from what you actually want, including the odd cases.",
        ),
        ai=dict(
            keep=[
                "Saying what correct means",
                "Reading every line before it goes in",
                "Being able to explain it if someone asks. Your name is on it.",
            ],
            give=[
                "Writing code to pass tests you wrote",
                "Suggesting odd cases to test",
                "Reviewing your code and telling you what it would question",
            ],
            prompt="Here are my tests. Write the simplest code that passes them. Don't change the tests. Then list any case the tests don't cover.\n\n[paste your tests]",
            check=[
                "Were any tests changed, skipped or deleted?",
                "Break the code on purpose. Does a test fail? If not, the tests aren't checking much.",
            ],
        ),
        own=[
            "Install the real tool: `python -m pip install pytest`",
            "Save your code as `quiz.py` and your tests as `test_quiz.py`, with `from quiz import Quiz` at the top.",
            "Run `python -m pytest`.",
            "Push it to GitHub. That's your first tested project.",
        ],
    )
)
