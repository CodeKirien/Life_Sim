# Wren Ashby: The Grad Student.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Options call ls_resolve(...) the moment they're picked; the number is the option's position in
# game/lifesim/data/people/wren.py, so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: The Dictionary
label wren_rank1:
    "Eastside Library, 8 a.m. A woman in green glasses has three dictionaries open and a fourth face-down like it's being punished."
    wren angry "\"Irregardless\" is in this one. IN it. As a word. I can't work like this."
    wren neutral "...Sorry. You're standing very close to my rage table."
    menu:
        "Is it really a word, though? Or just a mistake people make a lot?":
            $ ls_resolve(0)
            wren surprised "That's... exactly the question. That's my whole field. Sit down. No, really, sit down."
            wren happy "I'm Wren. I study how mistakes become words. Irregardless is my nemesis and my thesis."
        "I'll let you get back to it.":
            $ ls_resolve(1)
            wren neutral "Thank you. I'm not usually like this. I'm usually like this at night."
        "Language changes. Let it go.":
            $ ls_resolve(2)
            wren angry "I know it changes. I know that better than anyone in this building. That's not the POINT."
    return

# Rank 2: Office Hours
label wren_rank2:
    "Wren's tutoring hour at Harbor University. Six undergrads came. Four left crying. She looks exhausted."
    wren neutral "I'm not mean. I'm clear. There's a difference. One of them called me \"the glasses\" in the hallway."
    menu:
        "Clear is good. Maybe add a smile in between the clear parts?":
            $ ls_resolve(0)
            wren neutral "A smile. Between the parts. ...That's actually workable. I'll put it in my notes."
            "She actually writes SMILE in her notebook, underlined."
        "Honestly, the glasses are great.":
            $ ls_resolve(1)
            wren happy "They are great. Thank you. That's not the point, but they are."
        "Maybe you are a little mean.":
            $ ls_resolve(2)
            wren sad "...Maybe. I've been told. Thanks for being clear about it."
    return

# Rank 3: The Exams
label wren_rank3:
    wren neutral "Qualifying exams in March. Three days. If I fail, I'm out of the program. Six years, gone."
    "She's made a color-coded schedule that covers every hour until March. There's no box for sleep."
    menu:
        "Where's sleep in this schedule? Or food? Or me?":
            $ ls_resolve(0)
            wren surprised "You want a box?"
            wren happy "...Okay. Saturdays, late, the diner. That's your box. Don't be late to your box."
        "This is impressive. Terrifying, but impressive.":
            $ ls_resolve(1)
            wren neutral "It's supposed to be terrifying. That's how I know it'll work."
        "Six years for one exam? Seems like a bad deal.":
            $ ls_resolve(2)
            wren angry "It's not one exam. It's everything. Never mind."
    return

# Rank 4: The Advisor
label wren_rank4:
    "Wren comes to the diner with a printout, shaking."
    wren angry "My advisor presented my research. At a conference. Under his name. My chapter. My examples. My JOKE, even."
    wren sad "If I complain, he's on my exam committee. If I don't, it's his forever."
    menu:
        "Write it all down. Dates, drafts, emails. You're going to need a record.":
            $ ls_resolve(0)
            wren neutral "A record. Yes. I'm very good at records."
            wren happy "He forgot who he was stealing from. I keep EVERY draft."
        "That's awful. I'm so sorry.":
            $ ls_resolve(1)
            wren sad "Thanks. Sorry is nice. It doesn't fix it, but it's nice."
        "Maybe let it go until after your exams?":
            $ ls_resolve(2)
            wren angry "Let it go. Like irregardless. Sure."
    return

# Rank 5: Three A.M.
label wren_rank5:
    "Your phone rings at three in the morning. It's Wren. She's in the stacks, and she can't remember the word for \"word.\""
    wren sad "I've read the same page forty times. I don't know anything anymore. I'm going to fail."
    menu:
        "Go home. Sleep. I'll quiz you tomorrow at breakfast.":
            $ ls_resolve(0)
            wren neutral "...You'd quiz me? At breakfast? With flashcards?"
            "You do. She gets thirty-eight out of forty. She cries into her pancakes, happily."
        "You know more than anyone I know. You'll be fine.":
            $ ls_resolve(1)
            wren neutral "You don't know enough linguists for that to mean anything. ...But thanks."
        "It's three a.m., Wren. Call me in the morning.":
            $ ls_resolve(2)
            wren sad "Right. Yeah. Sorry. Of course."
        "💗 Stay on the phone. Read me the page. I like your voice." if ls_show(3):
            $ ls_resolve(3)
            "She reads you the page. Then the next one. Somewhere around page six her voice slows down, and she falls asleep in the stacks, still on the line."
            wren blush "I woke up and you were still there. On the phone. That's... noted. Heavily noted."
    return

# Rank 6: The Report
label wren_rank6:
    "Wren has filed a report with the department about her advisor. Forty pages. Footnoted. Of course it's footnoted."
    wren neutral "They're investigating. The chair said it was \"very thorough.\" I think she was scared of it."
    menu:
        "You stood up for yourself. That's harder than any exam.":
            $ ls_resolve(0)
            wren happy "It was. It really was. I threw up twice. Don't tell anyone that."
        "Forty pages? You could've done ten.":
            $ ls_resolve(1)
            wren neutral "Ten would've been a complaint. Forty is evidence."
        "Wasn't that risky, right before exams?":
            $ ls_resolve(2)
            wren sad "Yes. Thank you. I'm aware. I'm very aware."
    return

# Rank 7: Exam Days
label wren_rank7:
    wren neutral "Exams start Monday. Three days. I'm allowed one visitor in the waiting room between sessions."
    wren "I'd like it to be you. You keep me... less like this."
    menu:
        "I'll be there with snacks and the flashcards.":
            $ ls_resolve(0)
            "Three days. Between sessions you feed her crackers and say nothing. On the third day she comes out of the room and just hugs you, hard."
            wren happy "I passed. I think I passed. I KNOW I passed."
        "I'll try, but my week is packed.":
            $ ls_resolve(1)
            wren neutral "That's okay. Text me, at least. A comma. Anything."
        "You'll be fine without me.":
            $ ls_resolve(2)
            wren sad "Probably. That's not why I asked."
        "💗 I'll be there. I'll be the one who can't stop looking at you." if ls_show(3):
            $ ls_resolve(3)
            wren blush "You can't say that. I have to remember Proto-Indo-European in forty minutes."
            "She passes all three days. She tells you later she thought about that sentence before every single one."
    return

# Rank 8: The Offer
label wren_rank8:
    "Wren's advisor is gone. Quietly retired. A new professor has taken over, and she wants Wren to co-author a paper."
    wren surprised "Co-author. Her name next to mine. She asked me. She ASKED."
    wren neutral "I keep waiting for the trick. People don't just give you credit."
    menu:
        "Some people do. You're just not used to them yet.":
            $ ls_resolve(0)
            wren happy "...Not used to them yet. Okay. Yet is a good word. I'm keeping it."
        "Check the contract, just in case.":
            $ ls_resolve(1)
            wren neutral "There's no contract, it's a paper. But I will absolutely check."
        "Don't get your hopes up.":
            $ ls_resolve(2)
            wren sad "I never do. That's sort of the problem."
    return

# Rank 9: The Talk
label wren_rank9:
    wren neutral "The paper got accepted. I'm presenting it. At a conference. The one he stole my chapter for."
    wren "Same hall. Same podium. My name on the slide this time."
    "She's shaking a little, but she's smiling."
    menu:
        "I'll be in the front row.":
            $ ls_resolve(0)
            wren happy "Front row. Good. I'll look at you when I make the joke. He stole the joke. I'm taking it back."
        "Rehearse it on me first.":
            $ ls_resolve(1)
            wren neutral "I will. Several times. You'll be very bored."
        "Isn't it awkward to go back there?":
            $ ls_resolve(2)
            wren sad "Yes. That's the point. That's why I'm doing it."
        "💗 Wren, I'll be in the front row. And afterwards, I'd like to take you out. As more than your quiz partner." if ls_show("confess"):
            $ ls_resolve("confess")
            wren surprised "More than... a romantic... are you being precise right now? Please be precise."
            mc "Very precise."
            wren blush "Okay. Yes. I accept. I've accepted. I'm going to write that down so it's real."
    return

# Rank 10: The Joke
label wren_rank10:
    "Hall B. Wren at the podium, green glasses, her name in forty-point font."
    "Halfway through, she makes the joke. The whole hall laughs. In the back, a retired professor doesn't."
    wren happy "Thank you. Questions? ...Yes, you in the front row."
    "She's pointing at you."
    menu:
        "Just one: how does it feel?":
            $ ls_resolve(0)
            wren happy "Like irregardless being in the dictionary. Wrong, and mine, and permanent."
        "Can I take you to the diner after?":
            $ ls_resolve(1)
            wren happy "That's not a linguistics question. But yes. I accept."
        "That joke was really good.":
            $ ls_resolve(2)
            wren neutral "It was, wasn't it. I wrote it. Me. Officially."
    return

# Hangout, from Rank 1
label wren_hangout1:
    wren neutral "Did you know \"nice\" used to mean \"foolish\"? So when people call me nice, I choose to be offended."
    return

# Hangout, from Rank 1
label wren_hangout2:
    "Wren corrects a menu at the diner with a green pen. The waitress thanks her. They're friends now, apparently."
    return

# Hangout, from Rank 1
label wren_hangout3:
    wren neutral "I've been in school for twenty years straight. I don't know what people do on Tuesdays. Tell me what people do on Tuesdays."
    return

# Hangout, from Rank 4
label wren_hangout4:
    wren happy "An undergrad smiled at me today. On purpose. I smiled back. Between the clear parts. It works."
    return

# Hangout, from Rank 4
label wren_hangout5:
    "You read side by side in the library for two hours. She taps your hand once when she finds a good sentence and reads it to you."
    return

# Hangout, from Rank 7
label wren_hangout6:
    wren neutral "I've been sleeping seven hours. Seven. I feel like a different person. I feel like a person."
    return

# Hangout, from Rank 7
label wren_hangout7:
    wren blush "I have a file on my laptop called \"things to tell [player_name].\" It's eleven pages. Don't ask to see it."
    return

# Moment: Wren's conference talk (2030-02-22, afternoon)
label wren_moment_wren_conference:
    "Hall B is full. Wren's slides are perfect. Her hands only shake for the first thirty seconds."
    wren happy "You came. You're here. I saw you and I remembered every single word."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: The Joke
label wren_rank10_romance:
    $ ls_cg('wren-rank10')
    "Hall B. Wren at the podium, green glasses, her name in forty-point font."
    "She makes the joke. The whole hall laughs. Then she clicks to her last slide. Acknowledgements."
    "Under the funding agencies, in small green letters: and [player_name], who made me take breaks."
    wren blush "Questions? ...Yes, you, in the front row. The one I'm dating."
    menu:
        "I love you. That's not a question.":
            $ ls_resolve(0)
            wren blush "No, it's a statement. I'm going to need to agree with it. I agree with it."
        "You put me in the acknowledgements.":
            $ ls_resolve(1)
            wren happy "Footnotes are for small things. You're not a footnote."
        "Diner. Now. Pie.":
            $ ls_resolve(2)
            wren happy "That's not a question either. Yes. Pie. Now."
    return

# After the confession, if you flirted at least twice before
label wren_confess_warm:
    wren blush "You read me a whole chapter at three in the morning. I have a very good memory. I remember everything you say."
    return

# Confessing from the phone, after Rank 9
label wren_confess_phone:
    "The diner. Wren has two slices of pie and a stack of notecards for her talk."
    wren neutral "You said you wanted to ask me something. Is it about the talk? I've got a card for almost any question."
    mc "Wren, I'll be in the front row. And afterwards, I'd like to take you out. As more than your quiz partner."
    wren surprised "More than... a romantic... are you being precise right now? Please be precise."
    mc "Very precise."
    wren blush "Okay. Yes. I accept. I've accepted. I'm going to write that down so it's real."
    return

# Milestone: the first date
label wren_first:
    wren blush "Our first date. I've scored it a nine. The one point is because it ended."
    return

# Milestone: the first kiss
label wren_kiss:
    "The library steps, closing time. Wren is explaining where the word \"kiss\" comes from."
    wren blush "It's onomatopoeia. Probably. From the sound. Nobody's completely sure."
    $ ls_cg('wren-kiss')
    "You do some fieldwork. She stops talking for the longest time you've ever heard."
    return

# Milestone: a night together (fades to black)
label wren_night:
    wren blush "I have no plans tomorrow. I scheduled no plans. On purpose. Do you understand what I'm saying."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('wren-morning')
    "Morning. Wren is wearing your shirt and her glasses and nothing in her schedule. She looks completely, unfamiliarly relaxed."
    return

# Caught: they found out about [other_name]
label wren_jealous:
    wren sad "I saw you with [other_name]. I'm very good at evidence. I wish I wasn't, right now."
    wren angry "I don't share credit anymore. I learned that the hard way. I'm not learning it twice."
    return

# They end it
label wren_breakup:
    wren sad "I think I gave you a box in my schedule and you didn't fit in it. Or you didn't want to."
    wren "Either way. I need to stop checking my phone during office hours. Goodbye, [player_name]."
    return

# You end it
label wren_dumped:
    wren sad "Oh. Okay. Thank you for being clear."
    wren "I always said I liked clear. I'm going to go somewhere and like it less, quietly."
    return

# Before a secret date
label wren_secret:
    wren neutral "Aren't you seeing someone? I'm not going to be anybody's uncredited contribution."
    return

# A date spot Wren loves
label wren_date_love:
    wren happy "This is excellent. Ten out of ten. I never give tens. Write that down. I'll do it, give me the pen."
    return

# A date spot Wren hates
label wren_date_hate:
    wren sad "There's smoke in my glasses and sand in my shoes and I'm smiling for you. Between the clear parts."
    return

# Wren's lines on the museum_night date
label wren_date_museum_night:
    wren happy "The Rosetta stone replica is in here. Three languages, one message. I'll explain it for an hour. You've been warned."
    return

# Wren's lines on the records_booth date
label wren_date_records_booth:
    wren neutral "Old records have the lyric sheets. I'm going to correct every one. Quietly. In my head. Mostly."
    return

# Wren's lines on the dinner_home date
label wren_date_dinner_home:
    wren blush "You cooked. For me. Nobody's cooked for me since I was nineteen. I've been living on vending machine crackers."
    return

# Wren's lines on any other date
label wren_date_generic1:
    wren neutral "I left my laptop at home. On purpose. My hands don't know what to do. Hold one, please."
    return

# Wren's lines on any other date
label wren_date_generic2:
    wren blush "I wore the good glasses. There are nine pairs. You get the good ones."
    return
