"""Everyday pictures, notes on clean solutions, and the projects."""

# One picture from ordinary life, shown before any technical word.
PIC = {
    "run": "You give a taxi driver directions. If one of them makes no sense, a good driver stops and asks. A bad one guesses, and you end up in the wrong town. Python is the good driver.",
    "values": "A phone number is made of digits, but you'd never add two phone numbers together. A price is made of digits too, and you add prices all the time. Same symbols, different kind of thing.",
    "decide": "A security guard with a list of rules reads from the top. The first rule that fits you decides what happens, and he stops reading. So the order of the rules matters.",
    "loops": "You're stirring a pot until the sauce is thick. You stir, check, and stir again. If nothing you do can ever thicken it, you'll be there all night.",
    "collections": "A queue is a list: first, second, third. The contacts on your phone are a dictionary: you look up a name and get a number. You don't care whether Ada is 40th.",
    "functions": "In a restaurant you order, the kitchen cooks and a plate comes back. You don't need to see the kitchen. A function is a kitchen: something goes in, something comes out.",
    "handling": "You plan a picnic and bring an umbrella. You can't stop the rain, but you can decide now what you'll do if it comes. You don't pack for every disaster there is.",
    "files": "Sums on a whiteboard are quick, but they're gone when it's wiped. A notebook is slower, and it's still there tomorrow.",
    "json": "You can't post a wardrobe, but you can post the instructions for building one. The person at the other end follows them and has a wardrobe again.",
    "libraries": "You don't build an oven to bake bread. You use one that somebody else made and tested, and you get on with the bread.",
    "apis": "The dining room is what the customer sees, and people call that the front end. The kitchen is where the work happens, and that's the back end. The waiter carries orders in and food out. The waiter is the API.",
    "tests": "Before a plane takes off, the crew go through the same checklist every time, even if it flew perfectly yesterday. A test is that checklist for your code.",
    "nextword": "Someone sings \"Happy birthday to\", and \"you\" is in your head before they finish. You didn't look it up. You've heard it so often that it comes by itself. It would come just as fast on a day when it's nobody's birthday.",
}

# Why the clean solution is written the way it is: fix, make, ai.
CLEAN = {
    "run": [
        "Each line does one thing, so when something breaks, the line number tells you exactly what.",
        "Two lines of output, two `print` lines. Code that matches its result is easy to check.",
        "`\"-\" * 20` says how many there are. Typing 20 dashes by hand makes you count them.",
    ],
    "values": [
        "The text becomes a number once, as it arrives. After that every line can trust it.",
        "The name says what it holds, `minutes`, so `minutes * 7` explains itself.",
        "The brackets show what is being shared by 3. Even where they aren't needed, they help the next reader.",
    ],
    "decide": [
        "Strictest first means each `elif` can be simple. There's no need to write `score >= 65 and score < 80`.",
        "It tidies the answer first and compares once. You don't have to list `if`, `IF` and `If`.",
        "`>= 65` matches the words 65 or over. When code reads like the rule, mistakes stand out.",
    ],
    "loops": [
        "The line that ends the loop sits inside it, where you can see it.",
        "One line does the work, and `range(1, 11)` is the only thing to change for a longer table.",
        "`n + 1` is there because the request said to include it. That small sum is where most loop mistakes live.",
    ],
    "collections": [
        "`[-1]` means the last one, whatever the length. It says what you mean.",
        "Questions live in the list and the loop never mentions one by name. You can add a hundred cards without touching the loop.",
        "`.copy()` makes it plain that the original must stay as it is.",
    ],
    "functions": [
        "It hands the value back and lets the caller decide whether to print it.",
        "It returns the comparison itself. `if ... return True, else return False` says the same thing in four lines.",
        "The odd case is dealt with first and leaves early, so the main line stays simple.",
    ],
    "handling": [
        "Only what can fail is inside the `try`, and it names the one error it expects.",
        "Two different problems, two separate checks: not a number, and a number that makes no sense.",
        "It names `ZeroDivisionError`. A spelling mistake would now be seen straight away.",
    ],
    "files": [
        "One letter changed. `\"a\"` keeps what was there.",
        "It asks everything first and opens the file once. If you stop halfway, no half-finished entry is saved.",
        "It strips the end once, so it works whether or not the file ends with a new line.",
    ],
    "json": [
        "It turns text into data once, at the start, and uses the data from then on.",
        "`add_session` uses `load_sessions`, so there's one place that knows how to read the file.",
        "It checks at the door. Everything after this function can trust that a card has a `q` and an `a`.",
    ],
    "libraries": [
        "It uses a tool that has already been tested by millions of people.",
        "`min` handles the too-few case in one line, and `sample` never touches your list.",
        "The code copies what really happens: two dice, rolled and added.",
    ],
    "apis": [
        "It looks at the status before opening the reply, so bad news never reaches `.json()`.",
        "Success leaves at once, and trouble that can't get better leaves at once. Only 429 goes round again.",
        "The key never appears in the code, and a missing key gives a message a person can act on.",
    ],
    "tests": [
        "Zero is handled first. The tests stayed as they were, because they say what you want.",
        "Each method does one job. The tests read like a list of promises.",
        "`key=len` tells `max` what longest means. The new test shows what went wrong, so it can't come back quietly.",
    ],
    "nextword": [
        "`len(words) - 1` is the number of pairs, not the number of words. It also copes with one word, where there are no pairs at all.",
        "It keeps every repeat, so the list is also the count. Nothing is thrown away before you know what you'll need.",
        "Not knowing is dealt with first and leaves early. A guess can never be mistaken for an answer.",
    ],
}

# Projects: s = starting code, a = one solution, T = checks [answers, code, files, env].
P = []
P.append(
    dict(
        id="savings",
        did="It works out how many weeks of saving something will take",
        after="loops",
        t="Savings planner",
        big="Turn a real question into a small program.",
        story="You want to buy something and you can save a fixed amount each week. How long will it take, and what will you have each week on the way?",
        need=[
            "Ask what you're saving for, the price, and how much you save each week, in that order.",
            "Show one line for each week, like `Week 1: 3000`, until you have enough.",
            "Finish with a line like `You can buy a phone in 4 weeks`.",
            "If the weekly amount is 0 or less, show `Save something each week first` and nothing about weeks.",
        ],
        s="",
        i=["phone", "10000", "3000"],
        a='item = input("Saving for? ")\nprice = int(input("Price? "))\nweekly = int(input("Each week? "))\nif weekly <= 0:\n    print("Save something each week first")\nelse:\n    saved = 0\n    week = 0\n    while saved < price:\n        week += 1\n        saved += weekly\n        print(f"Week {week}: {saved}")\n    print(f"You can buy a {item} in {week} weeks")',
        h=[
            "Start small: ask the three questions and print them back. Then add the loop.",
            "You don't know how many weeks it takes, so use `while`. What has to change on every turn?",
            "Check for a bad weekly amount before the loop starts, or it will never end.",
        ],
        T=[
            (
                ["phone", "10000", "3000"],
                'assert "Week 1: 3000" in out and "Week 4: 12000" in out, "For a phone at 10000, saving 3000, it should show Week 1: 3000 up to Week 4: 12000."\nassert "Week 5" not in out, "It should stop as soon as there is enough."\nassert "You can buy a phone in 4 weeks" in out, "The last line should be: You can buy a phone in 4 weeks"',
            ),
            (
                ["book", "2000", "500"],
                'assert "Week 4: 2000" in out and "Week 5" not in out, "When the savings reach the price exactly, that week is enough. Try 2000 and 500."\nassert "You can buy a book in 4 weeks" in out, "It should name what you\'re saving for."',
            ),
            (
                ["bag", "500", "0"],
                'assert "Save something each week first" in out, "Saving 0 each week should show: Save something each week first"\nassert "Week" not in out, "With 0 a week, there should be no weeks."',
            ),
        ],
        own=[
            "Add bank interest, or a week when you had to skip.",
            "Show how much is left each week as well.",
            "Ask someone you know what they're saving for, and run it for them.",
        ],
    )
)

P.append(
    dict(
        id="quizgame",
        did="It keeps asking what I got wrong until I know it",
        after="functions",
        t="Quiz game",
        big="The first real version of your study companion.",
        story="Make a quiz that keeps asking what you got wrong until you know it. You'll use it on yourself for the rest of the course.",
        need=[
            "Keep the questions in a list called `cards`, with at least five, each with `q` and `a`.",
            "Write `ask(card)`. It asks one question and returns True or False. Capitals and spaces at the ends don't matter.",
            "Go through every card once and show `Round 1: 3/5` with the real numbers.",
            "Then ask only the ones that were wrong, as round 2, and so on until nothing is wrong. Finish with `All done`.",
        ],
        s="cards = [\n    {\"q\": \"What does input give you?\", \"a\": \"text\"},\n]\n",
        i=["text"],
        a='cards = [\n    {"q": "What does input give you?", "a": "text"},\n    {"q": "First position in a list?", "a": "0"},\n    {"q": "Word that starts a decision?", "a": "if"},\n    {"q": "Word that hands a value back?", "a": "return"},\n    {"q": "What is an endless loop called?", "a": "infinite loop"},\n]\n\ndef ask(card):\n    reply = input(card["q"] + " ")\n    return reply.strip().lower() == card["a"].lower()\n\nleft = cards\nround_no = 0\nwhile left:\n    round_no += 1\n    wrong = []\n    for card in left:\n        if not ask(card):\n            wrong.append(card)\n    print(f"Round {round_no}: {len(left) - len(wrong)}/{len(left)}")\n    left = wrong\nprint("All done")',
        h=[
            "Get one round working first. Collect the wrong cards in a new list as you go.",
            "After a round, the wrong list becomes the next round's list.",
            "`while left:` carries on as long as the list isn't empty.",
        ],
        T=[
            (
                "cards",
                'c=ns.get("cards")\nassert isinstance(c,list) and len(c)>=5, "cards needs at least five questions."\nassert callable(ns.get("ask")), "I can\'t find a function called ask."\nassert "Round 1: %d/%d" % (len(c),len(c)) in out, "With every answer right, round 1 should show a full score."\nassert "All done" in out and "Round 2" not in out, "When nothing is wrong, it should finish with All done and no second round."',
            ),
            (
                "cards-miss",
                'c=ns["cards"]\nn=len(c)\nassert "Round 1: %d/%d" % (n-2,n) in out, "I got two wrong in round 1, so it should show %d/%d." % (n-2,n)\nassert "Round 2: 2/2" in out, "Round 2 should ask only the two I got wrong, and show 2/2."\nassert "All done" in out, "It should finish with All done."',
            ),
        ],
        own=[
            "Fill it with cards from a subject you're studying now.",
            "Show the right answer after a wrong one.",
            "Mix up the order each round, with `random.shuffle`, after lesson 10.",
        ],
    )
)

P.append(
    dict(
        id="tracker",
        did="It remembers every study session and shows me where I stopped",
        after="json",
        t="Study tracker",
        big="Data that is still there tomorrow.",
        story="This is the program that stops you losing track. It remembers every session, and tells you where you stopped.",
        need=[
            "When it starts, load the sessions from `study.json`. If there's no file yet, start with none.",
            "Show where you stopped: `Last time: loops, 25 minutes`. If there's nothing yet, show `Welcome`.",
            "Ask what you studied and for how many minutes. Keep asking for the minutes until you get a whole number above 0.",
            "Save the session as `{\"topic\": ..., \"minutes\": ...}` in the list, then show `Total: 65 minutes`.",
        ],
        s="import json\n",
        i=["lists", "forty", "40"],
        F={"study.json": '[{"topic": "loops", "minutes": 25}]'},
        a='import json\n\ndef load(path):\n    try:\n        with open(path) as f:\n            return json.load(f)\n    except FileNotFoundError:\n        return []\n\ndef ask_minutes():\n    while True:\n        try:\n            n = int(input("Minutes? "))\n        except ValueError:\n            print("Please type a whole number")\n            continue\n        if n > 0:\n            return n\n        print("It has to be above 0")\n\nsessions = load("study.json")\nif sessions:\n    last = sessions[-1]\n    print(f"Last time: {last[\'topic\']}, {last[\'minutes\']} minutes")\nelse:\n    print("Welcome")\n\ntopic = input("What did you study? ")\nminutes = ask_minutes()\nsessions.append({"topic": topic, "minutes": minutes})\nwith open("study.json", "w") as f:\n    json.dump(sessions, f)\nprint(f"Total: {sum(s[\'minutes\'] for s in sessions)} minutes")',
        h=[
            "Build it in this order: load, show, ask, save. Run it after each one.",
            "For the minutes: `while True:` with a `try` inside, and leave with `return` or `break` when the number is good.",
            "To add them up, start a total at 0 and go through the sessions.",
        ],
        T=[
            (
                ["lists", "40"],
                'import json\nassert "Last time: loops, 25 minutes" in out, "study.json already had loops for 25 minutes, so it should show: Last time: loops, 25 minutes"\nassert "Total: 65 minutes" in out, "25 and 40 should give Total: 65 minutes."\nassert json.loads(files["study.json"])==[{"topic":"loops","minutes":25},{"topic":"lists","minutes":40}], "study.json should now hold both sessions, in order, with minutes saved as numbers."',
                {"study.json": '[{"topic": "loops", "minutes": 25}]'},
            ),
            (
                ["files", "soon", "-5", "0", "30"],
                'import json\nassert "Welcome" in out, "With no file yet, it should show Welcome."\nassert "Total: 30 minutes" in out, "It should ask again after soon, -5 and 0, then accept 30."\nassert json.loads(files["study.json"])==[{"topic":"files","minutes":30}], "Only the good answer should be saved."',
            ),
        ],
        own=[
            "Show the total for each topic.",
            "Add where you're stuck and what's next, like your three-line log.",
            "Run it on your own computer at the end of every session this week.",
        ],
    )
)

P.append(
    dict(
        id="companion",
        did="It brings back what I find hard, saves my progress, and has its own tests",
        after="tests",
        t="Study companion",
        big="A finished program, with tests, that you can show anyone.",
        story="Put it all together: cards, scores, saved progress and tests. It should bring back what you find hard more often than what you know. This is the one to put on GitHub.",
        need=[
            "Write a class `Companion`. `add(q, a)` stores a card, and `answer(q, reply)` returns True or False, ignoring capitals and spaces at the ends.",
            "Every card has a level, starting at 0. A right answer adds 1, up to 5. A wrong answer sets it back to 0. `level(q)` returns it.",
            "`next_card()` returns the question with the lowest level. If two are equal, the one added first. With no cards, it returns `None`.",
            "`save(path)` and `Companion.load(path)` keep the cards and their levels in a JSON file. Loading a missing file gives an empty companion.",
            "At least five tests, with names starting `test_`, and all of them pass.",
        ],
        s="import json\n\nclass Companion:\n    def __init__(self):\n        self.cards = []\n",
        a='import json\n\nclass Companion:\n    def __init__(self):\n        self.cards = []\n\n    def add(self, q, a):\n        self.cards.append({"q": q, "a": a, "level": 0})\n\n    def find(self, q):\n        for card in self.cards:\n            if card["q"] == q:\n                return card\n        raise KeyError(q)\n\n    def answer(self, q, reply):\n        card = self.find(q)\n        ok = reply.strip().lower() == card["a"].strip().lower()\n        card["level"] = min(card["level"] + 1, 5) if ok else 0\n        return ok\n\n    def level(self, q):\n        return self.find(q)["level"]\n\n    def next_card(self):\n        if not self.cards:\n            return None\n        return min(self.cards, key=lambda card: card["level"])["q"]\n\n    def save(self, path):\n        with open(path, "w") as f:\n            json.dump(self.cards, f)\n\n    @classmethod\n    def load(cls, path):\n        c = cls()\n        try:\n            with open(path) as f:\n                c.cards = json.load(f)\n        except FileNotFoundError:\n            pass\n        return c\n\ndef example():\n    c = Companion()\n    c.add("Starts a decision?", "if")\n    c.add("Hands a value back?", "return")\n    return c\n\ndef test_right_answer():\n    assert example().answer("Starts a decision?", " IF ") is True\n\ndef test_wrong_answer_resets():\n    c = example()\n    c.answer("Starts a decision?", "if")\n    c.answer("Starts a decision?", "for")\n    assert c.level("Starts a decision?") == 0\n\ndef test_hard_cards_come_first():\n    c = example()\n    c.answer("Starts a decision?", "if")\n    assert c.next_card() == "Hands a value back?"\n\ndef test_empty():\n    assert Companion().next_card() is None\n\ndef test_saved_progress_comes_back():\n    c = example()\n    c.answer("Starts a decision?", "if")\n    c.save("cards.json")\n    assert Companion.load("cards.json").level("Starts a decision?") == 1',
        h=[
            "Do one requirement at a time, and write its test before you go on.",
            "A card can be a dictionary: `{\"q\": q, \"a\": a, \"level\": 0}`. A small `find(q)` method saves repeating a loop.",
            "`load` belongs to the class, not to one companion. Put `@classmethod` above `def load(cls, path):`, make one with `c = cls()`, fill it and return it.",
        ],
        T=[
            (
                [],
                'C=ns.get("Companion")\nassert C, "I can\'t find a class called Companion."\nc=C()\nfor m in ("add","answer","level","next_card","save","load"):\n    assert hasattr(C,m), "Companion still needs %s." % m\nassert c.next_card() is None, "With no cards, next_card should return None."\nc.add("Q1","If"); c.add("Q2","two")\nassert c.level("Q1")==0, "A new card starts at level 0."\nassert c.next_card()=="Q1", "When levels are equal, the card added first comes first."\nassert c.answer("Q1"," if ") is True, "Capitals and spaces at the ends shouldn\'t matter."\nassert c.level("Q1")==1 and c.next_card()=="Q2", "After a right answer, Q1 goes to level 1, so Q2 comes next."\nfor _ in range(9): c.answer("Q1","if")\nassert c.level("Q1")==5, "A level stops at 5."\nc.save("t.json"); d=C.load("t.json")\nassert d.level("Q1")==5 and d.next_card()=="Q2", "After saving and loading, the levels should be the same."\nassert c.answer("Q1","no") is False and c.level("Q1")==0, "A wrong answer returns False and sets the level back to 0."\nassert C.load("missing.json").next_card() is None, "Loading a file that isn\'t there should give an empty companion."\nt=[k for k in ns if k.startswith("test_")]\nassert len(t)>=5, "Write at least five tests. I found %d." % len(t)\nassert "FAILED" not in out, "One of your own tests fails."',
            )
        ],
        own=[
            "Put it on GitHub with a README that says what it does, how to run it and what you'd add next.",
            "Ask a friend to use it with their own cards. Watch, and don't help.",
            "Later, let an AI model write the cards, and check every one before you save it.",
        ],
    )
)
