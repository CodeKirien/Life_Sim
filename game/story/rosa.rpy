# Rosa Delgado: The Café Owner.
# Converted from the HTML version (the converter, tools/to_renpy.js, is in git history). This file is the source now.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Each label leaves the stage as it found it. Options call ls_resolve(...) the moment they're picked;
# the number is the option's position in the person's data file (game/lifesim/data/people/), so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: Juniper Café
label rosa_rank1:
    "Juniper Café is all brick, mismatched mugs, and the smell of something slightly burned."
    rosa neutral "Sorry, sorry. One second. The oven has opinions today."
    "She pulls out a tray of cinnamon rolls. The edges are definitely black."
    rosa "New face. Here, you're a stranger, you have no reason to lie to me. How is it?"
    menu:
        "Honestly? The middle's amazing. The edges are burnt.":
            $ ls_resolve(0)
            rosa happy "THANK you. Everyone here just says \"mmm.\" I'm Rosa. You're hired as my official liar-detector."
        "It's good! Really good.":
            $ ls_resolve(1)
            rosa neutral "Mm. That's what they all say. I'm Rosa. Come back when you're ready to be mean to me."
        "Best cinnamon roll I've ever had, easily.":
            $ ls_resolve(2)
            rosa sad "...It's burnt. You can see it's burnt. Okay. I'm Rosa. Enjoy your charcoal."
    return

# Rank 2: The Lavender Problem
label rosa_rank2:
    rosa neutral "New menu item. Lavender honey latte. Young people like lavender, yes? It's on the internet."
    "You sip it. It tastes like a scented candle."
    rosa "Be honest. You owe me for the cinnamon roll."
    menu:
        "It tastes like soap. Cut the lavender in half.":
            $ ls_resolve(0)
            rosa happy "Soap. Okay. Soap is fixable. You're a terrible customer and an excellent friend."
        "It's interesting? Maybe not for everyone.":
            $ ls_resolve(1)
            rosa neutral "\"Interesting.\" You sound like my brother. Fine, I'll tone it down."
        "Put it on the menu, it's perfect.":
            $ ls_resolve(2)
            "A week later, you see a lavender latte poured down the sink by a customer. Rosa sees you see it."
    return

# Rank 3: The Notebook
label rosa_rank3:
    "Rosa pulls a stained notebook from under the register. The handwriting inside is small and slanted."
    rosa neutral "My mother's recipes. Every one. She opened this place with nine hundred dollars and a bad landlord."
    rosa "She died three years ago. Everyone says I'm \"carrying on her legacy.\" I don't know what I'm doing. I just open the doors every morning."
    menu:
        "Opening the doors every morning IS the legacy. But you're allowed to want more.":
            $ ls_resolve(0)
            rosa happy "...Yeah. Yeah, okay. Nobody's said the second part to me before."
        "She'd be so proud of you.":
            $ ls_resolve(1)
            rosa neutral "Maybe. She'd also say the coffee's too weak."
        "Have you thought about just selling it?":
            $ ls_resolve(2)
            rosa sad "...I need to get back to the counter."
    return

# Rank 4: The Books
label rosa_rank4:
    "After close. Rosa sets a shoebox of receipts and a laptop on the table."
    rosa neutral "You're the organized one now, apparently. I need someone to look at this and not lie to me."
    "You go through it for an hour. The café loses a little money every month. It has for two years."
    rosa "Well?"
    menu:
        "You're underpricing everything. Your mom's prices from 2015 are still on the board.":
            $ ls_resolve(0)
            rosa happy "...Oh my god. They are. I didn't want to be the one to change them."
        "It's not great, but it's fixable.":
            $ ls_resolve(1)
            rosa neutral "How fixable? Don't be vague. Vague is how I got here."
        "It's fine, honestly. Lots of businesses run like this.":
            $ ls_resolve(2)
            rosa sad "I asked you not to do that."
    return

# Rank 5: The Offer
label rosa_rank5:
    rosa neutral "A man from Grindhouse Coffee came in today. In a vest."
    rosa "They want to buy the building lease. Turn this into location number two hundred something. It's a lot of money."
    "She's not looking at you. She's looking at the notebook."
    rosa "Tell me what you think. Not what I want to hear."
    menu:
        "Do you want to sell, or are you just tired?":
            $ ls_resolve(0)
            rosa happy "...Tired. God. I'm so tired. That's not the same thing, is it."
        "Whatever you choose, I'll support it.":
            $ ls_resolve(1)
            rosa neutral "That's sweet. It's also not an answer."
        "Take the money. You deserve a break.":
            $ ls_resolve(2)
            rosa sad "Easy for you to say. You didn't grow up behind this counter."
        "💗 For what it's worth, I'd miss coming in here. I'd miss you." if ls_show(3):
            $ ls_resolve(3)
            rosa blush "...Don't do that. Not when I'm trying to think."
            "She's smiling at the notebook, though."
    return

# Rank 6: Bad Day
label rosa_rank6:
    "The espresso machine broke at 7am. A health inspector came at noon. Rosa snaps at you for standing in the way."
    "Later, she finds you outside."
    rosa neutral "I'm sorry. That wasn't about you. I just... you were there."
    menu:
        "Thanks. It stung, though. I'm glad you said something.":
            $ ls_resolve(0)
            rosa happy "Good. Tell me when I do that. My mother never did and I hated it."
        "Don't worry about it, seriously.":
            $ ls_resolve(1)
            rosa neutral "You're too nice. It's going to get you in trouble."
        "Yeah, you were kind of a nightmare today.":
            $ ls_resolve(2)
            rosa sad "...I said sorry. I'm going back in."
    return

# Rank 7: The Plan
label rosa_rank7:
    "Midnight, Rosa's kitchen table. Three ideas on a napkin."
    rosa neutral "One: raise prices, close Mondays. Two: a night bakery pop-up on weekends. Three: sell the lease and open something small somewhere cheaper."
    rosa "You've seen the numbers. Which one?"
    menu:
        "One, now. Two in the fall, once the numbers settle. Three is fear talking.":
            $ ls_resolve(0)
            rosa happy "You sound like a business plan. I hate it. I'm writing it down."
        "The bakery. It's the most exciting one.":
            $ ls_resolve(1)
            rosa neutral "Exciting doesn't pay rent. But... maybe later."
        "Honestly, number three. Start fresh.":
            $ ls_resolve(2)
            rosa sad "Fresh. Right. Like you did."
        "💗 One. And I'm staying up till 2 helping you price it, so you owe me dinner." if ls_show(3):
            $ ls_resolve(3)
            rosa blush "Dinner. Fine. I'll cook. You'll be honest about it."
            "She writes DINNER, [player_name] under option one, then underlines it."
    return

# Rank 8: Mateo
label rosa_rank8:
    "Rosa's brother Mateo is in the café when you arrive. The conversation stops when you walk in."
    "Mateo" "You're the friend. Tell her. Half that money is mine, and she's keeping it in a café that loses money."
    rosa neutral "Don't drag them into this."
    "Mateo" "Why not? She listens to them."
    menu:
        "It's her call. But Mateo has a point about the money. You two should actually talk.":
            $ ls_resolve(0)
            "Rosa glares at you. Then, slowly, she pulls out a chair for her brother."
            rosa happy "Fine. Sit."
        "This isn't my business.":
            $ ls_resolve(1)
            "Mateo" "Coward."
            rosa neutral "They're not a coward. They're polite. Unlike you."
        "Rosa's right. You should back off.":
            $ ls_resolve(2)
            rosa sad "I don't need you to defend me. I need you to be honest. Those aren't the same."
    return

# Rank 9: The Phone Call
label rosa_rank9:
    "Rosa's hands are shaking. She just hung up on the man from Grindhouse."
    rosa neutral "I said no. I worked it out with Mateo, I'm buying him out over three years. I said no."
    rosa "Tell me I didn't just ruin everything."
    menu:
        "I can't promise that. But you chose it with your eyes open. That's new.":
            $ ls_resolve(0)
            rosa happy "...Eyes open. Yeah. My mother never once had her eyes open. She just jumped."
            rosa "I think I'm allowed to do it differently."
        "You didn't. It's going to be great.":
            $ ls_resolve(1)
            rosa neutral "You don't know that. But thank you."
        "Maybe call him back, just in case?":
            $ ls_resolve(2)
            rosa sad "...Get out. Kidding. Mostly."
        "💗 Rosa. I don't want to be your liar-detector. I want to be with you." if ls_show("confess"):
            $ ls_resolve("confess")
            rosa surprised "..."
            rosa happy "You picked tonight. The night I hung up on a man in a vest and my hands are still shaking."
            rosa blush "Okay. Yes. Obviously yes. I've been saving you the corner table for four months, did you think that was an accident?"
    return

# Rank 10: Juniper, Year One
label rosa_rank10:
    "A Sunday after close. The board has new prices, the Monday sign says CLOSED, and the café made money last month. Not a lot. Some."
    rosa neutral "I have something for you."
    "A key on a juniper-green ribbon. And on the menu board, in chalk: \"The [player_name]: whatever they're having, but honest.\""
    rosa "My mother had the café. I have the café and a person who tells me the truth. I think I got the better deal."
    menu:
        "The truth is I love this place. And you.":
            $ ls_resolve(0)
            rosa happy "Ugh. Don't make me cry in front of the pastry case."
            "She cries in front of the pastry case."
        "You're the one who did all of it.":
            $ ls_resolve(1)
            rosa happy "I know. I'm just saying it was nice not to do it alone."
        "Does this mean free coffee forever?":
            $ ls_resolve(2)
            rosa happy "Absolutely not. ...Fifty percent off. Don't tell anyone."
    return

# Hangout, from Rank 1
label rosa_hangout1:
    rosa neutral "Sit. You're taste-testing. If you say \"it's good\" I'm kicking you out. Tell me what's wrong with it."
    return

# Hangout, from Rank 1
label rosa_hangout2:
    "Rosa wipes down the same table three times while telling you about a supplier who \"thinks I was born yesterday.\""
    return

# Hangout, from Rank 1
label rosa_hangout3:
    rosa neutral "My mother used to say a café is a living room for people who don't have one. Then she'd charge them four dollars."
    return

# Hangout, from Rank 4
label rosa_hangout4:
    rosa neutral "I did the numbers again last night. Like you showed me. They're still bad, but they're bad in a way I understand now."
    return

# Hangout, from Rank 4
label rosa_hangout5:
    "She slides a coffee across the counter before you order. Then a second one, for later. She doesn't charge you for either."
    return

# Hangout, from Rank 7
label rosa_hangout6:
    rosa neutral "Mateo called. I didn't pick up. Is that childish? Don't answer. Yes. It's fine."
    return

# Hangout, from Rank 7
label rosa_hangout7:
    "You close up together. She hums one of her mother's songs and doesn't seem to notice she's doing it."
    return

# Moment: Juniper Café anniversary party (2029-06-09, evening)
label rosa_moment_rosa_anniv:
    "Forty years of Juniper Café. Rosa strung lights across the ceiling and made her mother's tres leches from the notebook."
    rosa neutral "You came. Good. You're the only one here who'll tell me if the cake is dry."
    "It isn't. You tell her that, too."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: Juniper, Year One
label rosa_rank10_romance:
    $ ls_cg('rosa-rank10')
    "A Sunday after close. The board has new prices, the Monday sign says CLOSED, and the café made money last month. Not a lot. Some."
    rosa neutral "I have something for you."
    "A key on a juniper-green ribbon. Not the café key. Her apartment, upstairs."
    rosa blush "My mother had the café and a husband who was never home. I have the café and someone who comes home. I think I got the better deal."
    rosa neutral "You don't have to move in. You just have to keep showing up. You're good at that."
    menu:
        "I love you, Rosa. That's the honest answer.":
            $ ls_resolve(0)
            rosa happy "Ugh. In front of the pastry case. Again."
            "She kisses you in front of the pastry case."
        "I'll keep showing up. Every day.":
            $ ls_resolve(1)
            rosa happy "Every day is a lot. ...Every day sounds right."
        "Does this mean free coffee forever?":
            $ ls_resolve(2)
            rosa happy "Absolutely not. You live here now. You make the coffee."
    return

# After the confession, if you flirted at least twice before
label rosa_confess_warm:
    rosa happy "For the record, I knew. You're a terrible liar. It's my favorite thing about you."
    return

# Confessing from the phone, after Rank 9
label rosa_confess_phone:
    "After close. Chairs up on the tables. Rosa counts the drawer twice and gets two different numbers."
    rosa blush "You're hovering. You never hover. What is it?"
    mc "Rosa. I don't want to be your liar-detector. I want to be with you."
    rosa surprised "..."
    rosa blush "You picked tonight. The night I hung up on a man in a vest and my hands are still shaking."
    rosa "Okay. Yes. Obviously yes. I've been saving you the corner table for four months, did you think that was an accident?"
    return

# Milestone: the first date
label rosa_first:
    rosa blush "That was... a good first date. I'm saying that out loud so you know I mean it. I don't say things I don't mean."
    return

# Milestone: the first kiss
label rosa_kiss:
    "At her door, Rosa stops with the keys in her hand."
    rosa blush "I'm going to kiss you now. Tell me if that's a bad idea."
    $ ls_cg('rosa-kiss')
    "It isn't. She tastes like cinnamon and a long day."
    return

# Milestone: a night together (fades to black)
label rosa_night:
    rosa blush "Stay. The café doesn't open till seven. I'll make you breakfast. Honest breakfast."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('rosa-morning')
    "In the morning there are cinnamon rolls. The edges are a little burnt. You tell her so. She laughs into your shoulder."
    return

# Caught: they found out about [other_name]
label rosa_jealous:
    rosa angry "Someone saw you with [other_name]. In my neighborhood. Where everyone knows me."
    rosa "I asked you one thing, from the very first day. Don't tell me what I want to hear."
    rosa sad "So tell me the truth now. Or don't, and we both know."
    return

# They end it
label rosa_breakup:
    rosa sad "I've been honest with you since the cinnamon rolls. So here it is."
    rosa "I can't do this. I don't have the time to wonder where you are. I barely have time to sleep."
    rosa "You can still come in. Your usual is still your usual. Just... give me a few weeks."
    return

# You end it
label rosa_dumped:
    rosa sad "...Okay."
    rosa "No, it's okay. You're being honest. That's the thing I asked for. I just didn't think I'd hate it this much."
    "She refills your coffee anyway. Old habits."
    return

# Before a secret date
label rosa_secret:
    rosa neutral "Someone said you're seeing someone. I told them it's none of my business. Is it?"
    return

# A date spot Rosa loves
label rosa_date_love:
    rosa happy "This. This is the date. You picked well."
    return

# A date spot Rosa hates
label rosa_date_hate:
    rosa sad "It's loud. I spend all day in loud. Next time, somewhere I can hear you."
    return

# Rosa's lines on the dinner_home date
label rosa_date_dinner_home:
    rosa neutral "You're cooking. For a woman who owns a café. Brave. Stupid, but brave."
    return

# Rosa's lines on the nightmarket date
label rosa_date_nightmarket:
    rosa neutral "Research. I'm stealing this bao. Not the recipe. The vibe."
    return

# Rosa's lines on the stargaze date
label rosa_date_stargaze:
    rosa neutral "I haven't looked up in a year. There's just always something on the counter."
    return

# Rosa's lines on any other date
label rosa_date_generic1:
    rosa neutral "I left Mateo in charge of closing. If the café's on fire when we get back, it's your fault."
    return

# Rosa's lines on any other date
label rosa_date_generic2:
    rosa happy "I don't do this. Leave early. Sit down. It's nice. Don't tell anyone it's nice."
    return
