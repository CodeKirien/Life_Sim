# Vera Kessler: The Lawyer.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Options call ls_resolve(...) the moment they're picked; the number is the option's position in
# game/lifesim/data/people/vera.py, so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: Espresso
label vera_rank1:
    "Juniper Café, 7:40 a.m. A woman in a black blazer is drinking espresso standing up and whispering into her phone with terrifying precision."
    vera angry "No. No. Read clause nine again. Slowly. ...Yes. That's what I thought. Goodbye."
    "She hangs up. She notices you staring."
    vera neutral "I'm not always like that. I'm like that until about nine."
    menu:
        "It's 7:40. You've got eighty minutes left. Want company?":
            $ ls_resolve(0)
            vera surprised "...You did the math. Most people do the face."
            vera happy "Vera. I have six minutes. Sit. You get all six."
        "Long morning already?":
            $ ls_resolve(1)
            vera neutral "Every morning's long. That's the job. You get used to it. You don't, actually."
        "You were kind of scary on the phone.":
            $ ls_resolve(2)
            vera neutral "I'm paid to be scary on the phone. Good morning."
            "She leaves her cup on the counter, precisely centered, and goes."
    return

# Rank 2: The Food Bank
label vera_rank2:
    "Harbor Food Bank, Sunday. You're volunteering. So, it turns out, is Vera, in jeans, sorting cans with the same terrifying efficiency."
    vera surprised "Oh. You. Please don't mention this at the café. It's... not on my profile."
    menu:
        "Why keep it secret? It's a good thing.":
            $ ls_resolve(0)
            vera neutral "Because the firm represents the company that owns half the buildings these families got evicted from."
            vera sad "I can't fix that from my desk. I can sort cans. It's not enough. It's what I have."
        "Your secret's safe with me.":
            $ ls_resolve(1)
            vera neutral "Thank you. Hand me the beans. No, the black beans. Thank you."
        "Kind of funny. A corporate lawyer at a food bank.":
            $ ls_resolve(2)
            vera neutral "Hilarious. The beans, please."
    return

# Rank 3: Six Minutes
label vera_rank3:
    "Juniper Café again. Vera now saves you a seat. Exactly six minutes every morning. She sets a timer."
    vera neutral "I bill in six-minute increments. Point one of an hour. My whole life is in point ones."
    vera "This is the only point one I don't bill."
    menu:
        "Then let's make it count. What do you actually want? Not the job.":
            $ ls_resolve(0)
            vera surprised "...Nobody's asked that since law school."
            vera neutral "I wanted to be a tenants' lawyer. I wanted to stand next to people like the ones at the food bank. Then I saw the salary of the other side."
        "Can we go to eight minutes? Seven?":
            $ ls_resolve(1)
            vera happy "Seven. Negotiated. You'd make a decent associate."
        "Six minutes is kind of sad, Vera.":
            $ ls_resolve(2)
            vera neutral "It's what I have. I thought it was a lot."
    return

# Rank 4: The Case
label vera_rank4:
    "Vera calls you to the café at 6 a.m. She's already on her second espresso. Her hands aren't steady."
    vera neutral "The firm's newest case. Harbor Tenants Union versus our client. Forty families. A building with no heat since October."
    vera sad "I'm lead associate. For the landlord. I'm supposed to win."
    menu:
        "You don't have to win this one. You know that, right?":
            $ ls_resolve(0)
            vera neutral "...I know. I've known since I read the file. I just needed someone to say it in a normal voice."
        "Can you ask to be taken off it?":
            $ ls_resolve(1)
            vera neutral "I could. Then someone worse takes it. Someone who wants to win."
        "It's your job. Somebody has to represent them.":
            $ ls_resolve(2)
            vera sad "Yes. That's what I've told myself for nine years."
    return

# Rank 5: The File
label vera_rank5:
    "Vera's apartment. Expensive, beautiful, nobody lives in it. The case file is spread across the dining table she's never eaten at."
    vera neutral "I found something. Emails. The client knew the boiler was broken and let it stay broken to push people out. It's discoverable. It's in our own files."
    vera "If I hand it over the way the rules say I have to, we lose. Fast. And I'll never make partner."
    menu:
        "Then follow the rules. You're good at rules. Use them.":
            $ ls_resolve(0)
            vera surprised "Use them... against my own client. Properly. By the book."
            vera happy "It's not even ethically complicated. It's just expensive. For me. I can afford it."
        "That's a huge career risk.":
            $ ls_resolve(1)
            vera neutral "It is. I've been calculating it for three days. The math doesn't change."
        "Maybe pretend you didn't see them.":
            $ ls_resolve(2)
            vera angry "That's not a gray area. That's a crime. I'm going to forget you said that."
        "💗 Do the right thing. And then let me take you to dinner. A real dinner. Sitting down." if ls_show(3):
            $ ls_resolve(3)
            vera blush "Sitting down. You're very bold. Very... noted."
            "She hands over the emails on Monday. That Friday, she sits down for a whole dinner and doesn't look at her phone once."
    return

# Rank 6: Discovery
label vera_rank6:
    "Vera produced the emails. The client's other lawyers are furious. The partners have stopped saying good morning to her."
    vera neutral "I'm still on the case. They can't fire me for following the law. They can make me wish they had."
    menu:
        "You did the hardest right thing I've ever seen anyone do.":
            $ ls_resolve(0)
            vera happy "...It was hard. It still is. But I slept last night. Eight hours. First time in a year."
        "How long until they find a reason to let you go?":
            $ ls_resolve(1)
            vera neutral "Six months, if they're patient. They're not patient. Three."
        "Was it worth it, though?":
            $ ls_resolve(2)
            vera sad "Ask the forty families. I think they'd say yes. I'm trying to."
    return

# Rank 7: Maria
label vera_rank7:
    "The food bank. A woman named Maria, a tenant from the building, recognizes Vera. From the deposition. From across the table."
    "Maria walks right up to her. Vera goes white."
    vera sad "She knows who I am. She knows which side I'm on."
    menu:
        "Talk to her. Tell her the truth.":
            $ ls_resolve(0)
            "Vera tells her about the emails. Maria listens, arms crossed. Then she says, \"So you're one of the good ones, hiding?\" Vera says, \"Not anymore.\""
            vera happy "She hugged me. With beans in her hand. I have a bruise. I'm keeping it."
        "Give her space.":
            $ ls_resolve(1)
            "Vera keeps sorting. Maria watches her the whole shift. At the end, Maria nods once. That's all."
        "Leave before it gets awkward.":
            $ ls_resolve(2)
            vera sad "Yes. Of course. I'll go. I'm good at leaving through side doors."
        "💗 Stand next to her. \"Whatever happens, I'm right here. I'm not going anywhere.\"" if ls_show(3):
            $ ls_resolve(3)
            vera blush "You... can't stand that close to me in a food bank. People will think things."
            "She talks to Maria. Your shoulder touches hers the whole time. Neither of you moves away."
    return

# Rank 8: The Offer
label vera_rank8:
    "The case settled. Forty families, full repairs, two years of rent back. Vera's client lost. The partners offered her a choice: a transfer to the Chicago office, or a quiet resignation."
    vera neutral "And Maria's union lawyer called me. Their firm is three people above a laundromat. They want a fourth."
    vera "It pays a third of what I make. A third. I'd have to sell the apartment I never live in."
    menu:
        "You'd finally live somewhere. Not just own it.":
            $ ls_resolve(0)
            vera surprised "...Live somewhere. Huh."
            vera happy "I've been paying a fortune for a very expensive closet. You're right. You're annoyingly right."
        "Chicago's a big office. Big career.":
            $ ls_resolve(1)
            vera neutral "It's a big office full of people who'll know what I did. I'd be the one who lost on purpose."
        "A third? That's a huge pay cut.":
            $ ls_resolve(2)
            vera neutral "Yes. I'm aware. I'm a lawyer. I can do math."
    return

# Rank 9: Resignation
label vera_rank9:
    "Vera's letter of resignation is printed. Signed. Sitting in an envelope on the café table between your two cups."
    vera neutral "Nine years. In one envelope. I thought it'd be heavier."
    vera "I'm taking the laundromat job. I want you to watch me hand this in. I want a witness."
    menu:
        "I'll walk you there. Every step.":
            $ ls_resolve(0)
            vera happy "Every step. Twelve blocks. I'm going to walk slowly. For the first time in nine years."
        "Are you sure? There's no going back.":
            $ ls_resolve(1)
            vera neutral "That's the whole point of a resignation. But yes. I'm sure. Thank you for asking."
        "You could still negotiate a better exit package.":
            $ ls_resolve(2)
            vera neutral "I could. I don't want anything from them. Not even that."
        "💗 Vera, I'll walk you there. And I'd like to be the first thing in your new life. If you'll have me." if ls_show("confess"):
            $ ls_resolve("confess")
            vera surprised "The first... You're saying. Romantically. You're being specific."
            vera blush "I accept. Without conditions. That's the first time I've ever said that. I meant it."
            vera happy "Walk with me. I'm holding your hand the whole way. Twelve blocks."
    return

# Rank 10: Above the Laundromat
label vera_rank10:
    "Vera's new office is above a laundromat. The floor shakes on the spin cycle. Her desk is a door on two filing cabinets."
    "Maria brought a plant. It's already dying. Vera loves it."
    vera happy "First client tomorrow. A family on Larkspur. Their landlord is one of my old clients. I know exactly how he thinks."
    menu:
        "He's in trouble.":
            $ ls_resolve(0)
            vera happy "He's in so much trouble. I'm going to enjoy it. Professionally."
        "You're sitting down.":
            $ ls_resolve(1)
            vera neutral "I'm sitting down. I've sat down all day. I've had two espressos, both in a chair. I'm a new woman."
        "Your plant's dying.":
            $ ls_resolve(2)
            vera neutral "It's a symbol. Of resilience. It's going to make it. Shut up. It's going to make it."
    return

# Hangout, from Rank 1
label vera_hangout1:
    vera neutral "Order the oat milk flat white. Rosa makes it better than anything downtown. Don't tell Rosa I said that, she'll get insufferable."
    return

# Hangout, from Rank 1
label vera_hangout2:
    "Vera reads the café's terms and conditions on the loyalty card. Out loud. She finds a loophole. You get a free muffin."
    return

# Hangout, from Rank 1
label vera_hangout3:
    vera neutral "I have read every Agatha Christie novel four times. I always know who did it. I keep reading anyway. It's comforting to be right."
    return

# Hangout, from Rank 4
label vera_hangout4:
    vera happy "I laughed in a meeting today. Out loud. A partner looked at me like I'd thrown up. Your influence. Thank you."
    return

# Hangout, from Rank 4
label vera_hangout5:
    "At the museum, Vera reads every plaque and fact-checks two of them on her phone. One is wrong. She emails the curator. Politely. Terrifyingly."
    return

# Hangout, from Rank 7
label vera_hangout6:
    vera neutral "Maria's son wants to go to law school. I'm tutoring him. He's better than I was. Don't tell him. He'll get cocky."
    return

# Hangout, from Rank 7
label vera_hangout7:
    vera blush "I've stopped timing our coffee. It's been eleven days. I didn't even notice until today."
    return

# Moment: The Harbor Tenants verdict (2030-01-15, afternoon)
label vera_moment_vera_verdict:
    "Calder & Webb's conference room. The settlement is signed. Forty families. Full repairs."
    "Vera walks out into the lobby, past the partners, past the reception desk, straight to you."
    vera happy "You came. To my office. In the middle of the day. That's the least professional thing anyone's ever done for me. Thank you."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: Above the Laundromat
label vera_rank10_romance:
    $ ls_cg('vera-rank10')
    "Vera's new office is above a laundromat. The floor shakes on the spin cycle. Her desk is a door on two filing cabinets."
    "On it: a dying plant from Maria, a stack of case files, and a framed photo of you. The only photo she owns that isn't a headshot."
    vera blush "You're the only thing in this office I didn't have to argue for."
    menu:
        "I love you. No terms. No conditions.":
            $ ls_resolve(0)
            vera blush "I love you. I'd put it in writing. I'm going to put it in writing. Notarized."
        "You framed a picture of me.":
            $ ls_resolve(1)
            vera happy "I'm sentimental now. Apparently. It was in the fine print. I didn't read the fine print. First time ever."
        "The floor's shaking.":
            $ ls_resolve(2)
            vera happy "That's the spin cycle. Or it's me. Hard to tell anymore."
    return

# After the confession, if you flirted at least twice before
label vera_confess_warm:
    vera blush "You asked me to dinner. Sitting down. Then you stood next to me at the food bank like a bodyguard. I'm a lawyer. I read a pattern of conduct."
    return

# Confessing from the phone, after Rank 9
label vera_confess_phone:
    "Juniper Café, early. Vera's resignation letter sits between your cups."
    vera neutral "You said you had something to say before I hand this in. I'm listening. I'm not timing it."
    mc "Vera, I'll walk you there. And I'd like to be the first thing in your new life. If you'll have me."
    vera surprised "The first... You're saying. Romantically. You're being specific."
    vera blush "I accept. Without conditions. That's the first time I've ever said that. I meant it."
    return

# Milestone: the first date
label vera_first:
    vera blush "First date. Two hours, fourteen minutes. I didn't check the time once. I checked it just now. That's different."
    return

# Milestone: the first kiss
label vera_kiss:
    "Outside her building. She's searching her bag for keys she's already holding."
    vera blush "I'm stalling. I never stall. I'm stalling because I don't want this to end."
    $ ls_cg('vera-kiss')
    "So you don't let it."
    return

# Milestone: a night together (fades to black)
label vera_night:
    vera blush "I have no meetings tomorrow. I made sure. Stay. That's not a negotiation. That's a request. Please."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('vera-morning')
    "Morning. Vera is drinking her espresso sitting down, in your T-shirt, reading the paper. \"Don't get used to it,\" she says. She's going to get used to it."
    return

# Caught: they found out about [other_name]
label vera_jealous:
    vera neutral "I saw you with [other_name]. I'm a litigator. I know what evidence looks like."
    vera angry "I don't do side agreements. I never have. I'm not starting with you."
    return

# They end it
label vera_breakup:
    vera sad "I think we should end this. Cleanly. I'm good at clean exits. I've had practice this year."
    return

# You end it
label vera_dumped:
    vera sad "Ah. Understood."
    vera "I'll be fine. I'm always fine. I'm going to go stand somewhere for a while."
    return

# Before a secret date
label vera_secret:
    vera neutral "You're seeing someone else. I'm not going to be anyone's undisclosed conflict of interest."
    return

# A date spot Vera loves
label vera_date_love:
    vera happy "This is excellent. I'd sign off on this. I'm signing off on this. Initials and date."
    return

# A date spot Vera hates
label vera_date_hate:
    vera sad "I am not built for this. I'm built for chairs. I'm going to hold onto you and the wall. Mostly you."
    return

# Vera's lines on the lantern date
label vera_date_lantern:
    vera neutral "I come here on Fridays to stop thinking. Tonight I'm thinking about you, which is worse, and better."
    return

# Vera's lines on the dinner_home date
label vera_date_dinner_home:
    vera blush "You cooked. In a kitchen. That gets used. I've never eaten at my own dining table. I'm eating at yours."
    return

# Vera's lines on the museum_night date
label vera_date_museum_night:
    vera happy "There's a plaque in the east wing with a typo. I've reported it twice. Come see it. It's still there. I'm furious. It's thrilling."
    return

# Vera's lines on any other date
label vera_date_generic1:
    vera neutral "My phone's in my bag. On silent. For you, it's on vibrate. That's the hierarchy."
    return

# Vera's lines on any other date
label vera_date_generic2:
    vera blush "I'm not wearing the blazer. Do you know how naked I feel without the blazer."
    return
