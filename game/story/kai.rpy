# Kai Moreno: The Bartender.
# Converted from the HTML version by tools/to_renpy.js. This file is the source now: edit it directly.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Each label leaves the stage as it found it. Options call ls_resolve(...) the moment they're picked;
# the number is the option's position in the person's data file (game/lifesim/data/people/), so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: Last Call
label kai_rank1:
    "The Lantern on a weeknight: three regulars, one sad guy with a laptop, and a bartender doing tricks for nobody."
    kai happy "Finally. A new face. I've been flipping this bottle for an hour with no audience."
    kai neutral "Tell you what. Tell me what kind of day you had, and I'll make you the drink for it. No menu."
    menu:
        "A day that needs a drink with a tiny umbrella in it.":
            $ ls_resolve(0)
            kai happy "Oh, I LIKE you. I'm Kai. Umbrellas are in the back. Hold on."
            "She comes back with three umbrellas in one glass."
        "Honestly? Long. Just a beer is fine.":
            $ ls_resolve(1)
            kai neutral "Respect. Kai. One honest beer, coming up."
        "I don't really do the whole bartender chat thing.":
            $ ls_resolve(2)
            kai sad "Noted. Kai. I'll just be over here. Being delightful. Alone."
    return

# Rank 2: The Regulars
label kai_rank2:
    kai neutral "Okay, game. Every person at this bar has a secret. Guess theirs."
    "She nods at an older man in a fedora, nursing the same whiskey for an hour."
    kai "Him. Go."
    menu:
        "Retired magician. Still carries a dove, just in case.":
            $ ls_resolve(0)
            kai happy "He was a FERRY captain. But I'm changing it. He's a magician now. You've ruined him for me."
        "He's waiting for someone who isn't coming.":
            $ ls_resolve(1)
            kai neutral "...Okay, that's sad and probably true. Lighter, please. It's a bar."
        "Isn't that kind of nosy?":
            $ ls_resolve(2)
            kai sad "It's a GAME. Nobody's nosier than a bartender, that's the job."
    return

# Rank 3: Karaoke Rules
label kai_rank3:
    "Lucky Seven Karaoke, Kai's night off. She's already picked three songs for you."
    kai neutral "Rule one: no ballads before midnight. Rule two: if you're going to be bad, be bad at full volume."
    "Your song comes up. It's very, very high."
    menu:
        "Go for the high note. Miss it spectacularly.":
            $ ls_resolve(0)
            "You miss it by a whole key. Kai is on her knees laughing. The room gives you a standing ovation."
            kai happy "THAT'S what I'm talking about."
        "Drop it an octave and sing it safe.":
            $ ls_resolve(1)
            kai neutral "Rule two, rule two! ...Fine. Solid. Very responsible singing."
        "Hand her the mic. You're not doing this.":
            $ ls_resolve(2)
            kai sad "Wow. Okay. More for me, I guess."
            "She sings it great. She looks a little disappointed anyway."
    return

# Rank 4: The Knife
label kai_rank4:
    "Kai's prepping garnishes before open. She's using a chef's knife, not a bar knife. Her hands are very fast and very sure."
    "You've seen that kind of knife work on cooking shows. On people with very fancy restaurants."
    kai neutral "What? Why are you looking at me like that?"
    menu:
        "You're good with that. Just saying. You don't have to tell me anything.":
            $ ls_resolve(0)
            kai happy "...Thanks for not asking."
            "She's quiet for a while. Then: \"Miami. Long story. Not tonight.\" It's more than she's ever said."
        "Were you a chef?":
            $ ls_resolve(1)
            kai neutral "I was a lot of things. Now I'm a bartender. Want a lime wheel?"
        "Come on, there's a story there. Spill.":
            $ ls_resolve(2)
            kai sad "There's a story everywhere. Doesn't mean you get it."
            "The bar gets very busy, very fast, at her end."
    return

# Rank 5: Mari
label kai_rank5:
    "Gull Point, Sunday afternoon. Kai's skipping stones and not hitting any."
    kai neutral "My sister's getting married. In Miami. In June. She wants me there."
    kai "My father will be there. And his restaurant will cater it. Of course it will."
    menu:
        "You don't have to decide today. What do you want to say to her?":
            $ ls_resolve(0)
            kai happy "\"I love you. I'm sorry I left. I'm not sorry I left.\" All three. At once."
            kai "...Huh. Okay. That's actually a text I could send."
        "You should go. It's your sister.":
            $ ls_resolve(1)
            kai neutral "I know. I know it's my sister. That's what makes it hard."
        "Skip it. You don't owe them anything.":
            $ ls_resolve(2)
            kai sad "I don't owe HIM. Mari's different. I thought you'd get that."
        "💗 For what it's worth, I'd go with you. As backup. As whatever you need." if ls_show(3):
            $ ls_resolve(3)
            kai blush "...As whatever I need. Careful. I might take you up on that."
            "Her next stone skips four times."
    return

# Rank 6: The Kitchen
label kai_rank6:
    "Monday. The Lantern is closed. Kai let you in the back."
    "She's cooking. Really cooking. Three burners, a pan of something with saffron, a tasting spoon in her teeth."
    kai neutral "Two Michelin inspectors ate at my father's place the night I walked out. I made the sauce. He sent it back. In front of everyone."
    kai "Haven't cooked for anyone since. Until now. Taste."
    menu:
        "Taste it slowly. Tell her what you actually taste.":
            $ ls_resolve(0)
            "Saffron, orange peel, something smoky. You tell her. She closes her eyes."
            kai happy "That's it. That's exactly it. He never once told me what he tasted. Just what was wrong."
        "It's incredible.":
            $ ls_resolve(1)
            kai neutral "Incredible how? ...Sorry. Old kitchen habit. Thank you."
        "Your dad was probably just stressed about the inspectors.":
            $ ls_resolve(2)
            kai sad "Yeah. That's what everyone says. Thanks."
            "She turns off the burners."
    return

# Rank 7: The Toast
label kai_rank7:
    kai neutral "I said yes to the wedding. Mari wants me to give a toast. A toast. In front of him."
    kai "I've got two versions. One where I'm funny and nobody gets hurt. One where I say true things."
    "She hands you two napkins covered in handwriting."
    menu:
        "Funny first. True at the end. One line. For Mari.":
            $ ls_resolve(0)
            kai happy "Funny first, true at the end. That's a cocktail, that's literally how you build a cocktail."
            "She writes it on a third napkin. It's perfect."
        "The funny one. Keep it safe.":
            $ ls_resolve(1)
            kai neutral "Safe. Yeah. ...Feels like a missed shot, though."
        "The true one. Let your dad have it.":
            $ ls_resolve(2)
            kai sad "It's Mari's wedding. Not my therapy session."
        "💗 Read me the true one. I want to hear what you sound like when you mean it." if ls_show(3):
            $ ls_resolve(3)
            "She reads it. Her voice goes rough on the last line."
            kai blush "You're dangerous, you know that? You make me want to say true things out loud."
    return

# Rank 8: Miami
label kai_rank8:
    "Your phone buzzes at 2am. A video. Kai at a wedding, holding a mic, her tie loose."
    "Funny first. Then: \"Mari, you're the only person who never asked me to be someone else. I hope he never asks you, either.\""
    "In the background, an older man in a chef's coat is wiping his eyes. Then the video ends. A text follows."
    kai neutral "He hugged me. He said the sauce was good. Eight years late. I don't know what to do with that."
    menu:
        "You don't have to do anything with it tonight. I'm proud of you.":
            $ ls_resolve(0)
            kai happy "Proud of me. ...Okay. I'm going to go cry in a hotel bathroom now. Good night. Thank you."
        "That's amazing! You fixed it!":
            $ ls_resolve(1)
            kai neutral "Not fixed. Started, maybe."
        "Too little, too late, honestly.":
            $ ls_resolve(2)
            kai sad "Maybe. But it's what I got. Let me have it."
    return

# Rank 9: Mondays
label kai_rank9:
    "The Lantern, a Monday. Closed. Kai has pushed four tables together and put candles on them."
    kai neutral "The owner said I can use the place on Mondays. A supper club. Twelve seats. I cook. For real."
    kai "Tonight's the test run. You're the only guest. Be harsh. Be my dad, but nicer."
    menu:
        "Eat everything. Tell her the one course that isn't ready yet, and why.":
            $ ls_resolve(0)
            kai happy "The fish. You're right. It's the fish. It was always going to be the fish."
            "She writes it down. She's smiling like a woman with a plan."
        "It's all perfect. Open tomorrow.":
            $ ls_resolve(1)
            kai neutral "Nothing's perfect. But I like that you think so."
        "Are you sure about this? Restaurants fail all the time.":
            $ ls_resolve(2)
            kai sad "I know. I've seen one almost fail from the inside. I'm doing it anyway."
        "💗 Kai. I want to be in seat one. Every Monday. With you." if ls_show("confess"):
            $ ls_resolve("confess")
            kai surprised "..."
            kai happy "I had a whole thing planned. Candles. A speech. A dessert with a pun in it."
            kai blush "And you just say it, over a plate of fish that isn't ready. Yes. God, yes."
    return

# Rank 10: Twelve Seats
label kai_rank10:
    "Opening night of \"Mondays at the Lantern.\" Twelve seats. Booked solid for six weeks."
    "Mari flew up from Miami. She's in seat one. She keeps telling strangers \"that's my sister.\""
    kai neutral "Last course. Off the menu. It's called \"The Regular.\""
    "She sets it in front of you. Grapefruit, a secret, and a tiny umbrella."
    menu:
        "You did it, Kai.":
            $ ls_resolve(0)
            kai happy "We did. You kept showing up to an empty bar. That counts."
        "Is the secret still more grapefruit?":
            $ ls_resolve(1)
            kai happy "The secret is always more grapefruit."
        "Your dad would love this.":
            $ ls_resolve(2)
            kai happy "He's coming next month. I'm terrified. I'm going to make him the sauce."
    return

# Hangout, from Rank 1
label kai_hangout1:
    kai neutral "Taste this. Don't ask what's in it. Okay, ask. It's grapefruit and a secret. The secret is more grapefruit."
    return

# Hangout, from Rank 1
label kai_hangout2:
    "Kai tells a story about a regular who proposed with an onion ring. You're not sure it's true. You're not sure it matters."
    return

# Hangout, from Rank 1
label kai_hangout3:
    kai neutral "Rule of the bar: everybody's interesting after midnight. Before midnight, it's fifty-fifty."
    return

# Hangout, from Rank 4
label kai_hangout4:
    "She chops limes faster than you can follow, but slower than she could. You notice the knife work. She notices you noticing."
    return

# Hangout, from Rank 4
label kai_hangout5:
    kai neutral "My sister texted. Mari. I didn't answer. ...I'm going to answer. Tomorrow. Probably."
    return

# Hangout, from Rank 7
label kai_hangout6:
    "After close, she cooks for you on the bar's one hot plate. It's the best thing you've eaten in this city."
    return

# Hangout, from Rank 7
label kai_hangout7:
    kai neutral "I used to think if I stopped moving, the old stuff would catch up. Turns out it just sits down next to you. Like you do."
    return

# Moment: Kai's secret after-hours tasting (2029-11-12, late)
label kai_moment_kai_test:
    "After close, Kai locks the door and lights one candle on the bar."
    kai neutral "Five bites. Things I haven't cooked in eight years. You're the first person who gets to taste them."
    "The third bite makes you put down your fork and just sit there. Kai pretends not to be watching your face. She's watching your face."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: Twelve Seats
label kai_rank10_romance:
    $ ls_cg('kai-rank10')
    "Opening night of \"Mondays at the Lantern.\" Twelve seats. Booked solid for six weeks."
    "Mari flew up from Miami. She's in seat one, next to you. She keeps telling strangers \"that's my sister, and that's her person.\""
    kai neutral "Last course. Off the menu. It's called \"The Regular.\""
    "She sets it in front of you. Grapefruit, a secret, and a tiny umbrella. On the umbrella, in her handwriting: \"Stay.\""
    menu:
        "I'm staying. I love you.":
            $ ls_resolve(0)
            kai happy "Okay. Okay. Don't say that while I'm plating. I'll cry on the fish."
        "Is the secret still more grapefruit?":
            $ ls_resolve(1)
            kai happy "The secret is me. I'm the secret ingredient. I'm in love with you. And grapefruit."
        "Kiss the chef?":
            $ ls_resolve(2)
            "Twelve diners applaud. Mari is filming."
    return

# After the confession, if you flirted at least twice before
label kai_confess_warm:
    kai happy "For the record, I've been saving your stool since the umbrella drink. I don't save stools."
    return

# Confessing from the phone, after Rank 9
label kai_confess_phone:
    "The bar, after close. Kai's counting tips into neat little stacks."
    kai blush "You've been nursing that soda for an hour. Talk to me."
    mc "Kai. I want to be in seat one. Every Monday. With you."
    kai surprised "..."
    kai blush "I had a whole thing planned. Candles. A speech. A dessert with a pun in it."
    kai "And you just say it, over a plate of fish that isn't ready. Yes. God, yes."
    return

# Milestone: the first date
label kai_first:
    kai blush "First date report: zero tricks, all genuine. That's new for me. I liked it."
    return

# Milestone: the first kiss
label kai_kiss:
    "Outside The Lantern, under the red sign that buzzes."
    kai blush "I make people drinks so I don't have to say what I'm feeling. Let me try something else."
    $ ls_cg('kai-kiss')
    "She kisses you. She tastes like grapefruit. Of course she does."
    return

# Milestone: a night together (fades to black)
label kai_night:
    kai blush "My place is above a laundromat. It's warm and it smells like dryer sheets. Come up?"
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('kai-morning')
    "In the morning she makes eggs with saffron because she can, and feeds you off the spatula."
    return

# Caught: they found out about [other_name]
label kai_jealous:
    kai angry "Funny thing about bartenders. Everybody tells us everything. Somebody told me about you and [other_name]."
    kai "I don't do jealous. I left a whole city so I wouldn't have to be the one waiting by the door."
    kai sad "Tell me I'm not that person again."
    return

# They end it
label kai_breakup:
    kai sad "I'm good at goodbyes. I've done a big one before. This one's smaller. It still sucks."
    kai "You're welcome at the bar. Your drink's still your drink. Just not on the house anymore."
    return

# You end it
label kai_dumped:
    kai sad "Ah."
    kai "No, I get it. I'd break up with a bartender too. Terrible hours."
    "She makes a joke of it. She doesn't flip the bottle once the rest of the night."
    return

# Before a secret date
label kai_secret:
    kai neutral "Hey. I hear things at the bar. Aren't you with someone? I'm not the secret kind."
    return

# A date spot Kai loves
label kai_date_love:
    kai happy "Okay, you get me. Nobody gets me. This is unsettling. Do it again."
    return

# A date spot Kai hates
label kai_date_hate:
    kai sad "A date. At my work. On my night off. ...I love you, but I can see the dirty glasses from here."
    return

# Kai's lines on the nightmarket date
label kai_date_nightmarket:
    kai neutral "I know every stall owner here. Watch. We're eating free tonight."
    return

# Kai's lines on the dinner_home date
label kai_date_dinner_home:
    kai neutral "You're cooking? For me? Bold. I'll sit on my hands. I won't touch anything. I'm touching the salt."
    return

# Kai's lines on the bonfire date
label kai_date_bonfire:
    kai happy "Beach, fire, you. This is the Miami part of me that I actually miss."
    return

# Kai's lines on any other date
label kai_date_generic1:
    kai neutral "Night off. No bottles to flip. Just me. Brace yourself."
    return

# Kai's lines on any other date
label kai_date_generic2:
    kai blush "I wore the good shirt. The one without lime juice on it."
    return
