"""One small project for each lesson that doesn't have a bigger one in lessons_extra.py."""

S = []
S.append(
    dict(
        id="board",
        after="run",
        t="Price board",
        big="Your first finished thing.",
        did="It shows a neat price board for a small shop",
        story="A small shop needs a price board on its screen. You decide the shop, the items and the prices.",
        need=[
            "The first line is the shop's name.",
            "The second line is a row of at least 20 dashes.",
            "Then at least three items, one on each line, each with a price.",
            "The last line is exactly `Thank you`.",
        ],
        s="",
        a='print("Mama Tee Stores")\nprint("-" * 24)\nprint("Rice      1500")\nprint("Beans     1200")\nprint("Oil       2500")\nprint("Thank you")',
        h=[
            "Draw it on paper first. Each line on the paper is one `print`.",
            "`print(\"-\" * 24)` makes a row of dashes. Spaces inside the quotes line up the prices.",
        ],
        T=[
            (
                [],
                'L=[x for x in out.rstrip().split("\\n") if x.strip()]\nassert len(L)>=6, "It needs at least six lines: a name, dashes, three items and Thank you."\nassert set(L[1].strip())=={"-"} and len(L[1].strip())>=20, "The second line should be at least 20 dashes and nothing else."\nassert L[-1].strip()=="Thank you", "The last line should be exactly: Thank you"\nassert sum(any(ch.isdigit() for ch in x) for x in L[2:-1])>=3, "At least three items need a price with numbers in it."\nassert not set(L[0].strip())<={"-"}, "The first line should be the shop\'s name."',
            )
        ],
        own=["Make it for a real shop near you, and show the owner.", "Line up all the prices on the right."],
    )
)

S.append(
    dict(
        id="bill",
        after="values",
        t="Bill splitter",
        big="Real money, so the sums have to be right.",
        did="It works out what each person owes, with delivery included",
        story="Friends order food together. Someone pays, and everyone argues about what they owe. End the argument.",
        need=[
            "Ask for the food total, the delivery cost and the number of people, in that order.",
            "Share both costs equally and show a line like `Each person pays 1750.0`.",
            "Show the full amount too, like `Total: 7000`.",
        ],
        s="",
        i=["6000", "1000", "4"],
        a='food = int(input("Food total? "))\ndelivery = int(input("Delivery? "))\npeople = int(input("How many people? "))\ntotal = food + delivery\nprint(f"Total: {total}")\nprint(f"Each person pays {total / people}")',
        h=[
            "Work out one example by hand first: 6000 and 1000 between 4 people.",
            "Add the two costs before you divide, and turn every answer into a number.",
        ],
        T=[
            (
                ["6000", "1000", "4"],
                'assert "Total: 7000" in out, "6000 and 1000 should give Total: 7000."\nassert "Each person pays 1750.0" in out, "7000 between 4 people is 1750.0 each."',
            ),
            (
                ["900", "100", "3"],
                'assert "Total: 1000" in out and "Each person pays 333.33" in out, "Try 900, 100 and 3. Each person pays a bit over 333."',
            ),
        ],
        own=[
            "Round the amount to the nearest whole number.",
            "Add a tip as a percentage.",
            "Use it the next time you eat with friends.",
        ],
    )
)

S.append(
    dict(
        id="traffic",
        after="decide",
        t="Traffic light",
        big="You make these decisions every day. Now write them down.",
        did="It decides whether a car should go, slow down or stop",
        story="You're driving and you come to a traffic light. You already know what to do. Tell a computer, which knows nothing, including when the light is broken.",
        need=[
            "Ask for the colour of the light, then whether anyone is crossing (`yes` or `no`).",
            "Red shows `Stop`. Yellow shows `Slow down`.",
            "Green shows `Wait` if someone is crossing, and `Go` if not.",
            "Anything else shows `Light not working. Stop and look`.",
            "Capital letters and extra spaces must not matter.",
        ],
        s="",
        i=["Green", "no"],
        a='light = input("What colour is the light? ").strip().lower()\ncrossing = input("Is anyone crossing? ").strip().lower()\nif light == "red":\n    print("Stop")\nelif light == "yellow":\n    print("Slow down")\nelif light == "green" and crossing == "yes":\n    print("Wait")\nelif light == "green":\n    print("Go")\nelse:\n    print("Light not working. Stop and look")',
        h=[
            "Say the rules out loud first, in the order you'd check them.",
            "`and` joins two questions: `light == \"green\" and crossing == \"yes\"`. Which of the two green rules has to come first?",
        ],
        T=[
            (["red", "no"], 'assert out.rstrip().endswith("Stop"), "Red should show Stop."'),
            (
                [" GREEN ", "no"],
                'assert out.rstrip().endswith("Go"), "Green with nobody crossing should show Go, even typed as GREEN with spaces."',
            ),
            (
                ["green", "Yes"],
                'assert out.rstrip().endswith("Wait") and "Go" not in out, "Green with someone crossing should show Wait, and not Go."',
            ),
            (["yellow", "no"], 'assert "Slow down" in out, "Yellow should show Slow down."'),
            (
                ["", "no"],
                'assert "Light not working. Stop and look" in out, "If the light shows nothing, it should be: Light not working. Stop and look"',
            ),
        ],
        own=[
            "Add an ambulance that changes the rules.",
            "After lesson 4, wrap it in a loop so the drive has ten lights.",
            "Pick another daily decision and write it the same way.",
        ],
    )
)

S.append(
    dict(
        id="till",
        after="collections",
        t="Market till",
        big="Look things up by name, and add them up.",
        did="It takes a customer's order and works out the total",
        story="A market seller adds up orders in her head and sometimes gets it wrong. Build her a till.",
        need=[
            "Keep the prices in a dictionary called `prices`: rice 1500, beans 1200 and oil 2500.",
            "Keep asking for items until the answer is `done`.",
            "If the seller doesn't have an item, show `We don't have that` and carry on.",
            "At the end, show how many items and the total, like `2 items, total 4000`.",
        ],
        s="",
        i=["rice", "oil", "done"],
        a='prices = {"rice": 1500, "beans": 1200, "oil": 2500}\nbasket = []\nitem = input("Item? ").strip().lower()\nwhile item != "done":\n    if item in prices:\n        basket.append(item)\n    else:\n        print("We don\'t have that")\n    item = input("Item? ").strip().lower()\ntotal = 0\nfor name in basket:\n    total += prices[name]\nprint(f"{len(basket)} items, total {total}")',
        h=[
            "`item in prices` tells you whether the dictionary has it.",
            "Ask once before the loop, and once more at the end of each turn. That way `done` never gets counted.",
        ],
        T=[
            (
                ["rice", "oil", "done"],
                'assert "2 items, total 4000" in out, "Rice and oil should show: 2 items, total 4000"',
            ),
            (
                ["rice", "rice", "fish", "beans", "done"],
                'assert "We don\'t have that" in out, "Fish isn\'t sold, so it should show: We don\'t have that"\nassert "3 items, total 4200" in out, "Two rice and one beans should show: 3 items, total 4200"',
            ),
            (["done"], 'assert "0 items, total 0" in out, "An empty order should show: 0 items, total 0"'),
        ],
        own=[
            "Use the prices of a real seller you know.",
            "Let people type how many they want.",
            "Show a receipt with a line for each item.",
        ],
    )
)

S.append(
    dict(
        id="atm",
        after="handling",
        t="Cash machine",
        big="People will type anything. Be ready.",
        did="It handles wrong amounts and bad typing without crashing",
        story="A cash machine can't crash because someone pressed the wrong key, and it can't give out money that isn't there.",
        need=[
            "Start with a balance of 5000. Keep asking for an amount until the answer is `quit`, then show `Goodbye`.",
            "If it isn't a whole number, show `Numbers only`.",
            "If it's 0 or less, show `Must be above 0`.",
            "If it's more than the balance, show `Not enough money`.",
            "Otherwise take it off and show a line like `Take 2000. You have 3000 left`.",
        ],
        s="",
        i=["2000", "lots", "9000", "quit"],
        a='balance = 5000\nwhile True:\n    text = input("Amount? ").strip().lower()\n    if text == "quit":\n        break\n    try:\n        amount = int(text)\n    except ValueError:\n        print("Numbers only")\n        continue\n    if amount <= 0:\n        print("Must be above 0")\n    elif amount > balance:\n        print("Not enough money")\n    else:\n        balance -= amount\n        print(f"Take {amount}. You have {balance} left")\nprint("Goodbye")',
        h=[
            "Check for `quit` first, before you try to make it a number.",
            "Only `int(text)` goes in the `try`. After that, use `if` and `elif` for the other rules.",
            "`continue` jumps back to the top of the loop.",
        ],
        T=[
            (
                ["2000", "3000", "quit"],
                'assert "Take 2000. You have 3000 left" in out, "Taking 2000 should show: Take 2000. You have 3000 left"\nassert "Take 3000. You have 0 left" in out, "Taking exactly what is left should work and leave 0."\nassert "Goodbye" in out, "quit should show Goodbye."',
            ),
            (
                ["lots", "-50", "0", "9000", "quit"],
                'assert "Numbers only" in out, "Typing lots should show: Numbers only"\nassert out.count("Must be above 0")==2, "-50 and 0 should each show: Must be above 0"\nassert "Not enough money" in out, "9000 is more than 5000, so it should show: Not enough money"\nassert "Take" not in out, "None of those should give out money."',
            ),
        ],
        own=["Ask for a PIN first, with only three tries.", "Add a daily limit.", "Let people pay money in as well."],
    )
)

S.append(
    dict(
        id="spending",
        after="files",
        t="Spending log",
        big="Where did the money go?",
        did="It saves what I spend and adds it up",
        story="Money disappears and nobody knows where it went. Keep a record that survives closing the program.",
        need=[
            "Ask what you bought, then how much it cost.",
            "Add a line like `food,1500` to `spending.txt`. Never wipe what was there.",
            "If the cost isn't a whole number, show `Not saved. Use a whole number` and save nothing.",
            "Then read the file and show `Spent so far: 4500`, even if this one wasn't saved. With no file yet, that's 0.",
        ],
        s="",
        i=["food", "1500"],
        F={"spending.txt": "transport,3000\n"},
        a='what = input("What did you buy? ")\ntry:\n    cost = int(input("How much? "))\n    with open("spending.txt", "a") as f:\n        f.write(f"{what},{cost}\\n")\nexcept ValueError:\n    print("Not saved. Use a whole number")\n\ntotal = 0\ntry:\n    with open("spending.txt") as f:\n        for line in f:\n            parts = line.strip().split(",")\n            total += int(parts[-1])\nexcept FileNotFoundError:\n    pass\nprint(f"Spent so far: {total}")',
        h=[
            "`line.strip().split(\",\")` turns `food,1500` into a list of two pieces of text.",
            "The number from the file is still text. Turn it into a number before you add it.",
            "The first time, there may be no file to read. Which error is that?",
        ],
        T=[
            (
                ["food", "1500"],
                'assert files["spending.txt"]=="transport,3000\\nfood,1500\\n", "spending.txt should keep transport,3000 and add food,1500 on its own line."\nassert "Spent so far: 4500" in out, "3000 and 1500 should show: Spent so far: 4500"',
                {"spending.txt": "transport,3000\n"},
            ),
            (
                ["shoes", "plenty"],
                'assert "Not saved. Use a whole number" in out, "A cost of plenty should show: Not saved. Use a whole number"\nassert files.get("spending.txt","")=="", "Nothing should be saved when the cost is wrong."\nassert "Spent so far: 0" in out, "With nothing saved yet, it should show: Spent so far: 0"',
            ),
        ],
        own=[
            "Show the total for each kind of thing.",
            "Warn yourself when you pass a limit.",
            "Use it for one week, then look at what you learn.",
        ],
    )
)

S.append(
    dict(
        id="teams",
        after="libraries",
        t="Team picker",
        big="Let the library do the hard part.",
        did="It splits people into fair, random teams",
        story="Picking teams takes ages, and someone always says it isn't fair. Write something nobody can argue with.",
        need=[
            "Write `make_teams(names, n)`. It returns a list of `n` lists.",
            "Everyone is in exactly one team, and teams are different every time.",
            "Team sizes differ by one at most.",
            "The list you were given stays unchanged.",
        ],
        s="import random\n",
        a='import random\n\ndef make_teams(names, n):\n    mixed = random.sample(names, len(names))\n    teams = [[] for _ in range(n)]\n    for i, name in enumerate(mixed):\n        teams[i % n].append(name)\n    return teams\n\nfor team in make_teams(["Ada", "Bola", "Chidi", "Dayo", "Efe"], 2):\n    print(team)',
        h=[
            "Mix the names first, then deal them out like cards, one to each team in turn.",
            "`random.sample(names, len(names))` gives a mixed copy and leaves the original alone.",
            "`i % n` counts 0, 1, 0, 1 for two teams.",
        ],
        T=[
            (
                [],
                'f=ns.get("make_teams")\nassert f, "I can\'t find a function called make_teams."\nN=list("abcdefg")\nt=f(N,3)\nassert isinstance(t,list) and len(t)==3, "make_teams(names, 3) should return a list of 3 teams."\nassert sorted(x for y in t for x in y)==list("abcdefg"), "Everyone should be in exactly one team."\nassert max(map(len,t))-min(map(len,t))<=1, "Team sizes should differ by one at most."\nassert N==list("abcdefg"), "The list of names changed. It should stay the same."\nassert len({str(f(N,3)) for _ in range(30)})>5, "The teams come out the same every time. They should be random."',
            )
        ],
        own=[
            "Keep two people apart who always argue.",
            "Pick a captain for each team.",
            "Use it at your next game or group task.",
        ],
    )
)

S.append(
    dict(
        id="umbrella",
        after="apis",
        t="Umbrella checker",
        big="Ask another program, and expect trouble.",
        did="It asks a weather service whether to carry an umbrella, and copes when the service fails",
        story="You want to know if you need an umbrella before you leave home. A weather service knows. The one here is a practice service with made-up weather, but it fails the way real ones do.",
        need=[
            "Write `advice(city)`. It asks `https://practice.test/weather/` followed by the city in small letters. A good reply looks like `{\"city\": \"Lagos\", \"temp\": 31, \"rain\": true}`.",
            "Return `Take an umbrella` if there's rain, and `No umbrella needed` if not.",
            "If the status is 404, return `I don't know that city`.",
            "For any other bad status, or if it takes too long, return `Try again later`. Try `kano`, which is busy, and `jos`, which never answers.",
        ],
        s="import requests\n",
        a='import requests\n\ndef advice(city):\n    url = "https://practice.test/weather/" + city.strip().lower()\n    try:\n        r = requests.get(url, timeout=10)\n    except requests.Timeout:\n        return "Try again later"\n    if r.status_code == 404:\n        return "I don\'t know that city"\n    if r.status_code != 200:\n        return "Try again later"\n    if r.json()["rain"]:\n        return "Take an umbrella"\n    return "No umbrella needed"\n\nfor city in ["Lagos", "Abuja", "Kano", "Jos", "Atlantis"]:\n    print(city, "-", advice(city))',
        h=[
            "Get Lagos and Abuja working first. Then deal with one kind of trouble at a time.",
            "Waiting too long raises `requests.Timeout`, so the request goes in a `try`.",
            "Check for 404 before the general check for anything that isn't 200.",
        ],
        T=[
            (
                [],
                'f=ns.get("advice")\nassert f, "I can\'t find a function called advice."\nassert f("Lagos")=="Take an umbrella", "Lagos has rain, so it should be: Take an umbrella"\nassert f("abuja")=="No umbrella needed", "Abuja has no rain, so it should be: No umbrella needed"\nassert f("Atlantis")=="I don\'t know that city", "An unknown city should be: I don\'t know that city"\nassert f("Kano")=="Try again later", "Kano is busy (429), so it should be: Try again later"\ntry:\n    r=f("Jos")\nexcept requests.Timeout:\n    raise AssertionError("Jos never answers, and the program crashed instead of coping.")\nassert r=="Try again later", "When there is no answer in time, it should be: Try again later"',
            )
        ],
        own=[
            "Add advice about the heat.",
            "On your own computer, find a free weather API and use real weather. Read its rules first.",
            "Run it every morning for a week.",
        ],
    )
)

# Words people in tech are expected to know, each with a picture from ordinary life.
WORDS = [
    [
        "MVP",
        "Minimum viable product. The simplest version that someone can really use.",
        "A food seller starts with one pot of rice, not a restaurant. If people come back, she adds more.",
    ],
    [
        "Estimate",
        "A time range you think it will take, like 2 to 4 weeks. It's an honest guess, and it changes as you learn more.",
        "\"I'll be there in 20 to 40 minutes, depending on traffic.\"",
    ],
    [
        "Deadline",
        "The date it has to be finished. An estimate isn't a deadline until you agree to one.",
        "The exam is on Friday, however long you think you need.",
    ],
    [
        "Requirements",
        "What it must do, agreed before you build. Also called the spec.",
        "The measurements a tailor takes before cutting the cloth.",
    ],
    [
        "Scope",
        "What's in this version and what isn't. Scope creep is when it quietly keeps growing.",
        "You came to paint one wall, and now you're redoing the house.",
    ],
    ["Front end", "The part people see and touch.", "The dining room in a restaurant."],
    ["Back end", "The part that does the work out of sight.", "The kitchen."],
    [
        "API",
        "The agreed way one program asks another for something.",
        "The waiter who carries your order in and your food out.",
    ],
    [
        "Database",
        "Where a program keeps information so it can find it again quickly.",
        "A well-kept filing cabinet with someone who knows every drawer.",
    ],
    [
        "Repository",
        "A project's folder with its full history. People say repo.",
        "A notebook that remembers every page you ever changed.",
    ],
    [
        "Commit",
        "A saved point in that history, with a note about what changed.",
        "Saving your place in a game before the hard part.",
    ],
    ["Deploy", "Put your work where other people can use it.", "Opening the shop doors."],
    ["Production", "The live version that real people are using.", "The show itself, not the rehearsal."],
    [
        "Debugging",
        "Finding out why it does the wrong thing, then fixing it.",
        "A mechanic listening to the engine before opening it.",
    ],
    [
        "Edge case",
        "An unusual input your program still has to handle.",
        "The guest who is allergic to everything on the menu.",
    ],
    [
        "Framework",
        "Ready-made code that decides how your app is put together, so you fill in the parts.",
        "A house plan with the walls already drawn. Handy, until you need to move a wall you don't understand.",
    ],
    [
        "Latency",
        "The wait before anything comes back, however small the answer is.",
        "The time a shout takes to echo. Shouting a longer word doesn't bring it back sooner.",
    ],
    [
        "Cache",
        "A copy kept close by, so you don't fetch the same thing twice.",
        "Keeping salt on the table instead of walking to the shop each meal.",
    ],
    [
        "Authentication",
        "Proving who you are. What you're allowed to do after that is authorisation.",
        "Your ID gets you into the building. Your key decides which rooms.",
    ],
    [
        "Open source",
        "Code that anyone can read, use and improve, under its licence's rules.",
        "A family recipe that's been published for everyone.",
    ],
]

# What goes on underneath the tools. Question, steps in order, why it matters.
UNDER = [
    [
        "you type a web address and press Enter?",
        [
            "Your browser asks a kind of phone book, called DNS, which computer has that name.",
            "It connects to that computer and sets up a private line, so nobody in between can read it. That's the `s` in `https`.",
            "It sends a request: please give me this page.",
            "The computer, called a server, sends back a status such as `200` for fine or `404` for not found, and the page's HTML.",
            "The HTML mentions more files, such as styles, code and pictures. The browser asks for those too.",
            "The browser works out where everything goes and paints it on your screen.",
        ],
        "When a page is slow or blank, you can ask which step is stuck. Without the steps, all you can do is guess.",
    ],
    [
        "you press a button in an app and it shows Sending?",
        [
            "Code on your phone packs what you typed into a request.",
            "The request travels to a server. On a weak signal, this trip is most of the wait.",
            "The server checks who you are and whether what you sent makes sense.",
            "It saves the change in a database and sends back a status.",
            "The app reads the status and shows Sent, or tells you what went wrong.",
        ],
        "The answer can get lost after the server has saved. If the app just tries again, the same payment or message can go through twice. Good code expects slow answers, no answer and a second tap.",
    ],
    [
        "you run a Python file?",
        [
            "Python reads the whole file and checks its grammar. A `SyntaxError` stops it here, before anything runs.",
            "It runs one line at a time, from the top.",
            "Each value lives in memory, and a name is a tag tied to it.",
            "`print` sends text to the screen. Files are saved to disk.",
            "When the last line finishes, the memory is given back. Only what you saved to a file is still there.",
        ],
        "This is why a program can show some lines and then crash, and why your data disappears when you forget to save it.",
    ],
    [
        "you ask ChatGPT or Claude a question?",
        [
            "Your words are cut into small pieces called tokens.",
            "The model works out how likely each possible next token is, from patterns it learned in training.",
            "It picks one, adds it to the text, and does the same again until the answer is finished.",
            "Some apps also let it search the web or run code, and put what comes back into the text it reads.",
        ],
        "It's built to write a likely answer, and likely isn't the same as true. That's why you check it.",
    ],
]

# Time frames in minutes: [least, most]. Our own guesses until real learners have been timed. A guide, never a deadline.
LESSON_TIME = dict(
    run=(40, 60),
    values=(45, 75),
    decide=(45, 75),
    loops=(60, 90),
    collections=(60, 90),
    functions=(60, 90),
    handling=(45, 75),
    files=(45, 75),
    json=(45, 75),
    libraries=(45, 75),
    apis=(60, 90),
    tests=(75, 120),
    nextword=(60, 90),
)
# For each project: its time frame, and the smallest version worth running first.
PLAN = {
    "board": (15, 30, "The name, the dashes and one item."),
    "bill": (20, 40, "The total for one order, with no delivery and nobody to share with."),
    "traffic": (30, 45, "Red and green only, and nobody crossing."),
    "savings": (30, 60, "One line for each week, with the price and the weekly amount typed into the code."),
    "till": (40, 60, "One item in, its price out."),
    "quizgame": (60, 90, "One round through the cards, with a score."),
    "atm": (45, 75, "One amount, taken from the balance once."),
    "spending": (45, 75, "Save one line to the file, then open the file and look."),
    "tracker": (60, 120, "Load, add one session and save. Show nothing fancy."),
    "teams": (30, 60, "Two teams from a mixed list."),
    "umbrella": (60, 90, "Lagos only, with the good reply."),
    "companion": (180, 360, "`add` and `answer`, with one passing test."),
    "suggest": (60, 120, "One word in, its most common next word out, learned from one sentence."),
}
