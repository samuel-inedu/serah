# The AI lessons, after Python. Options: the first one is always the right answer; the page shuffles them.
AI = []
AI.append(
    dict(
        id="nextword",
        t="How a model picks the next word",
        video=dict(url="https://www.youtube.com/watch?v=LPZh9BOjkQs", by="3Blue1Brown's short film about language models"),
        big="Likely isn't the same as true.",
        read=[
            "Nobody could write a rule for every sentence people might say. So people gave the computer a pile of text and one job: guess the next word. Text marks its own homework, because the real next word is always there to check the guess against.",
            "You can build a tiny one by counting. Go through some text and, for each word, write down every word that came after it. If `good` was followed by `morning` twice and `night` once, `morning` is the likelier guess. To write a line, pick a next word, add it to the end, and do it again from there.",
            "Now teach it `accra is in ghana` and `abuja is in nigeria`. It has seen both countries come after `in`, so it can write `accra is in nigeria`. Every step was likely, and the sentence is false. Nothing broke. It was never checking facts, only what tends to come next.",
            "The models behind ChatGPT and Claude start with the same job, but they don't keep a list of counts. They hold billions of numbers that training adjusts, and they look back over far more than one word, so they can handle sentences nobody has written before. After that, people's feedback trains them to be helpful. They're right far more often than ours will be, and they can still sound sure and be wrong.",
        ],
        say=[
            "Someone sings, happy birthday to. And your head has already said, you.",
            "You didn't look that up. You've just heard it many times.",
            "A language model starts with that one job. Here's some text. What comes next?",
            "It's a clever thing to practise, because nobody has to mark the answers. The real next word is sitting right there in the text.",
            "To write something, it picks a word, adds it to the end, and asks the same question again. What comes next?",
            "Now here's the catch. Say it has read that Accra is in Ghana, and that Abuja is in Nigeria.",
            "After the word in, it has seen both countries. So a tiny model can write, Accra is in Nigeria.",
            "Every step was likely. The whole thing is false.",
            "The big models are far better at this than the one you'll build. But the lesson holds. Likely is not the same as true.",
        ],
        see='after = ["morning", "night", "morning"]\nfor word in ["morning", "night"]:\n    share = after.count(word) / len(after)\n    print(word, round(share * 100))\nbest = max(after, key=after.count)\nprint("good", best)',
        notes={
            1: "Every word that came after `good` in some text. The repeat matters, so we keep it.",
            2: [
                "Take the first word we want to know about.",
                "Now the other one.",
                "Both are counted, so the loop ends.",
            ],
            3: ["`morning` came next 2 times out of 3.", "`night` came next 1 time out of 3."],
            4: ["As a percentage, that's 67.", "And this is 33. That's how often it came next, not how true it is."],
            5: "`max` goes through the list and keeps the word with the highest count.",
            6: "The likeliest next word. A bigger model does this again and again to write a whole answer.",
        },
        terms=[
            (
                "Language model",
                "A program that works out what is likely to come next in some text. People say LLM for large language model.",
            ),
            ("Training", "Adjusting a model, using lots of examples, until its guesses get better."),
            (
                "Weights",
                "The numbers inside a model that training adjusts. They're also called parameters, which isn't the same as a function's parameters.",
            ),
            (
                "Token",
                "The piece of text a model really works with. It can be a whole word, part of a word or a single character. We use whole words here to keep it simple.",
            ),
            (
                "Sampling",
                "Picking the next piece by chance, with likely ones picked more often. It's one reason the same question can get two different answers. In Python, `random.choice(words)` picks one item from a list.",
            ),
            ("Hallucination", "When a model states something false as if it were a fact."),
        ],
        quiz=[
            (
                "You ask a model a question, with no web search switched on. Where does the answer come from?",
                "",
                [
                    "It's put together from patterns learned in training",
                    "It's copied from a web page it has just found",
                    "It's looked up in a list of checked facts",
                ],
                "A model by itself doesn't open web pages. Some apps add a search and give the model what it finds, but it still writes the answer a piece at a time.",
            ),
            (
                "What does this show?",
                'after = ["tea", "water", "tea"]\nprint(max(after, key=after.count))',
                ["tea", "water", "2"],
                "`max` hands back the word with the highest count, not the count itself.",
            ),
            (
                "A model says the next word has a 90% chance. What does that tell you?",
                "",
                ["That word usually fits there", "The sentence is 90% true", "90% of people agree with it"],
                "The number is about what tends to come next. It isn't a score for the facts.",
            ),
        ],
        ex=[
            dict(
                k="fix",
                t="Nothing comes after the last word",
                q="For any sentence, this should show each word and the one after it, like `good -> morning`. It works, and then it crashes at the end. Fix it.",
                s='words = input("Sentence: ").split()\nfor i in range(len(words)):\n    print(words[i], "->", words[i + 1])',
                a='words = input("Sentence: ").split()\nfor i in range(len(words) - 1):\n    print(words[i], "->", words[i + 1])',
                i=["good morning good night"],
                h=[
                    "When `i` is at the last word, what does `words[i + 1]` ask for?",
                    "Four words make only three pairs. Stop the loop one turn earlier.",
                ],
                T=[
                    (
                        ["good morning good night"],
                        'L=[x.strip() for x in out.split("\\n") if "->" in x]\nassert L==["good -> morning","morning -> good","good -> night"], "For good morning good night, it should show three pairs: good -> morning, morning -> good and good -> night."',
                    ),
                    (
                        ["we eat rice"],
                        'L=[x.strip() for x in out.split("\\n") if "->" in x]\nassert L==["we -> eat","eat -> rice"], "It should work for other sentences too. We eat rice has two pairs."',
                    ),
                    (["hello"], 'assert "->" not in out, "One word on its own has nothing after it, so it should show no pairs."'),
                ],
            ),
            dict(
                k="make",
                t="Your companion learns from your notes",
                q="Your study companion is going to finish sentences from your notes. Write `learn(text)`. It returns a dictionary where each word points to a list of every word that came straight after it, in order and with repeats. Make everything small letters. For `Good morning good night`, `good` points to `[\"morning\", \"night\"]`.",
                s='',
                a='def learn(text):\n    words = text.lower().split()\n    after = {}\n    for i in range(len(words) - 1):\n        word = words[i]\n        if word not in after:\n            after[word] = []\n        after[word].append(words[i + 1])\n    return after\n\nprint(learn("Good morning good night good morning"))',
                h=[
                    "Start with an empty dictionary. Then use the same loop as the last exercise, one pair at a time.",
                    "The first time you meet a word, give it an empty list. After that, `append` the word that comes next.",
                ],
                T=[
                    (
                        [],
                        'f=ns.get("learn")\nassert f, "I can\'t find a function called learn."\nm=f("Good morning good night good morning")\nassert isinstance(m,dict), "learn should return a dictionary. Check that it returns, not prints."\nassert "Good" not in m, "Good and good are the same word here. Make everything small letters first."\nassert m.get("good") is not None, "In Good morning good night good morning, the word good should be in the dictionary."\nassert m["good"]==["morning","night","morning"], "good should point to morning, night, morning, in that order. Keep the repeat."\nassert m.get("morning")==["good"], "morning should point to a list with good in it. Nothing comes after the last word."\nassert not m.get("night") or m["night"]==["good"], "night should point to a list with good in it."\nassert f("")=={}, "Empty text should give an empty dictionary."\nassert f("we eat rice").get("eat")==["rice"], "It should work for other text. In we eat rice, eat points to a list with rice in it."',
                    )
                ],
            ),
            dict(
                k="ai",
                t="Check the AI's work",
                p="Write finish(after, word) that gives the most likely next word. If it has never seen the word, return None.",
                q="It gets `good` right. Now ask it about `zebra`, a word it has never seen. Fix what you find.",
                s='after = {"good": ["morning", "night", "morning"], "we": ["eat"]}\n\ndef finish(after, word):\n    options = after.get(word, list(after))\n    return max(options, key=options.count)\n\nprint(finish(after, "good"))',
                a='after = {"good": ["morning", "night", "morning"], "we": ["eat"]}\n\ndef finish(after, word):\n    if word not in after:\n        return None\n    options = after[word]\n    return max(options, key=options.count)\n\nprint(finish(after, "good"))\nprint(finish(after, "zebra"))',
                h=[
                    "Add `print(finish(after, \"zebra\"))`. Where could that answer have come from?",
                    "The second value in `.get` is used when the word is missing. Deal with a missing word first, and leave early.",
                ],
                T=[
                    (
                        [],
                        'f=ns["finish"]\nm={"good":["night","morning","morning"],"we":["eat"]}\nassert f(m,"good")=="morning", "morning came after good most often, so it should still give morning."\nassert f(m,"we")=="eat", "Only eat ever came after we, so it should give eat."\nr=f(m,"zebra")\nassert r is None, "It has never seen zebra, but it still gave an answer: %s. When it doesn\'t know, it should give None, with no quotes." % repr(r)',
                    )
                ],
            ),
        ],
        why=(
            "How can a model be completely wrong and still sound sure?",
            "It writes what is likely to come next, and a false sentence can be made of likely steps. Right and wrong answers are written the same way, so sounding sure isn't proof.",
        ),
        ai=dict(
            keep=[
                "Knowing what always needs checking: names, dates, numbers, quotes and sources",
                "Deciding what would count as proof",
            ],
            give=[
                "First drafts, where likely wording is just what you want",
                "Explaining an idea in another way, for you to check against your notes",
            ],
            prompt="Here is an answer an AI gave me. List every claim in it that could be checked, one on each line. Beside each, say what kind of source would settle it. Don't tell me whether it's true.\n\n[paste the answer]",
            check=[
                "Open the source yourself. A model can make up a link or a book title too.",
                "Ask again in a new chat. If the two answers disagree, at least one is wrong. If they agree, that still isn't proof.",
            ],
        ),
        own=[
            "Ask any AI chat app five questions about something you know very well, like your town or your favourite team. Leave out anything private.",
            "Mark each answer right, wrong or can't tell, and write down how you checked.",
            "Keep the best mistake you find. You'll explain it at the end of this stage.",
        ],
    )
)

# Projects for the AI lessons, in the same shape as the ones in lessons_projects.py.
AI_PROJECTS = []
AI_PROJECTS.append(
    dict(
        id="suggest",
        after="nextword",
        t="Keyboard suggestions",
        big="The row of words above a phone keyboard, made by you.",
        did="It suggests the next word, and shows how likely words can still make a false sentence",
        story="Typing on a small phone is slow, so many keyboards offer you the next word. Build the part that chooses those words. Then catch it saying something that isn't true.",
        need=[
            "Keep at least 20 words of your own in `text`. `learn(text)` returns a dictionary where each word, in small letters, points to a list of every word that came after it.",
            "`suggest(after, word)` returns a list of up to three different next words, the most common first. Capitals in `word` don't matter. For a word it has never seen, the list is empty.",
            "`write(after, start, n)` returns a line of at most `n` words, beginning with `start`. It picks each next word by chance, and words that came up more often get picked more often. If nothing ever came next, it stops early.",
            "In `made_up`, keep a sentence of four words or more that your program could write but your text never says. Pick one that's false.",
        ],
        s='import random\n\ntext = "accra is in ghana . abuja is in nigeria ."\nmade_up = ""\n',
        a='import random\n\ntext = "accra is in ghana . abuja is in nigeria . nairobi is in kenya . lagos is in nigeria . cairo is in egypt ."\nmade_up = "accra is in nigeria"\n\ndef learn(text):\n    words = text.lower().split()\n    after = {}\n    for i in range(len(words) - 1):\n        word = words[i]\n        if word not in after:\n            after[word] = []\n        after[word].append(words[i + 1])\n    return after\n\ndef suggest(after, word):\n    left = after.get(word.lower(), [])\n    best = []\n    while left and len(best) < 3:\n        top = max(left, key=left.count)\n        best.append(top)\n        others = []\n        for w in left:\n            if w != top:\n                others.append(w)\n        left = others\n    return best\n\ndef write(after, start, n):\n    line = start\n    word = start\n    for _ in range(n - 1):\n        if word not in after:\n            break\n        word = random.choice(after[word])\n        line = line + " " + word\n    return line\n\nafter = learn(text)\nprint("After in:", suggest(after, "in"))\nfor _ in range(3):\n    print(write(after, "accra", 4))\nprint("Likely but false:", made_up)',
        h=[
            "Your `learn` from the lesson works here. Put a space before each full stop, so it counts as a word of its own.",
            "For the top three: find the most common word, take every copy of it out of the list, and look again. Work on a new list, so the model isn't changed.",
            "`random.choice(words)` picks one item from a list by chance. The repeats do the hard part. If `morning` is in the list twice, it's twice as likely to be picked.",
            "For `made_up`, find a word that two different words came after. Start one sentence, then finish it with the other one's ending.",
        ],
        T=[
            (
                [],
                'L=ns.get("learn"); S=ns.get("suggest"); W=ns.get("write")\nassert L, "I can\'t find a function called learn."\nassert S, "I can\'t find a function called suggest."\nassert W, "I can\'t find a function called write."\n'
                'm=L("the bird the cat the dog the cat the fox the cat the dog the cat the dog the bird")\nassert isinstance(m,dict) and "the" in m, "learn should return a dictionary with each word in it."\nassert len(m["the"])==10, "In a text where the is followed by a word 10 times, learn should keep all 10, with repeats and the last one."\nassert S(m,"the")==["cat","dog","bird"], "When cat came after the 4 times, dog 3, bird 2 and fox once, suggest should give cat, dog, bird."\nassert len(m["the"])==10, "suggest changed the model. Asking for a suggestion should leave it as it was."\nassert S(m,"THE")==["cat","dog","bird"], "Capitals shouldn\'t matter. THE should give the same words as the."\nassert S(m,"zebra")==[], "It has never seen zebra, so suggest should give an empty list and not make something up."\n'
                'def end(t,w):\n    try:\n        return W(L(t),w,5)\n    except (KeyError,IndexError,ValueError):\n        raise AssertionError("Nothing ever came after %s, and write crashed instead of stopping there." % t.split()[-1] if w in t else "It has never seen %s, and write crashed instead of stopping there." % w)\nassert end("we eat rice","we")=="we eat rice", "In we eat rice, nothing comes after rice. Starting from we with 5 words, it should write we eat rice and stop."\nassert end("we eat rice","zebra")=="zebra", "It has never seen zebra, so it should stop there and return only zebra."\n'
                'g=L("good morning "*4+"good night")\nr=[W(g,"good",2) for _ in range(400)]\nassert all(isinstance(x,str) for x in r), "write should return one piece of text, with spaces between the words."\nfor x in r:\n    assert x in ("good morning","good night"), "Starting from good with 2 words, it should write good morning or good night. It wrote: %s" % x\nk=r.count("good morning")\nassert k<385, "It nearly always picks the same word. Less common words should turn up sometimes."\nassert k>260, "morning came after good 4 times and night once, so morning should turn up far more often."\n'
                'assert all(len(W(g,"good",n).split())<=n for n in (1,3,6)), "write should never go over n words."\nassert len(W(L("a b a b a b"),"a",5).split())==5, "When there is always a next word, it should carry on until it has n words."',
            ),
            (
                [],
                't=ns.get("text"); s=ns.get("made_up")\nassert isinstance(t,str) and len(t.split())>=20, "text needs at least 20 words of your own."\nassert isinstance(s,str) and len(s.split())>=4, "made_up needs a sentence of four words or more."\n'
                'm=ns["learn"](t); w=s.lower().split()\nfor x,y in zip(w,w[1:]):\n    assert y in m.get(x,[]), "Your program couldn\'t write that sentence yet. In your text, %s never comes straight after %s." % (y,x)\nassert " "+" ".join(w)+" " not in " "+" ".join(t.lower().split())+" ", "Your text already says that sentence. Find one that it never says."',
            ),
        ],
        own=[
            "Teach it from your own notes or messages on your own computer. Does it start to sound like you?",
            "Let it look at the last two words, not only one. What gets better, and what gets worse?",
            "Explain your false sentence to a friend: which steps were likely, and where did it stop being true?",
        ],
    )
)
