# Lessons 1-6. Options: the first one is always the right answer; the page shuffles them.
A = []
A.append(
    dict(
        id="run",
        t="Run a program and read an error",
        vid=288,
        big="Python stops instead of guessing.",
        read=[
            "A program is a list of instructions in a plain text file. Python starts at the top and does one line at a time. It can't see what you meant, only what you typed.",
            "That's why errors exist. When a line makes no sense, Python stops right there. A guess could delete the wrong file or charge the wrong person, so stopping is the safe choice.",
            "An error message is a report, not a telling-off. The last line says what went wrong. The lines above say where. So read the last line first, then go up to find the line number.",
            "There are two kinds. A `SyntaxError` means Python couldn't read the file at all, so nothing ran. Any other error happens while running, so every line above it already did its work.",
        ],
        say=[
            "Think of Python as a very fast, very literal assistant.",
            "You hand it a list of instructions. It starts at the top, and does them one at a time.",
            "If one line makes no sense, it stops, and tells you where.",
            "It could guess what you meant. But a wrong guess might delete the wrong file. So stopping is the safe thing to do.",
            "When you see an error, don't read it from the top. Jump to the last line. That's what went wrong.",
            "Then look just above it, for the line number. That's where.",
            "So, an error is a report. What went wrong, and where.",
        ],
        see='print("Good morning")\nprint("Time to study")\nprint(mesage)\nprint("Bye")',
        notes={
            1: "Python starts at the top. This line shows some text.",
            2: "First line done. It moves to the next one.",
            3: "`mesage` has no quotes, so Python looks for something with that name. There isn't one, so it stops here. Line 4 never runs.",
        },
        terms=[
            ("Interpreter", "The program called Python that reads your file and carries it out."),
            (
                "Terminal",
                "A window where you type commands to the computer instead of clicking. `python hello.py` typed there runs your file.",
            ),
            ("Traceback", "The full error report. It traces back through the lines that led to the problem."),
            ("Syntax", "The spelling and grammar rules of the language."),
            (
                "Bug",
                "Any gap between what you wanted and what you wrote. The program can run perfectly and still have one.",
            ),
            ("Editor", "Where you write code. VS Code is free and widely used."),
        ],
        quiz=[
            (
                "What does this show?",
                'print("A")\nprint(b)\nprint("C")',
                ["A, then an error", "Only an error, no A", "A, an error, then C"],
                "`b` has no quotes and was never made, so line 2 stops the program. Line 1 had already run.",
            ),
            (
                "What does this show?",
                'print("A")\nprint("B"',
                ["Only an error, no A", "A, then an error", "A and B"],
                "The missing bracket is a `SyntaxError`. Python couldn't read the file, so not even line 1 ran.",
            ),
            (
                "You get a long error report. Which part do you read first?",
                "",
                ["The last line", "The first line", "The longest line"],
                "The last line names the problem. The lines above show where it happened.",
            ),
        ],
        ex=[
            dict(
                k="fix",
                t="Fix three errors",
                q="This has three mistakes. Run it, read the last line of the error, fix that one thing, and run it again. Fix one at a time.",
                s='print("Lesson 1)\nprnt("I can read errors")\nprint(done)',
                a='print("Lesson 1")\nprint("I can read errors")\nprint("done")',
                h=[
                    "Line 1: text needs a quote mark at both ends.",
                    "Line 2: look closely at how `print` is spelled. Line 3: is `done` meant to be text?",
                ],
                T=[
                    (
                        [],
                        'assert out.split("\\n")[:3]==["Lesson 1","I can read errors","done"], "It should show Lesson 1, then I can read errors, then done, each on its own line."',
                    )
                ],
            ),
            dict(
                k="make",
                t="Your study companion says hello",
                q="From a blank page, write a program that shows exactly two lines: `Study companion` and then `What did you learn today?`",
                s='',
                a='print("Study companion")\nprint("What did you learn today?")',
                h=["You need `print` twice.", "Text goes inside quotes, inside the brackets: `print(\"...\")`."],
                T=[
                    (
                        [],
                        'assert out.strip()=="Study companion\\nWhat did you learn today?", "Check the two lines match exactly, including the capital letters and the question mark."',
                    )
                ],
            ),
            dict(
                k="ai",
                t="Check the AI's work",
                p="Print a three-line welcome for my study app: a title, a line of 20 dashes, then 'Ready?'",
                q="It runs with no error. Does it do what was asked? Compare it with the request, then fix it.",
                s='print("Study companion")\nprint("-" * 2)\nprint("Ready")',
                a='print("Study companion")\nprint("-" * 20)\nprint("Ready?")',
                h=[
                    "Count the dashes. `\"-\" * 5` makes five of them.",
                    "Look at the last line of the request, right down to the punctuation.",
                ],
                T=[
                    (
                        [],
                        'L=out.strip().split("\\n")\nassert len(L)==3, "It should show three lines."\nassert L[1]=="-"*20, "The second line should be exactly 20 dashes. You have %d." % len(L[1])\nassert L[2]=="Ready?", "The request says Ready? with a question mark."',
                    )
                ],
            ),
        ],
        why=(
            "Why does Python stop at an error instead of skipping that line and carrying on?",
            "Later lines often depend on earlier ones. Carrying on after a broken line could do real damage with wrong information, so it stops and tells you where.",
        ),
        ai=dict(
            keep=[
                "Reading the last line of an error",
                "Finding the line it points to",
                "Noticing when a program runs but does the wrong thing",
            ],
            give=["Explaining an error in simpler words", "Suggesting what usually causes it"],
            prompt="Explain this Python error to a beginner. Tell me what it means and which line to look at. Don't write the fix. Ask me one question that helps me find it.\n\n[paste the error and your code]",
            check=[
                "Does its explanation match the line number in the report?",
                "Can you now fix it without pasting its code?",
            ],
        ),
        own=[
            "Install Python from python.org and VS Code from code.visualstudio.com. Both are free.",
            "Make a file called `hello.py` with one `print` line.",
            "Save the file with Ctrl and S, or Cmd and S on a Mac. Forgetting this catches everyone: Python runs the last saved version, so your new line seems to be ignored.",
            "Open the terminal in VS Code and type `python hello.py`. If that isn't found, try `python3 hello.py` on Mac or `py hello.py` on Windows.",
        ],
    )
)

A.append(
    dict(
        id="values",
        t="Names, numbers and text",
        vid=288,
        big="A variable is a name tag. The type decides what you can do.",
        read=[
            "`score = 7` makes the value 7 and ties the name tag `score` to it. The `=` means \"is now\", not \"equals\". That's why `score = score + 1` makes sense: work out the right side first, then move the tag.",
            "Every value has a type, and the type decides what `+` does. With numbers it adds, so `2 + 2` is `4`. With text it joins, so `\"2\" + \"2\"` is `\"22\"`.",
            "`input` always gives you text. A keyboard only sends characters, and Python can't know if `08` is a number, a door code or a month. It hands over exactly what was typed and lets you decide. `int(...)` is you deciding.",
            "Python refuses `\"5\" + 5` because two answers are sensible: 10 or `\"55\"`. It won't guess which one you want.",
        ],
        say=[
            "Picture a value sitting on a table, and a name tag tied to it.",
            "When you write score equals seven, you make the value seven, and tie the tag score to it.",
            "So read the equals sign as, is now. Score is now seven.",
            "Next, every value has a type. The two you'll meet first are numbers and text.",
            "Two plus two, as numbers, is four. But as text, plus means join. So you get twenty-two.",
            "Here's the one that catches everybody. Whatever someone types in always arrives as text, even when it looks like a number.",
            "If you want a number, wrap it in int. That's you telling Python, treat this as a number.",
        ],
        see='age = "20"\nprint(age + age)\nage = int(age)\nprint(age + age)',
        notes={
            1: "Quotes, so this is text. The tag `age` is tied to it.",
            2: "`+` on text joins.",
            3: "`int` makes a new number from the text, and the tag moves to it.",
            4: "Same line as before, but now the type is a number, so `+` adds.",
        },
        terms=[
            ("String", "The proper word for text. Often shortened to `str`."),
            ("Integer and float", "A whole number, like `7`, and a number with a decimal point, like `7.5`."),
            ("Assignment", "Tying a name to a value with `=`."),
            ("Casting", "Making a value of another type, like `int(\"7\")`."),
            ("f-string", "Text with gaps Python fills in: `f\"Hi {name}\"`. The `f` switches the gaps on."),
            (
                "Floating point",
                "Decimals are stored in twos, not tens, so `0.1 + 0.2` gives `0.30000000000000004`. That's normal in nearly every language.",
            ),
        ],
        quiz=[
            (
                "What does this show?",
                'a = "3"\nb = "4"\nprint(a + b)',
                ["34", "7", "An error"],
                "Both are text, so `+` joins them.",
            ),
            (
                "What does this show?",
                'x = 5\ny = x\nx = 9\nprint(y)',
                ["5", "9", "An error"],
                "`y` was tied to the value 5. Moving the tag `x` to 9 doesn't move `y`.",
            ),
            (
                "Someone types 10. What does this show?",
                'n = input("Number: ")\nprint(n * 2)',
                ["1010", "20", "An error"],
                "`input` gives text, and text times 2 repeats it.",
            ),
        ],
        ex=[
            dict(
                k="fix",
                t="Make it add",
                q="Typing 5 and 7 should show `Total: 12`. Right now it shows 57. Fix it.",
                s='a = input("First: ")\nb = input("Second: ")\nprint("Total:", a + b)',
                a='a = int(input("First: "))\nb = int(input("Second: "))\nprint("Total:", a + b)',
                i=["5", "7"],
                h=["What type does `input` give you?", "Wrap each `input(...)` in `int(...)`."],
                T=[
                    (["5", "7"], 'assert "Total: 12" in out, "With 5 and 7 it should show Total: 12."'),
                    (
                        ["100", "1"],
                        'assert "Total: 101" in out, "It should work for other numbers too. Try 100 and 1."',
                    ),
                ],
            ),
            dict(
                k="make",
                t="Minutes in a week",
                q="Ask for a name, then for how many minutes they study a day. For Ada and 30, the last line should be `Ada studies 210 minutes a week`.",
                s='',
                a='name = input("Name: ")\nminutes = int(input("Minutes a day: "))\nprint(f"{name} studies {minutes * 7} minutes a week")',
                i=["Ada", "30"],
                h=[
                    "You need two `input` lines, and only one of them should become a number.",
                    "A week is `minutes * 7`. An f-string puts it in the sentence: `f\"{name} studies ...\"`.",
                ],
                T=[
                    (
                        ["Ada", "30"],
                        'assert out.strip().split("\\n")[-1]=="Ada studies 210 minutes a week", "For Ada and 30, the last line should be: Ada studies 210 minutes a week"',
                    ),
                    (
                        ["Tunde", "45"],
                        'assert out.strip().split("\\n")[-1]=="Tunde studies 315 minutes a week", "It should work for anyone. Try Tunde and 45, which makes 315."',
                    ),
                ],
            ),
            dict(
                k="ai",
                t="Check the AI's work",
                p="Ask for three test scores and print the average.",
                q="It runs and shows a number. Work out the average of 6, 7 and 8 in your head, then compare. Fix it.",
                s='a = int(input("Score 1: "))\nb = int(input("Score 2: "))\nc = int(input("Score 3: "))\nprint("Average:", a + b + c / 3)',
                a='a = int(input("Score 1: "))\nb = int(input("Score 2: "))\nc = int(input("Score 3: "))\nprint("Average:", (a + b + c) / 3)',
                i=["6", "7", "8"],
                h=[
                    "The average of 6, 7 and 8 is 7. What does the program say?",
                    "Dividing happens before adding, just like in maths. Brackets change that.",
                ],
                T=[
                    (["6", "7", "8"], 'assert "Average: 7.0" in out, "The average of 6, 7 and 8 is 7.0."'),
                    (["10", "10", "10"], 'assert "Average: 10.0" in out, "Three scores of 10 should average 10.0."'),
                ],
            ),
        ],
        why=(
            "Why does `input` give you text even when someone types a number?",
            "Python can't know what the typing means. 08 could be a number, a month or part of a code. Giving back exactly what was typed loses nothing, and you choose what to turn it into.",
        ),
        ai=dict(
            keep=[
                "Knowing the type of every value in your program",
                "Working out one answer by hand before you trust the code",
            ],
            give=["Tidying up how a message is worded", "Remembering formatting details, like two decimal places"],
            prompt="Here is my code. Quiz me on the type of each variable, one at a time. Tell me if I'm right and why. Don't change the code.\n\n[paste your code]",
            check=[
                "Try one example you can do in your head.",
                "Try a second example with different numbers. Wrong code can be right once by luck.",
            ],
        ),
        own=[],
    )
)

A.append(
    dict(
        id="decide",
        t="Making decisions",
        vid=6624,
        big="Only the first true branch runs.",
        read=[
            "A comparison like `score >= 60` is a question with two possible answers: `True` or `False`. `if` runs its block only when the answer is `True`.",
            "Python checks `if`, then each `elif`, in order. The first true one runs and the rest are skipped, even if they're true too. So order matters: put the strictest test first.",
            "The spaces at the start of a line aren't decoration. They're how Python knows which lines belong to the `if`. Many other languages use curly brackets for that job.",
            "`=` ties a name to a value. `==` asks if two things are the same. They need different symbols because they do completely different jobs.",
        ],
        say=[
            "Decisions in code are yes or no questions.",
            "Is the score sixty or more? The answer is either true, or false.",
            "If it's true, Python does the indented lines underneath. If not, it skips them.",
            "When you have several choices, Python checks them from the top.",
            "The first one that's true wins, and everything after it is skipped.",
            "So put the strictest check first. If you ask, is it above fifty, before, is it above eighty, then a ninety gets caught by the first question.",
            "And watch the edges. Is exactly sixty a pass? Decide, then test exactly sixty.",
        ],
        see='score = 72\nif score >= 80:\n    grade = "A"\nelif score >= 60:\n    grade = "B"\nelse:\n    grade = "C"\nprint(grade)',
        notes={
            1: "The tag `score` is tied to 72.",
            2: "Is 72 at least 80? No. Skip the indented line.",
            4: "Is 72 at least 60? Yes. This branch runs.",
            5: "The grade is set. The `else` below is now skipped.",
            8: "All the branches meet again here.",
        },
        terms=[
            ("Boolean", "A value that is only ever `True` or `False`."),
            ("Condition", "The question after `if`."),
            ("Block", "The indented lines that belong together."),
            (
                "Edge case",
                "An input right at a limit, or an odd one: exactly 60, zero, or nothing typed. Most bugs live here.",
            ),
            ("`and`, `or`, `not`", "Ways to join questions. With `and`, both must be true. With `or`, one is enough."),
            ("Case-sensitive", "To Python, `Yes` and `yes` are different text."),
        ],
        quiz=[
            (
                "What does this show?",
                'n = 90\nif n > 50:\n    print("Pass")\nelif n > 80:\n    print("Great")',
                ["Pass", "Great", "Pass and Great"],
                "The first true check wins. 90 is over 50, so Python never reaches the second one.",
            ),
            (
                "What does this show?",
                'x = 3\nif x == 5:\n    print("A")\nprint("B")',
                ["B", "A and B", "Nothing"],
                "Only `print(\"A\")` is indented. The last line isn't part of the `if`, so it always runs.",
            ),
            (
                "Which one is true for 18, 19 and 20, but not for 17?",
                "",
                ["age >= 18", "age > 18", "age = 18"],
                "`>=` includes the limit itself. `age > 18` would leave out 18.",
            ),
        ],
        ex=[
            dict(
                k="fix",
                t="Everyone gets a C",
                q="90 should show `A`, 70 should show `B` and 55 should show `C`. Below 50 is `Try again`. Fix it.",
                s='score = int(input("Score: "))\nif score >= 50:\n    print("C")\nelif score >= 65:\n    print("B")\nelif score >= 80:\n    print("A")\nelse:\n    print("Try again")',
                a='score = int(input("Score: "))\nif score >= 80:\n    print("A")\nelif score >= 65:\n    print("B")\nelif score >= 50:\n    print("C")\nelse:\n    print("Try again")',
                i=["90"],
                h=["90 is also more than 50. Which check does Python reach first?", "Put the highest limit first."],
                T=[
                    (["90"], 'assert out.strip().endswith("A"), "90 should be an A."'),
                    (["70"], 'assert out.strip().endswith("B"), "70 should be a B."'),
                    (["55"], 'assert out.strip().endswith("C"), "55 should be a C."'),
                    (["50"], 'assert out.strip().endswith("C"), "Exactly 50 should still be a C."'),
                    (["20"], 'assert "Try again" in out, "20 should show Try again."'),
                ],
            ),
            dict(
                k="make",
                t="Mark one quiz question",
                q="Ask: `Which word starts a decision? ` If the answer is `if`, show `Correct`. Otherwise show `Not yet`. Accept `IF` and extra spaces too.",
                s='',
                a='answer = input("Which word starts a decision? ")\nif answer.strip().lower() == "if":\n    print("Correct")\nelse:\n    print("Not yet")',
                i=["if"],
                h=[
                    "`answer.lower()` gives a small-letter copy. `answer.strip()` removes spaces at the ends.",
                    "You can join them: `answer.strip().lower() == \"if\"`.",
                ],
                T=[
                    (["if"], 'assert "Correct" in out, "Typing if should show Correct."'),
                    (["  IF "], 'assert "Correct" in out, "Typing IF with spaces around it should count too."'),
                    (["for"], 'assert "Not yet" in out and "Correct" not in out, "Typing for should show Not yet."'),
                ],
            ),
            dict(
                k="ai",
                t="Check the AI's work",
                p="Ask for an age. Entry is free for children under 5 and for people 65 or over. Everyone else pays.",
                q="Test the edges: 4, 5, 64 and 65. One of them is wrong. Fix it.",
                s='age = int(input("Age: "))\nif age < 5 or age > 65:\n    print("Free")\nelse:\n    print("Pay")',
                a='age = int(input("Age: "))\nif age < 5 or age >= 65:\n    print("Free")\nelse:\n    print("Pay")',
                i=["65"],
                h=[
                    "Read the request again. What should happen at exactly 65?",
                    "`>` leaves the limit out. `>=` includes it.",
                ],
                T=[
                    (["65"], 'assert "Free" in out, "Someone who is exactly 65 should get in free."'),
                    (["4"], 'assert "Free" in out, "A 4-year-old should get in free."'),
                    (["5"], 'assert "Pay" in out, "A 5-year-old is not under 5, so they pay."'),
                    (["64"], 'assert "Pay" in out, "64 is not 65 or over, so they pay."'),
                ],
            ),
        ],
        why=(
            "Why does the order of `if` and `elif` matter, even when every check is written correctly?",
            "Python takes the first branch that's true and skips the rest. A loose check near the top catches cases that a stricter one below was meant for.",
        ),
        ai=dict(
            keep=["Deciding what the rules are, including at the edges", "Testing exactly at each limit"],
            give=["Turning a clear list of rules into `if` and `elif`", "Listing edge cases you may have missed"],
            prompt="Here are my rules: [write them in plain words]. Before writing any code, list the edge cases and ask me what should happen in each one.",
            check=[
                "Test one below, exactly at, and one above every limit.",
                "Read the code back as a sentence. Does it say what your rule says?",
            ],
        ),
        own=[],
    )
)

A.append(
    dict(
        id="loops",
        t="Repeating with loops",
        vid=9983,
        big="Something must change on every turn, or it never ends.",
        read=[
            "A loop runs the same lines again and again so you don't have to copy them. `for` is for going through things you already have. `while` is for repeating until something changes.",
            "`range(1, 4)` gives 1, 2, 3. It stops before the 4. That looks odd, but it means `range(5)` gives exactly five numbers, 0 to 4, and `range(0, 5)` joins `range(5, 10)` with no overlap.",
            "To add things up, start with an empty total before the loop and add to it on each turn. If you set the total inside the loop, it goes back to zero every time.",
            "A `while` loop checks its question before each turn. If nothing inside the loop changes the answer, it runs forever. When you see `while`, look for the line that will end it.",
        ],
        say=[
            "A loop is how you say, do this again.",
            "Use a for loop when you already have the things to go through, like ten questions.",
            "Use a while loop when you're waiting for something to change, like the right password.",
            "Now, range. Range one to four gives you one, two, three. It stops just before the four.",
            "Why? Because then range five gives you exactly five numbers. Zero, one, two, three, four.",
            "If you're adding things up, start your total at zero before the loop, not inside it.",
            "And with while, always ask, what in here will make it stop? If the answer is nothing, it will run forever.",
        ],
        see='total = 0\nfor n in range(1, 4):\n    total = total + n\nprint(total)',
        notes={
            1: "The total starts at 0, before the loop.",
            2: [
                "First turn: `n` is 1.",
                "Back to the top: `n` is 2.",
                "Again: `n` is 3.",
                "Nothing left in the range, so the loop ends. It never gave us 4.",
            ],
            3: ["Add 1 to the total.", "Add 2.", "Add 3."],
            4: "Not indented, so it runs once, after the loop.",
        },
        terms=[
            ("Iteration", "One turn of a loop. To iterate means to go through things one by one."),
            ("Off-by-one error", "Going one too far or stopping one too early. It's so common it has its own name."),
            ("Infinite loop", "A loop that never ends. In a terminal, Ctrl and C stops it."),
            ("Accumulator", "A variable that collects a result over many turns, like `total`."),
            ("`break`", "Leave the loop now."),
            ("`+=`", "Short for add and store. `total += n` means `total = total + n`."),
        ],
        quiz=[
            (
                "What does this show?",
                'for i in range(3):\n    print(i, end=" ")',
                ["0 1 2", "1 2 3", "0 1 2 3"],
                "It starts at 0 and stops before 3. That's three numbers.",
            ),
            (
                "What does this show?",
                't = 0\nfor n in [5, 5]:\n    t = 0\n    t = t + n\nprint(t)',
                ["5", "10", "0"],
                "`t` goes back to 0 on every turn, so only the last 5 is counted.",
            ),
            (
                "What happens here?",
                'n = 3\nwhile n > 0:\n    print("Go")',
                ["It never stops", "It shows Go three times", "It shows Go once"],
                "Nothing changes `n`, so `n > 0` is always true.",
            ),
        ],
        ex=[
            dict(
                k="fix",
                t="Stop the runaway loop",
                q="This should show 3, 2, 1 and then `Lift off`. Run it first: it will be stopped for you after a few seconds. Then fix it.",
                s='n = 3\nwhile n > 0:\n    print(n)\nprint("Lift off")',
                a='n = 3\nwhile n > 0:\n    print(n)\n    n = n - 1\nprint("Lift off")',
                h=[
                    "What needs to change on each turn so that `n > 0` becomes false?",
                    "Add `n = n - 1` inside the loop, lined up with `print(n)`.",
                ],
                T=[([], 'assert out.split()==["3","2","1","Lift","off"], "It should show 3, 2, 1, then Lift off."')],
            ),
            dict(
                k="make",
                t="A times table",
                q="Ask for a number and show its times table from 1 to 10. For 7, the first line is `7 x 1 = 7` and the last is `7 x 10 = 70`.",
                s='',
                a='n = int(input("Number: "))\nfor i in range(1, 11):\n    print(f"{n} x {i} = {n * i}")',
                i=["7"],
                h=["To reach 10, the range has to stop at 11.", "Inside the loop: `print(f\"{n} x {i} = {n * i}\")`."],
                T=[
                    (
                        ["7"],
                        'assert "7 x 1 = 7" in out, "The first line should be 7 x 1 = 7."\nassert "7 x 10 = 70" in out, "It should go all the way to 7 x 10 = 70."\nassert "x 11" not in out and "x 0 " not in out, "It should start at 1 and stop at 10."',
                    ),
                    (["12"], 'assert "12 x 9 = 108" in out, "It should work for other numbers, like 12."'),
                ],
            ),
            dict(
                k="ai",
                t="Check the AI's work",
                p="Ask for a number and add up every number from 1 to that number, including it.",
                q="1 + 2 + 3 + 4 is 10. Type 4 and see what you get. Then fix it.",
                s='n = int(input("Up to: "))\ntotal = 0\nfor i in range(1, n):\n    total += i\nprint(total)',
                a='n = int(input("Up to: "))\ntotal = 0\nfor i in range(1, n + 1):\n    total += i\nprint(total)',
                i=["4"],
                h=["Which number is missing from the total?", "`range` stops before its end. Ask for one more."],
                T=[
                    (["4"], 'assert out.strip().split("\\n")[-1].endswith("10"), "Up to 4 should give 10."'),
                    (["1"], 'assert out.strip().split("\\n")[-1].endswith("1"), "Up to 1 should give 1."'),
                    (["100"], 'assert out.strip().endswith("5050"), "Up to 100 should give 5050."'),
                ],
            ),
        ],
        why=(
            "Why does `range(5)` stop at 4 and not 5?",
            "It starts at 0, so stopping before 5 gives exactly five numbers. It also means ranges join neatly: 0 up to 5, then 5 up to 10, with nothing repeated.",
        ),
        ai=dict(
            keep=["Spotting a loop that can't end", "Checking the first turn and the last turn"],
            give=["Turning ten repeated lines into a loop", "Showing you a shorter way once yours works"],
            prompt="Here is my loop. Make a table with one row per turn, showing the value of each variable. Leave the last column blank so I can fill in what gets printed, then mark my answers.\n\n[paste your loop]",
            check=[
                "Run it on a tiny case you can count on your fingers.",
                "Check the first and last turn, where off-by-one mistakes hide.",
            ],
        ),
        own=[],
    )
)

A.append(
    dict(
        id="collections",
        t="Lists and dictionaries",
        vid=9983,
        big="Lists keep order. Dictionaries look things up by name.",
        read=[
            "Use a list when order matters or you have many of the same thing: `[4, 9, 7]`. Use a dictionary when each piece has a name: `{\"q\": \"2+2?\", \"a\": \"4\"}`. A list of dictionaries is how a lot of real data looks.",
            "Positions in a list start at 0, because the number means how far from the start. The first item is zero steps away. So a list of 3 items has positions 0, 1 and 2, and asking for `[3]` is an error.",
            "Now the one most tutorials skip. `backup = scores` doesn't copy the list. It ties a second name tag to the same list. Change it through one name and you see the change through both.",
            "Python does this on purpose. Copying a huge list every time you gave it a name would be slow. When you do want a copy, ask for one: `backup = scores.copy()`.",
        ],
        say=[
            "A list is things in a row. A dictionary is things with labels.",
            "If you want the third question, use a list. If you want the answer called a, use a dictionary.",
            "In a list, we count from zero. The number means, how many steps from the start. The first item is zero steps away.",
            "Now, here's something most tutorials skip.",
            "Say you have a list called scores, and you write, backup equals scores.",
            "That doesn't make a second list. It ties a second name tag to the same one.",
            "So if you add to scores, backup shows it too. They were never two lists.",
            "If you want a real copy, you have to ask for it, with dot copy.",
        ],
        see='scores = [4, 9]\nbackup = scores\nsafe = scores.copy()\nscores.append(7)\nprint(backup)\nprint(safe)',
        notes={
            1: "A list, with the tag `scores`.",
            2: "No new list. `backup` is a second tag on the same one.",
            3: "`.copy()` makes a separate list.",
            4: "Add 7 through `scores`. Watch `backup`: it's the same list.",
            5: "The backup wasn't a backup.",
            6: "The real copy didn't change.",
        },
        terms=[
            ("Index", "A position in a list, starting at 0. `-1` means the last one."),
            ("Key and value", "In a dictionary, the label and what it points to."),
            ("Mutable", "Can be changed after it's made. Lists and dictionaries are. Text and numbers aren't."),
            ("Method", "A function that belongs to a value, called with a dot: `scores.append(7)`."),
            ("Reference", "A name tag pointing at a value. Two references can point at the same thing."),
            (
                "`.get()`",
                "A safe look-up. `card.get(\"hint\")` gives `None` if it's missing, where `card[\"hint\"]` would stop with an error.",
            ),
        ],
        quiz=[
            (
                "What does this show?",
                'x = ["a", "b", "c"]\nprint(x[1])',
                ["b", "a", "c"],
                "Position 0 is a, so position 1 is b.",
            ),
            (
                "What does this show?",
                'a = [1]\nb = a\nb.append(2)\nprint(a)',
                ["[1, 2]", "[1]", "An error"],
                "`a` and `b` are two names for one list.",
            ),
            (
                "What does this show?",
                'd = {"name": "Ada"}\nprint(d["age"])',
                ["An error", "None", "Nothing at all"],
                "There's no key called age, so it's a `KeyError`. `d.get(\"age\")` would give None.",
            ),
        ],
        ex=[
            dict(
                k="fix",
                t="One step too far",
                q="This should show the last topic, `loops`, but it crashes. Fix it so it works for a list of any length.",
                s='topics = ["errors", "text", "loops"]\nprint(topics[len(topics)])',
                a='topics = ["errors", "text", "loops"]\nprint(topics[-1])',
                h=[
                    "There are 3 items. What's the position of the last one?",
                    "Use `topics[len(topics) - 1]`, or the shortcut `topics[-1]`.",
                ],
                T=[
                    (
                        [],
                        'assert out.strip()=="loops", "It should show loops."\nassert "topics[2]" not in src, "That works for three items, but not for other lengths. Count from the end instead."',
                    )
                ],
            ),
            dict(
                k="make",
                t="A quiz with many questions",
                q="Make a list called `cards`. Give it at least three dictionaries, each with a question `q` and an answer `a`. Ask every question using a loop, count the right answers, and finish with a line like `Score: 2/3`.",
                s='cards = [\n    {"q": "What does input give you?", "a": "text"},\n]\n',
                a='cards = [\n    {"q": "What does input give you?", "a": "text"},\n    {"q": "First position in a list?", "a": "0"},\n    {"q": "Word that starts a decision?", "a": "if"},\n]\nright = 0\nfor card in cards:\n    answer = input(card["q"] + " ")\n    if answer == card["a"]:\n        right += 1\nprint(f"Score: {right}/{len(cards)}")',
                i=["text", "0", "for"],
                h=[
                    "Start with `right = 0` before the loop. Then `for card in cards:`",
                    "Inside: ask `input(card[\"q\"] + \" \")`, compare with `card[\"a\"]`, and add 1 when they match. `len(cards)` counts the cards.",
                ],
                T=[
                    (
                        ["zz"] * 30,
                        'c=ns.get("cards")\nassert isinstance(c,list) and len(c)>=3, "cards should be a list with at least three dictionaries in it."\nassert all("q" in x and "a" in x for x in c), "Every card needs a q and an a."\nassert "Score: 0/%d" % len(c) in out, "With every answer wrong, the last line should be Score: 0/%d." % len(c)',
                    ),
                    (
                        "cards",
                        'c=ns["cards"]\nassert "Score: %d/%d" % (len(c),len(c)) in out, "With every answer right, it should be a full score."',
                    ),
                ],
            ),
            dict(
                k="ai",
                t="Check the AI's work",
                p="Show my scores from highest to lowest, but keep the original order in scores for later.",
                q="The first line is right. Is the second one? Fix it.",
                s='scores = [5, 9, 7]\nranked = scores\nranked.sort(reverse=True)\nprint("Ranked:", ranked)\nprint("Original:", scores)',
                a='scores = [5, 9, 7]\nranked = scores.copy()\nranked.sort(reverse=True)\nprint("Ranked:", ranked)\nprint("Original:", scores)',
                h=["How many lists are there really?", "Ask for a copy: `scores.copy()`."],
                T=[
                    (
                        [],
                        'assert "Ranked: [9, 7, 5]" in out, "The first line should be Ranked: [9, 7, 5]."\nassert "Original: [5, 9, 7]" in out, "The original order should still be [5, 9, 7]."',
                    )
                ],
            ),
        ],
        why=(
            "You write `b = a` for a list, change `b`, and `a` changes too. Why?",
            "There was only ever one list. `b = a` ties a second name to it. Any change shows through both names, because they lead to the same place.",
        ),
        ai=dict(
            keep=[
                "Choosing the shape of your data: which parts are lists, which are dictionaries",
                "Knowing when two names share one list",
            ],
            give=["Typing out sample data", "Reshaping data from one form to another"],
            prompt="Make 10 quiz cards about [topic] as a Python list of dictionaries with keys q and a. Keep each answer to one or two words. Mark any answer you're not sure about.",
            check=[
                "Read every fact yourself. A confident wrong answer looks the same as a right one.",
                "Check every card has the same keys.",
            ],
        ),
        own=[],
    )
)

A.append(
    dict(
        id="functions",
        t="Functions",
        vid=288,
        big="`print` shows a value on the screen. `return` hands it back to the program.",
        read=[
            "A function is a job with a name. You write the steps once, then use the name. When something's wrong, there's one place to fix it instead of ten.",
            "Values go in through the brackets and one comes back through `return`. People mix up `print` and `return` because both seem to give an answer. `print` puts words on the screen for a person. `return` gives the value to your program so it can keep working with it.",
            "A function with no `return` hands back `None`, which means nothing. That's where the odd word None on your screen comes from.",
            "Names made inside a function disappear when it ends. That's so two functions can both use a name like `total` without wrecking each other's work.",
        ],
        say=[
            "A function is a job you've given a name to.",
            "Think of a kitchen. You hand an order through the hatch, someone does the work, and a plate comes back.",
            "What you hand in are the arguments. What comes back is the return value.",
            "Now the big mix-up. Print and return are not the same.",
            "Print is the cook shouting the answer. You heard it, but you've got nothing in your hands.",
            "Return is the plate. Now you can use it.",
            "And whatever happens in the kitchen stays there. The names inside a function are gone when it finishes. So two functions can use the same names safely.",
        ],
        see='def double(n):\n    result = n * 2\n    return result\n\na = double(5)\nb = double(a)\nprint(b)',
        notes={
            1: "Python learns the job. It doesn't do it yet.",
            5: "Now call it with 5. Python jumps into the function.",
            2: ["Inside, `n` is 5. This name only exists in here.", "A fresh start: this time `n` is 10."],
            3: ["Hand 10 back. `n` and `result` disappear.", "Hand 20 back."],
            6: "The answer 10 landed in `a`. Now send that in.",
            7: "20 landed in `b`.",
        },
        terms=[
            (
                "Parameter and argument",
                "The name in the definition, and the actual value you send in. In `double(5)`, `n` is the parameter and `5` is the argument.",
            ),
            ("Return value", "What a function hands back."),
            ("`None`", "Python's way of saying nothing here. It isn't zero and it isn't empty text."),
            ("Scope", "Where a name can be used."),
            ("Refactor", "Improve how code is arranged without changing what it does."),
            ("Pure function", "One whose answer depends only on what you give it. These are the easiest to test."),
        ],
        quiz=[
            (
                "What does this show?",
                'def f(x):\n    print(x + 1)\n\ny = f(1)\nprint(y)',
                ["2, then None", "2, then 2", "Only 2"],
                "`f` prints 2 but returns nothing, so `y` is None.",
            ),
            (
                "What does this show?",
                'def f():\n    return 1\n    print("Hi")\n\nprint(f())',
                ["1", "Hi, then 1", "1, then Hi"],
                "`return` ends the function straight away. The next line never runs.",
            ),
            (
                "What does this show?",
                'n = 1\ndef change():\n    n = 5\nchange()\nprint(n)',
                ["1", "5", "An error"],
                "The `n` inside the function is a different name that disappears when it ends.",
            ),
        ],
        ex=[
            dict(
                k="fix",
                t="An answer you can use",
                q="This should show `10`, but it stops with an error about None. Fix the function.",
                s='def add(a, b):\n    print(a + b)\n\ntotal = add(2, 3)\nprint(total * 2)',
                a='def add(a, b):\n    return a + b\n\ntotal = add(2, 3)\nprint(total * 2)',
                h=["What does `add` hand back right now?", "Swap `print` for `return` inside the function."],
                T=[
                    (
                        [],
                        'assert out.strip()=="10", "It should show only 10."\nassert ns["add"](4,4)==8, "add(4, 4) should hand back 8."',
                    )
                ],
            ),
            dict(
                k="make",
                t="Two jobs for your companion",
                q="Write two functions. `is_correct(answer, expected)` returns `True` or `False`, ignoring capitals and spaces at the ends. `score_line(right, total)` returns text like `2/3 (67%)`. Neither should print.",
                s='',
                a='def is_correct(answer, expected):\n    return answer.strip().lower() == expected.strip().lower()\n\ndef score_line(right, total):\n    percent = round(right / total * 100)\n    return f"{right}/{total} ({percent}%)"\n\nprint(is_correct(" IF ", "if"))\nprint(score_line(2, 3))',
                h=[
                    "`return a == b` already gives True or False. You don't need an `if`.",
                    "For the percentage: `round(right / total * 100)`.",
                ],
                T=[
                    (
                        [],
                        'f=ns.get("is_correct"); g=ns.get("score_line")\nassert f, "I can\'t find a function called is_correct."\nassert g, "I can\'t find a function called score_line."\nassert f(" IF ","if") is True, "is_correct with IF and spaces should give True."\nassert f("for","if") is False, "is_correct with a wrong answer should give False. Check it returns, not prints."\nassert g(2,3)=="2/3 (67%)", "score_line(2, 3) should return 2/3 (67%)."\nassert g(5,5)=="5/5 (100%)", "score_line(5, 5) should return 5/5 (100%)."',
                    )
                ],
            ),
            dict(
                k="ai",
                t="Check the AI's work",
                p="Write average(scores) for my study app. New users have no scores yet, so show 0 for them.",
                q="It works for the example. Think about who else will use it, then fix it.",
                s='def average(scores):\n    return sum(scores) / len(scores)\n\nprint(average([6, 7, 8]))',
                a='def average(scores):\n    if not scores:\n        return 0\n    return sum(scores) / len(scores)\n\nprint(average([6, 7, 8]))\nprint(average([]))',
                h=[
                    "Try adding `print(average([]))`. What happens?",
                    "Check for an empty list first: `if not scores:` then `return 0`.",
                ],
                T=[
                    (
                        [],
                        'f=ns["average"]\nassert f([6,7,8])==7, "average([6, 7, 8]) should still be 7."\ntry:\n    r=f([])\nexcept ZeroDivisionError:\n    raise AssertionError("A new user has an empty list, and the program crashes for them.")\nassert r==0, "For an empty list it should give 0."',
                    )
                ],
            ),
        ],
        why=(
            "Your friend's function prints the right answer, but `total = add(2, 3)` leaves `total` as None. What would you tell them?",
            "Printing shows the answer to a person but gives nothing back to the program. The function needs `return`, so the value lands in `total`.",
        ),
        ai=dict(
            keep=[
                "Deciding what goes in and what comes out",
                "Naming functions so the name says the job",
                "Thinking about empty and odd inputs",
            ],
            give=["Filling in a small function once you've described it exactly", "Suggesting clearer names"],
            prompt="Write a Python function called [name]. It takes [inputs]. It returns [output]. For example, [input] gives [output]. If the input is empty, it should [what]. Don't print anything.",
            check=[
                "Call it with your example, an empty value and something odd.",
                "Explain every line out loud. If you can't, ask about that line before you use it.",
            ],
        ),
        own=[],
    )
)
