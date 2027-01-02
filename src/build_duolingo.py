"""Duolingo English Test model tests 1-20 (question types and counts from the DET Question Guide 2026). Test 1 is written here, tests 2-10 come from det_bank1/det_bank2,
tests 11-20 (harder) from det_bank3/det_bank4. Writes ../../Duolingo/github/duolingo/data.js"""
import json, os, random, re

def mc(q, opts, ans, why, skill, passage=None, listen=None, voice=None, speakers=None, shuffle=True):
    order = list(range(len(opts)))
    if shuffle: random.Random("det" + q[:30] + "".join(opts)[:20]).shuffle(order)
    d = {"skill": skill, "q": q, "opts": [opts[i] for i in order], "ans": order.index(ans), "why": why}
    for k, v in (("passage", passage), ("listen", listen), ("voice", voice), ("speakers", speakers)):
        if v: d[k] = v
    return d
def fill(skill, q, ans, why, passage=None, listen=None, voice=None):
    d = {"skill": skill, "kind": "fill", "q": q, "ans": ans if isinstance(ans, list) else [ans], "why": why}
    if passage: d["passage"] = passage
    if listen: d["listen"] = listen; d["voice"] = voice or "f"
    return d
def task(kind, skill, q, sample, secs=None, words=None, passage=None, listen=None, voice=None, prep=None):
    d = {"skill": skill, "kind": kind, "q": q, "sample": sample}
    for k, v in (("secs", secs), ("words", words), ("passage", passage), ("listen", listen), ("voice", voice), ("prep", prep)):
        if v: d[k] = v
    return d

A = []
# Read and Select (15-18 in the real test, 5 s each): is it a real English word?
RS = [("garden", 1), ("plinter", 0), ("honest", 1), ("brastle", 0), ("journey", 1), ("cluve", 0), ("weather", 1), ("fendary", 0),
      ("ancient", 1), ("morpent", 0), ("borrow", 1), ("swindery", 0), ("whisper", 1), ("trelk", 0), ("ordinary", 1), ("glumster", 0)]
for w, real in RS:
    A.append(mc(f"<b>Read and Select.</b> Is this a real English word?<div style='font-size:28px;margin:10px 0'><b>{w}</b></div>", ["Yes, it is a real English word", "No, it is not a real word"], 0 if real else 1,
                f"\"{w}\" is {'a real English word' if real else 'not a real English word'}.", "Read and Select", shuffle=False))
# Fill in the Blanks (6-9, 20 s): complete the unfinished word in a sentence
FB = [("Please turn off the lights when you lea___ the room.", "leave"), ("She was very nerv___ before her job interview.", "nervous"), ("The museum is clos___ on Mondays.", "closed"),
      ("I need to buy some vegeta___ for dinner.", "vegetables"), ("It is impor___ to drink enough water every day.", "important"), ("He apolo___ for being late to the meeting.", "apologized"),
      ("We could not see the mountains because of the thick fo___.", "fog")]
for s, w in FB:
    A.append(fill("Fill in the Blanks", f"<b>Fill in the Blanks.</b> Type the missing letters to complete the word.<br><i>{s}</i><br>Type the whole word.", [w, w.replace("ized", "ised")], f"The word is <b>{w}</b>."))
# Read and Complete (3-6 paragraphs, 3 min): C-test
RC = ["Many people enjoy [walking|walk] in the park after work. It is a [simple|sim] way to relax and [stay|st] healthy. Doctors [recommend|recom] at least thirty [minutes|min] of activity a [day|d], and walking is [free|fr] for everyone.",
      "The first [computers|compu] were very large and [expensive|expen]. They filled whole [rooms|ro] and only big [companies|compa] could buy them. Today, a [phone|pho] in your pocket is [much|mu] more powerful than [those|th] early machines."]
for para in RC:
    words = re.findall(r"\[(\w+)\|(\w+)\]", para); shown = para
    for k, (w, s) in enumerate(words, 1):
        shown = shown.replace(f"[{w}|{s}]", f"<b>{s}<span class='ex-gap'>({k})</span></b>", 1)
    for k, (w, s) in enumerate(words, 1):
        A.append(fill("Read and Complete", f"<b>Read and Complete.</b> Gap ({k}): type the whole word that begins <b>{s}…</b>", w, f"The word is <b>{w}</b>.", passage=shown))
# Listen and Type (6-9, 1 min)
for s in ["The train to the airport leaves from platform four.", "Please write your name at the top of the page.", "My sister is studying medicine at university.",
          "We should leave early to avoid the traffic.", "The weather will be sunny for the rest of the week.", "Can you send me the report by Friday?", "I usually go swimming on Saturday mornings."]:
    A.append(fill("Listen and Type", "<b>Listen and Type.</b> Play the sentence, then type exactly what you hear.", s, f"\"{s}\"", listen=s, voice="f"))
# Interactive Reading (2-3 sets, 7-8 min each)
IR = [
 ("<b>The Return of the Beaver</b><p>Beavers were once common across Europe, but by the early 1900s hunting had made them almost extinct. In recent decades, several countries have brought them back. Beavers build dams across streams, creating ponds that slow the flow of water. ___ These ponds also store water during dry periods and provide homes for fish, frogs and insects. Some farmers worry that beaver dams flood their fields, so governments are testing ways to manage the animals.</p>",
  [("Beavers were once ___ across Europe.", ["common", "rare", "small", "wild"], 0), ("By the early 1900s they were almost ___.", ["extinct", "excited", "expensive", "extended"], 0),
   ("Beavers build ___ across streams.", ["dams", "bridges", "roads", "nests"], 0), ("The ponds ___ the flow of water.", ["slow", "speed", "stop", "clean"], 0),
   ("Some farmers ___ that dams flood their fields.", ["worry", "hope", "prove", "forget"], 0)],
  ("Which sentence best fills the gap in the passage?", ["This helps reduce flooding further downstream.", "Beavers mostly eat fish.", "Beavers are the largest animals in Europe.", "Hunting beavers is now popular again."], 0),
  ("Highlight the answer: according to the passage, what do the ponds provide for fish, frogs and insects?", ["homes", "food only", "warm water", "protection from farmers"], 0),
  ("What is the main idea of the passage?", ["Beavers are returning to Europe and change the landscape in useful but sometimes difficult ways.", "Beavers are dangerous to people.", "Farmers want more beavers.", "Beavers live only in ponds."], 0),
  ("Which is the best title for the passage?", ["The Return of the Beaver", "How to Build a Dam", "Farming in Europe", "Fish of European Rivers"], 0)),
 ("<b>Why We Procrastinate</b><p>Most people delay tasks they know are important. Psychologists say procrastination is less about laziness and more about emotions. When a task makes us feel bored, anxious or unsure, putting it off brings short-term relief. ___ Unfortunately, the task remains, and the stress usually grows. Experts suggest breaking big tasks into small steps and starting with just five minutes of work.</p>",
  [("Most people ___ tasks they know are important.", ["delay", "enjoy", "finish", "forget"], 0), ("Procrastination is more about ___ than laziness.", ["emotions", "money", "time", "weather"], 0),
   ("Putting a task off brings short-term ___.", ["relief", "regret", "reward", "risk"], 0), ("The stress usually ___.", ["grows", "disappears", "stops", "moves"], 0),
   ("Experts suggest breaking big tasks into small ___.", ["steps", "pieces", "groups", "days"], 0)],
  ("Which sentence best fills the gap in the passage?", ["We feel better for a moment because we avoid the bad feeling.", "Laziness is the main cause of all delays.", "Most tasks are not important.", "Emotions never affect our choices."], 0),
  ("Highlight the answer: how long do experts suggest working at first?", ["five minutes", "one hour", "all day", "until the task is done"], 0),
  ("What is the main idea of the passage?", ["People put off tasks to escape bad feelings, and small steps can help.", "Procrastination is caused by laziness.", "Stress makes people work faster.", "Big tasks should always be done first."], 0),
  ("Which is the best title for the passage?", ["Why We Procrastinate", "The History of Psychology", "How to Relax", "Working Long Hours"], 0)),
]
for passage, sents, gap, hl, idea, title in IR:
    gapped = passage
    for k, (q, opts, a) in enumerate(sents, 1):
        w = opts[a]; i = gapped.find(" " + w)
        assert i >= 0, w
        gapped = gapped[:i + 1] + f"<span class='ex-gap'>({k})</span>" + gapped[i + 1 + len(w):]
    for k, (q, opts, a) in enumerate(sents, 1):
        A.append(mc(f"<b>Interactive Reading: Complete the Sentences.</b> Choose the best word for blank ({k}).", opts, a, f"The full sentence: \"{q.replace('___', opts[a])}\"", "Interactive Reading", passage=gapped))
    for q, opts, a in (gap, hl, idea, title):
        A.append(mc(f"<b>Interactive Reading.</b> {q}", opts, a, "It is the option the passage supports.", "Interactive Reading", passage=passage))
# Interactive Listening (2-3 scenarios): Listen and Respond, then Summarize the Conversation
IL = [
 ("You are talking with your professor about a late assignment.", "m",
  [("Professor: I noticed you didn't hand in your essay yesterday. What happened?", ["I'm sorry, I was sick and couldn't finish it. Could I have a few more days?", "Yes, I handed in my history essay last week.", "I think the essay is due next month.", "I'm sorry, I didn't know you were teaching this class."], 0),
   ("Professor: I can give you until Friday. Will that be enough time?", ["Yes, Friday works. Thank you so much.", "Could I have until next year?", "I already finished it yesterday.", "Friday? I thought the class was on Monday."], 0),
   ("Professor: Do you need any help with the topic?", ["Actually, yes. I'm not sure how to start my conclusion.", "No, I don't need the topic.", "Yes, could you write the essay for me?", "The topic is the same as last term's."], 0),
   ("Professor: Try summarizing your three main points, then say why they matter.", ["That makes sense. I'll try that tonight.", "I only have one point.", "Should I write a new essay instead?", "Why do the points matter?"], 0),
   ("Professor: Good. Send it to me by email when it's ready.", ["Will do. Thanks again for understanding.", "I'll bring a printed copy next month.", "Could I send it by post?", "I don't have your email, so I'll skip it."], 0)],
  "I talked with my professor about my late essay. I explained that I was sick, and she gave me until Friday. She also suggested that my conclusion should summarize my three main points and explain why they matter, and asked me to email the essay when it is ready."),
 ("You are asking a classmate about a study group.", "f",
  [("Classmate: Hi! Are you joining our study group for the biology exam?", ["Yes, I'd love to. When do you meet?", "I already passed the chemistry exam.", "No, I'm in the drama club.", "The biology exam was last week."], 0),
   ("Classmate: We meet on Tuesdays and Thursdays at six, in the library.", ["Great, I'm free on both days.", "So you meet on weekends?", "Is the library open on Sundays?", "I'm busy every day at six in the morning."], 0),
   ("Classmate: Could you bring your notes on cell structure? Ours are not very complete.", ["Of course, I'll bring them and make copies.", "I don't take notes in history.", "Could you bring yours instead?", "My notes are on plants only."], 0),
   ("Classmate: We're also sharing the cost of a practice book. It's ten dollars each.", ["That's fine. Should I pay you on Tuesday?", "Can I have it for free?", "I'll buy my own for fifty dollars.", "I don't read practice books."], 0),
   ("Classmate: Tuesday is perfect. See you then!", ["See you on Tuesday!", "See you on Friday!", "Wait, which library?", "I can't come on Tuesday."], 0)],
  "I spoke with a classmate about joining a biology study group. The group meets on Tuesdays and Thursdays at six in the library. She asked me to bring my notes on cell structure, and each member pays ten dollars for a practice book, which I will pay on Tuesday."),
]
for scen, voice, turns, summary in IL:
    for line, opts, a in turns:
        A.append(mc(f"<b>Interactive Listening: Listen and Respond.</b> {scen} Play the audio and choose the best reply.", opts, a, "This reply fits the conversation.", "Interactive Listening", listen=line.split(": ", 1)[1], voice=voice))
    A.append(task("write", "Interactive Listening: Summarize the Conversation", f"<b>Summarize the Conversation (75 seconds).</b> {scen} Write a short summary of the conversation you just had.", summary, words=40,
                  passage="<br>".join(l for l, _, _ in turns)))
# Write About the Photo (3, 1 min each): simple picture scenes
PH = [("🏖️ 👨‍👩‍👧 ⛱️ 🌊", "A family is spending a sunny day at the beach. The parents are sitting under a striped umbrella while their daughter plays near the waves."),
      ("📚 💻 ☕ 🪟", "A student is studying at a desk by a window. There is a laptop, a pile of books and a cup of coffee in front of her."),
      ("🚲 🌳 🏞️ 👫", "Two friends are riding bicycles along a path in a green park. There are tall trees on both sides and a lake in the background.")]
for pic, sample in PH:
    A.append(task("write", "Write About the Photo", "<b>Write About the Photo (1 minute).</b> Write one or more sentences that describe the picture.", sample, words=15, passage=f"<div style='font-size:46px;text-align:center'>{pic}</div>"))
A.append(task("write", "Interactive Writing", "<b>Interactive Writing (5 minutes, then 3 minutes).</b> Part 1: Describe a skill you would like to learn and why. Part 2 (follow-up): What would be the biggest challenge in learning it, and how would you deal with it?",
              "I would like to learn to play the guitar. Music helps me relax, and I would love to play songs with my friends. The biggest challenge would be finding time to practice every day while I study. To deal with it, I would practice for twenty minutes each evening and use free online lessons, so I could improve slowly without feeling stressed.", words=100))
A.append(task("speak", "Speak About the Photo", "<b>Speak About the Photo (prepare 20 seconds, speak 90 seconds).</b> Describe the picture in as much detail as you can.", "In this picture, several people are working in a busy kitchen. One chef is cutting vegetables, another is stirring a large pot, and a waiter is carrying plates out of the door. It looks like a restaurant at dinner time.", secs=90, prep=20, passage="<div style='font-size:46px;text-align:center'>👩‍🍳 🔪 🥕 🍲 🧑‍🍳 🍽️</div>"))
A.append(task("speak", "Read, Then Speak", "<b>Read, Then Speak (prepare 20 seconds, speak 90 seconds).</b> Talk about a time you helped someone. Say who you helped, what you did and how you felt.", "Last year I helped my neighbor, an older man, when his computer stopped working. I went to his house, checked the cables and installed an update. It took about an hour, but he was very happy, and I felt proud that I could help.", secs=90, prep=20))
for q, a in [("What do you usually do on weekends?", "On weekends I usually meet my friends and play football in the morning. In the afternoon I help my family at home, and in the evening I watch a film or read."),
             ("Why do you like doing that?", "It helps me relax after a busy week, and spending time with friends and family makes me happy."),
             ("Has this changed since you were younger?", "Yes. When I was a child I watched cartoons all weekend. Now I prefer doing sports and seeing people."),
             ("Do you think people have enough free time today?", "Not really. Many people work long hours and check their phones all the time, so they rarely have real free time."),
             ("What could help people have more free time?", "Companies could offer flexible hours, and people could set limits on using their phones in the evening."),
             ("Would you prefer more free time or more money? Why?", "I would choose more free time, because health and relationships matter more to me than extra money.")]:
    A.append(task("speak", "Interactive Speaking", "<b>Interactive Speaking (35 seconds).</b> Play the question and answer it aloud.", a, secs=35, listen=q, voice="m"))
SAMPLES = [task("write", "Writing Sample", "<b>Writing Sample (prepare 30 seconds, write 5 minutes).</b> Some people say that it is better to live in a big city than in a small town. Do you agree? Explain your view with reasons and examples. (This sample is sent to institutions.)",
                "I partly agree. Big cities offer more jobs, better universities and many cultural activities, so they are good for young people who want to build a career. However, small towns are quieter, cheaper and safer, which many families prefer. For me, a city is better while I study and start working, but I would like to move to a smaller town later for a calmer life.", words=120),
           task("speak", "Speaking Sample", "<b>Speaking Sample (prepare 30 seconds, speak 3 minutes).</b> Talk about a person who has influenced your life. Who are they, what did they do, and why were they important to you? (This sample is sent to institutions.)",
                "The person who influenced me most is my high school math teacher. She stayed after class to help students who were struggling and always explained problems in simple steps. Because of her, I stopped being afraid of math and later chose to study engineering. She taught me that patience and practice matter more than talent.", secs=180, prep=30)]
# ---------------- tests 2-20 from the banks ----------------
import math
import det_bank1 as B1, det_bank2 as B2, det_bank3 as B3, det_bank4 as B4
def ctest_v1(par, n=8):
    """C-test used by tests 2-10 (kept as published so saved answers and history still line up)."""
    sents = par.split(". "); head = sents[0] + ". "; rest = ". ".join(sents[1:])
    toks = rest.split(" "); out, k, gaps, pick = [], 0, [], 0
    for t in toks:
        w = re.sub(r"[^A-Za-z]", "", t)
        if len(w) >= 4 and w.isalpha() and k < n and pick % 2 == 0:
            k += 1; pre = w[:math.ceil(len(w) / 2)]; gaps.append((w, pre)); out.append(t.replace(w, f"<b>{pre}<span class='ex-gap'>({k})</span></b>", 1))
        else: out.append(t)
        if len(w) >= 4: pick += 1
    return head + " ".join(out), gaps
def ctest(par, n=7):
    """C-test for tests 11-20: the first sentence stays whole, then every second word of 4+ letters loses its second half (n gaps, as in test 1).
    Skips proper nouns and words with an apostrophe or hyphen. Short paragraphs get n gaps spread evenly."""
    sents = par.split(". "); head = sents[0] + ". "; rest = ". ".join(sents[1:])
    toks = rest.split(" "); words = [re.sub(r"[^A-Za-z]", "", t) for t in toks]
    cand = [i for i, w in enumerate(words) if len(w) >= 4 and w in toks[i] and not (w[0].isupper() and i > 0 and not toks[i - 1].endswith("."))]
    pick = cand[::2][:n] if len(cand) >= 2 * n - 1 else [cand[round(j * (len(cand) - 1) / (n - 1))] for j in range(n)]
    assert len(set(pick)) == n, par
    out, gaps = list(toks), []
    for k, i in enumerate(pick, 1):
        w = words[i]; pre = w[:math.ceil(len(w) / 2)]; gaps.append((w, pre)); out[i] = toks[i].replace(w, f"<b>{pre}<span class='ex-gap'>({k})</span></b>", 1)
    return head + " ".join(out), gaps
def balance(items, seed):
    """Tests 11-20: put the right option of the 4-option items at positions A-D equally often (shuffled order)."""
    idx = [k for k, it in enumerate(items) if len(it.get("opts", [])) == 4]
    tg = [j % 4 for j in range(len(idx))]; random.Random(seed).shuffle(tg)
    for k, p in zip(idx, tg):
        it = items[k]; right = it["opts"][it["ans"]]; rest = [o for j, o in enumerate(it["opts"]) if j != it["ans"]]
        rest.insert(p, right); it["opts"], it["ans"] = rest, p
TESTS = [{"name": "Model Test 1", "sections": [{"name": "Adaptive test", "minutes": 50, "intro": "All question types in one timed section. In the real test each question has its own short timer.", "items": A},
                                               {"name": "Writing and Speaking Samples", "minutes": 9, "intro": "Unscored here. In the real test these samples are shared with institutions.", "items": SAMPLES}]}]
for t in range(19):
    W, R, b = (B1, B2, t) if t < 9 else (B3, B4, t - 9)  # word/task bank, reading/listening bank, index inside the bank
    X = []
    words = [(w, 1) for w in W.REAL[8 * b:8 * b + 8]] + [(w, 0) for w in W.FAKE[8 * b:8 * b + 8]]
    random.Random(f"det-rs-{t}").shuffle(words)
    for w, real in words:
        X.append(mc(f"<b>Read and Select.</b> Is this a real English word?<div style='font-size:28px;margin:10px 0'><b>{w}</b></div>", ["Yes, it is a real English word", "No, it is not a real word"], 0 if real else 1,
                    f"\"{w}\" is {'a real English word' if real else 'not a real English word'}.", "Read and Select", shuffle=False))
    for sent, w in W.FB[7 * b:7 * b + 7]:
        i = sent.find(w); assert i >= 0 and not sent[i - 1:i].isalpha() and not sent[i + len(w):i + len(w) + 1].isalpha(), (sent, w)
        pre = w[:max(2, math.ceil(len(w) / 2))]
        X.append(fill("Fill in the Blanks", f"<b>Fill in the Blanks.</b> Type the missing letters to complete the word.<br><i>{sent.replace(w, pre + '___', 1)}</i><br>Type the whole word.", [w], f"The word is <b>{w}</b>."))
    for par in W.RCP[2 * b:2 * b + 2]:
        shown, gaps = ctest(par) if t >= 9 else ctest_v1(par)
        for k, (w, pre) in enumerate(gaps, 1):
            X.append(fill("Read and Complete", f"<b>Read and Complete.</b> Gap ({k}): type the whole word that begins <b>{pre}…</b>", w, f"The word is <b>{w}</b>.", passage=shown))
    for sent in W.LT[7 * b:7 * b + 7]:
        X.append(fill("Listen and Type", "<b>Listen and Type.</b> Play the sentence, then type exactly what you hear.", sent, f"\"{sent}\"", listen=sent, voice="m" if t % 2 else "f"))
    for title, text, five, gap, hl, idea, ttl in R.IR[2 * b:2 * b + 2]:
        passage = f"<b>{title}</b><p>{text}</p>"; gapped = passage
        for k, (w, wr) in enumerate(five, 1):
            i = gapped.find(" " + w); assert i >= 0 and not gapped[i + 1 + len(w)].isalpha(), (title, w)
            gapped = gapped[:i + 1] + f"<span class='ex-gap'>({k})</span>" + gapped[i + 1 + len(w):]
        for k, (w, wr) in enumerate(five, 1):
            X.append(mc(f"<b>Interactive Reading: Complete the Sentences.</b> Choose the best word for blank ({k}).", [w] + wr, 0, f"The passage uses \"{w}\".", "Interactive Reading", passage=gapped))
        X.append(mc("<b>Interactive Reading.</b> Which sentence best fills the gap (___) in the passage?", [gap[0]] + gap[1], 0, "It connects the sentences before and after the gap.", "Interactive Reading", passage=passage))
        X.append(mc(f"<b>Interactive Reading: Highlight the Answer.</b> {hl[0]}", [hl[1]] + hl[2], 0, "This is stated in the passage.", "Interactive Reading", passage=passage))
        X.append(mc("<b>Interactive Reading: Identify the Idea.</b> What is the main idea of the passage?", [idea[0]] + idea[1], 0, "It covers the whole passage, not one detail.", "Interactive Reading", passage=passage))
        X.append(mc("<b>Interactive Reading: Title the Passage.</b> Which is the best title?", [ttl[0]] + ttl[1], 0, "It matches the main idea.", "Interactive Reading", passage=passage))
    for scen, voice, turns, summary in R.IL[2 * b:2 * b + 2]:
        for line, right, wrongs in turns:
            X.append(mc(f"<b>Interactive Listening: Listen and Respond.</b> {scen} Play the audio and choose the best reply.", [right] + wrongs, 0, "This reply fits the conversation.", "Interactive Listening", listen=line, voice=voice))
        X.append(task("write", "Interactive Listening: Summarize the Conversation", f"<b>Summarize the Conversation (75 seconds).</b> {scen} Write a short summary of the conversation.", summary, words=40, passage="<br>".join(l for l, _, _ in turns)))
    for pic, sample in W.PHOTOS[3 * b:3 * b + 3]:
        X.append(task("write", "Write About the Photo", "<b>Write About the Photo (1 minute).</b> Write one or more sentences that describe the picture.", sample, words=15, passage=f"<div style='font-size:46px;text-align:center'>{pic}</div>"))
    p1, p2, smp = W.PROMPTS[b]
    X.append(task("write", "Interactive Writing", f"<b>Interactive Writing (5 minutes, then 3 minutes).</b> Part 1: {p1} Part 2 (follow-up): {p2}", smp, words=100))
    pic, smp = W.SPEAK_PHOTO[b]
    X.append(task("speak", "Speak About the Photo", "<b>Speak About the Photo (prepare 20 seconds, speak 90 seconds).</b> Describe the picture in as much detail as you can.", smp, secs=90, prep=20, passage=f"<div style='font-size:46px;text-align:center'>{pic}</div>"))
    q, smp = W.READ_SPEAK[b]
    X.append(task("speak", "Read, Then Speak", f"<b>Read, Then Speak (prepare 20 seconds, speak 90 seconds).</b> {q}", smp, secs=90, prep=20))
    for qq in W.INT_SPEAK[b]:
        X.append(task("speak", "Interactive Speaking", "<b>Interactive Speaking (35 seconds).</b> Play the question and answer it aloud.", "Answer in two or three full sentences: give your view and one reason or example.", secs=35, listen=qq, voice="m" if t % 2 == 0 else "f"))
    if t >= 9: balance(X, f"det-bal-{t}")
    wq, ws = W.WRITE_SAMPLE[b]; sq, ss = W.SPEAK_SAMPLE[b]
    S2 = [task("write", "Writing Sample", f"<b>Writing Sample (prepare 30 seconds, write 5 minutes).</b> {wq} (This sample is sent to institutions.)", ws, words=120),
          task("speak", "Speaking Sample", f"<b>Speaking Sample (prepare 30 seconds, speak 3 minutes).</b> {sq} (This sample is sent to institutions.)", ss, secs=180, prep=30)]
    TESTS.append({"name": f"Model Test {t + 2}", "sections": [{"name": "Adaptive test", "minutes": 50, "intro": "All question types in one timed section. In the real test each question has its own short timer.", "items": X},
                                                              {"name": "Writing and Speaking Samples", "minutes": 9, "intro": "Unscored here. In the real test these samples are shared with institutions.", "items": S2}]})
print("tests", len(TESTS), [len(t["sections"][0]["items"]) for t in TESTS])
from collections import Counter
SHAPE = [Counter(it["skill"] for it in s["items"]) for s in TESTS[0]["sections"]]
for T in TESTS[10:]: assert [Counter(it["skill"] for it in s["items"]) for s in T["sections"]] == SHAPE, (T["name"], SHAPE)
NUMW = {10: "Ten", 11: "Eleven", 12: "Twelve", 13: "Thirteen", 14: "Fourteen", 15: "Fifteen", 16: "Sixteen", 17: "Seventeen", 18: "Eighteen", 19: "Nineteen", 20: "Twenty"}
EXAM = {"tests": TESTS, "beta": False, "voiceBase": 2, "id": "duolingo", "title": "Duolingo English Test", "short": "Duolingo", "version": "2027.01.02.1", "accent": "en-US", "voiceVariant": 2,
        "intro": f"{NUMW.get(len(TESTS), len(TESTS))} full model tests with every question type in the Duolingo English Test Question Guide (2026): Read and Select, Fill in the Blanks, Read and Complete, Listen and Type, Interactive Reading, Interactive Listening, Write About the Photo, Interactive Writing, Speak About the Photo, Read, Then Speak, Interactive Speaking, and the Writing and Speaking Samples. The real test takes about one hour, is adaptive, and is scored from 10 to 160.",
        "scoreNote": "This is a raw count of correct answers, not an official Duolingo score (10 to 160).",
        "sections": [{"name": "Adaptive test", "minutes": 50, "intro": "All question types in one timed section. In the real test each question has its own short timer.", "items": A},
                     {"name": "Writing and Speaking Samples", "minutes": 9, "intro": "Unscored here. In the real test these samples are shared with institutions.", "items": SAMPLES}]}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Duolingo", "github", "duolingo", "data.js")
open(out, "w", encoding="utf-8").write("window.EXAM = " + json.dumps(EXAM, ensure_ascii=False) + ";\n")
print("wrote", out, [len(s["items"]) for s in EXAM["sections"]])
