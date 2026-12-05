# Elena Voss: The Night Nurse.
# Converted from the HTML version (the converter, tools/to_renpy.js, is in git history). This file is the source now.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Each label leaves the stage as it found it. Options call ls_resolve(...) the moment they're picked;
# the number is the option's position in the person's data file (game/lifesim/data/people/), so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: The Starlite
label elena_rank1:
    "The Starlite Diner at 2am: chrome, neon, a jukebox that only plays songs about trucks."
    "The only free seat is across from a woman in blue scrubs. She doesn't look up from her pie."
    elena neutral "Sit. I don't bite. I've been bitten today, though, so I'm not ruling it out."
    menu:
        "Bitten? Okay, I need the whole story.":
            $ ls_resolve(0)
            elena happy "Finally, someone with the right priorities. Elena. ER nurse. It was a very confused grandmother."
            "The story is twenty minutes long and you laugh through all of it."
        "That sounds rough. Are you okay?":
            $ ls_resolve(1)
            elena neutral "Ask me after the pie. Elena. I'm fine. Probably."
        "Gross. Can we not talk about work while I eat?":
            $ ls_resolve(2)
            elena sad "Sure. Silence. My favorite. I'm Elena."
            "She finishes her pie in eleven seconds and leaves."
    return

# Rank 2: Pie Theory
label elena_rank2:
    elena neutral "Settle something. The night shift nurses say cherry pie is the best pie. The day shift says apple."
    elena "This is a matter of professional honor. Choose carefully."
    menu:
        "Cherry. Night shift is clearly superior in every way.":
            $ ls_resolve(0)
            elena happy "Correct. You're an honorary night nurse now. Terrible pay. Great pie."
        "Isn't pecan the real answer?":
            $ ls_resolve(1)
            elena neutral "Bold. Chaotic. I'll allow it."
        "I don't really eat pie.":
            $ ls_resolve(2)
            elena sad "...What do you DO here, then? At 2am? Just sit?"
    return

# Rank 3: Horror Night
label elena_rank3:
    "Elena's apartment: a couch, a blackout curtain, and a stack of horror movies she watches \"to relax.\""
    elena neutral "Real blood doesn't bother me. Fake blood is hilarious. Watch, this guy is going to run upstairs. Nobody runs upstairs."
    "The guy runs upstairs. Elena throws popcorn at the screen. Something jumps out. You jump."
    menu:
        "Scream, laugh, and grab her arm. No shame.":
            $ ls_resolve(0)
            elena happy "You screamed. I'm going to remember that forever. That was the best part of the movie."
        "Pretend you didn't jump.":
            $ ls_resolve(1)
            elena neutral "You jumped. I saw you jump. I'm a trained medical professional."
        "Ask if you can watch something else.":
            $ ls_resolve(2)
            elena sad "Oh. Sure. ...I have a documentary about bread."
            "It is a very long documentary about bread."
    return

# Rank 4: Code Blue
label elena_rank4:
    "Elena comes into the diner at 6am. She doesn't order. She just sits and stares at the napkin dispenser."
    elena neutral "Kid. Nineteen. We worked him for forty minutes."
    "She doesn't say anything else."
    menu:
        "Order her the usual and just sit with her. Don't fill the silence.":
            $ ls_resolve(0)
            "The pie comes. She doesn't eat it for a long time. Then she does."
            elena happy "...Thanks. Most people try to say something. There isn't anything."
        "\"I'm so sorry. You did everything you could.\"":
            $ ls_resolve(1)
            elena neutral "I know. Everybody says that. It's true, and it doesn't help, and thank you."
        "\"How do you even do this job?\"":
            $ ls_resolve(2)
            elena sad "Some days I don't know. Today's not the day to ask."
    return

# Rank 5: Danny
label elena_rank5:
    "Hollins Park, Sunday. Elena's walking a scruffy dog named Biscuit who belongs to Danny."
    elena neutral "My brother asked me to come to his meeting. The family one. Where you say how it was for you."
    elena "I've spent eleven years being calm for strangers. I don't know how to not be calm for him."
    menu:
        "Maybe the point is to not be calm. Just once.":
            $ ls_resolve(0)
            elena happy "...Huh. Yeah. He's seen me calm. He's never seen me scared for him."
            elena "I'll go. I'll be terrible at it. Good."
        "You'll know what to say when you get there.":
            $ ls_resolve(1)
            elena neutral "Maybe. I usually do. That's kind of the problem."
        "Do you have to go? Sounds intense.":
            $ ls_resolve(2)
            elena sad "Yeah. I have to go. He's my brother."
            "Biscuit pulls her away toward a squirrel. She lets him."
        "💗 Want company? I'll wait outside. With Biscuit. And pie." if ls_show(3):
            $ ls_resolve(3)
            elena blush "You'd sit outside a church basement for an hour for me."
            elena happy "...Yeah, okay. That's a lot. I like it. Don't make it a thing."
    return

# Rank 6: The Teaching Job
label elena_rank6:
    elena neutral "Harbor College wants me to teach. Clinical instructor. Days. Weekends off. Students."
    elena "I'd see the sun. I'd sleep at night. I'd also never be in the room when it matters again."
    menu:
        "You'd be in the room with forty future nurses. That's every room, eventually.":
            $ ls_resolve(0)
            elena happy "...Oh, that's a good line. I'm going to steal that for the interview."
        "You deserve to see the sun.":
            $ ls_resolve(1)
            elena neutral "Everybody deserves to see the sun. That's not a reason. That's a weather report."
        "Teaching sounds kind of boring after the ER.":
            $ ls_resolve(2)
            elena sad "Boring is a luxury. You've clearly never had a boring night shift. Neither have I."
    return

# Rank 7: The Wall
label elena_rank7:
    "Vertical Harbor, the bouldering gym. Elena is halfway up a wall rated way above her level."
    elena neutral "Okay. I'm stuck. I can't go up, and I won't go down."
    "She's laughing, but her arms are shaking."
    menu:
        "Talk her through the next hold. \"Left foot, the blue one. I've got you.\"":
            $ ls_resolve(0)
            "She trusts you. Left foot, blue one. She tops out and slaps the last hold, yelling."
            elena happy "I did not think I could do that. I did that."
        "Tell her it's okay to drop. The mat's right there.":
            $ ls_resolve(1)
            "She drops. She's fine. She glares at the wall like it owes her money."
        "Take a picture for her.":
            $ ls_resolve(2)
            elena sad "Are you taking a PHOTO? Put that DOWN and HELP."
        "💗 Climb up after her. Whatever happens, you both fall." if ls_show(3):
            $ ls_resolve(3)
            "You both fall. She lands half on you, laughing too hard to move."
            elena blush "Hi. This is... a position. Okay. Hi."
    return

# Rank 8: Sunrise
label elena_rank8:
    "The roof of Harbor General at 6am, after her last full week of nights. She got the teaching job."
    elena neutral "Eleven years. I watched the sun come up from this roof maybe five hundred times, and every single time I was too tired to look at it."
    elena "I'm going to miss it. Isn't that stupid?"
    menu:
        "It's not stupid. You can miss it and still be done with it.":
            $ ls_resolve(0)
            elena happy "Both. Yeah. I'm allowed both."
            "She actually watches the sunrise. All of it."
        "You can come back up here whenever you want.":
            $ ls_resolve(1)
            elena neutral "Security might have opinions. But yeah."
        "You'll forget about it in a month.":
            $ ls_resolve(2)
            elena sad "No. I won't. That's kind of the point."
    return

# Rank 9: First Day
label elena_rank9:
    "Elena's first day teaching. You're waiting outside the nursing building at Harbor College with coffee."
    "She comes out with forty students trailing behind her like ducklings."
    elena neutral "One fainted at the sight of a fake wound. A FAKE wound. I love them. I'm terrified of them. Is this how parents feel?"
    menu:
        "You were born to do this. The fainter is going to be the best nurse of the bunch.":
            $ ls_resolve(0)
            elena happy "...He did get right back up. And he was mad about it. That's the good kind of nurse."
            "She takes the coffee and holds it like it's the most valuable thing she owns."
        "You survived day one!":
            $ ls_resolve(1)
            elena neutral "Barely. Day two is tomorrow. Bring two coffees."
        "Do you miss the ER yet?":
            $ ls_resolve(2)
            elena sad "It's been eight hours. Let me have this."
        "💗 I'll bring two coffees tomorrow. And every day after, if you'll let me. I'm in love with you, Elena." if ls_show("confess"):
            $ ls_resolve("confess")
            elena surprised "..."
            elena happy "I have been calm in front of gunshot wounds. I have been calm in front of a man with a fork in his hand for six hours."
            elena blush "I am not calm right now. That's a yes. In case that wasn't clear. That's the most yes I've ever said."
    return

# Rank 10: Pinning
label elena_rank10:
    "The spring pinning ceremony. Elena's first class, the ones who finished the clinical rotation, in white."
    "The fainter gives a speech. He thanks \"Nurse Voss, who told us fear means you care, and caring means you stay.\""
    "Danny is in the back row with Biscuit, wearing a tie. Ten months."
    elena neutral "I don't cry. I want that on the record. I'm not crying."
    menu:
        "For the record: you're crying.":
            $ ls_resolve(0)
            elena happy "Shut up. Hand me a napkin. A diner napkin. For luck."
        "You changed forty lives this year.":
            $ ls_resolve(1)
            elena happy "Forty-one. You count, too. Don't argue."
        "Pie after this?":
            $ ls_resolve(2)
            elena happy "Cherry. Obviously. Danny's buying."
    return

# Hangout, from Rank 1
label elena_hangout1:
    elena neutral "Tonight a guy came in with a fork in his hand. Not stuck in it. Just holding it. For six hours. Didn't want to let go. I get it, honestly."
    return

# Hangout, from Rank 1
label elena_hangout2:
    "Elena orders \"the usual,\" which is cherry pie, black coffee, and a side of fries \"for balance.\""
    return

# Hangout, from Rank 1
label elena_hangout3:
    elena neutral "Night shift rule: never say the word \"quiet.\" The ER hears you. The ER always hears you."
    return

# Hangout, from Rank 4
label elena_hangout4:
    elena neutral "Danny hit nine months. He sent me a picture of his chip. I printed it out. It's on my fridge. Don't make it weird."
    return

# Hangout, from Rank 4
label elena_hangout5:
    "She falls asleep in the booth mid-sentence. You let her. The waitress brings a blanket like it's happened before."
    return

# Hangout, from Rank 7
label elena_hangout6:
    elena neutral "I've held a lot of hands at 4am. It's nice, having one to hold back."
    return

# Hangout, from Rank 7
label elena_hangout7:
    "You walk her home at sunrise. She takes the long way, past the river, and doesn't say why."
    return

# Moment: Elena's 1,000th night shift (2029-10-26, late)
label elena_moment_elena_thousand:
    "The whole night crew squeezes into three booths at the Starlite. Someone has made a sign: 1,000 NIGHTS AND STILL NOT QUIET."
    elena neutral "You came. At 3am. On a weeknight. You're officially worse than us."
    "The waitress brings out a cherry pie with a single birthday candle in it. Elena blows it out and says her wish out loud, which is against the rules. It's \"more nights like this one.\""
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: Pinning
label elena_rank10_romance:
    $ ls_cg('elena-rank10')
    "The spring pinning ceremony. Elena's first class, in white."
    "The fainter gives a speech. He thanks \"Nurse Voss, who told us fear means you care, and caring means you stay.\" He looks right at you when he says \"stay.\" Everyone knows. Elena tells everyone."
    "Danny is in the back row with Biscuit, wearing a tie. Ten months."
    elena blush "I asked Danny to bring Biscuit because I wanted my whole family here. That includes you. I'm saying that out loud, at a podium, basically."
    menu:
        "I love you. Let's go get pie.":
            $ ls_resolve(0)
            elena happy "Cherry. Obviously. I love you too. In that order. No. The other order."
        "You're crying.":
            $ ls_resolve(1)
            elena happy "I'm allowed. It's a ceremony. Kiss me and nobody will notice."
        "Family, huh?":
            $ ls_resolve(2)
            elena happy "Biscuit's already decided. You're his favorite. It's not up for debate."
    return

# After the confession, if you flirted at least twice before
label elena_confess_warm:
    elena happy "You climbed up a wall after me. You think I didn't notice? I notice everything. It's the job."
    return

# Confessing from the phone, after Rank 9
label elena_confess_phone:
    "The Starlite. 3am. Your usual booth."
    elena blush "You've stirred that coffee for five minutes. It doesn't have sugar in it. What's wrong?"
    mc "I'll bring two coffees tomorrow. And every day after, if you'll let me. I'm in love with you, Elena."
    elena surprised "..."
    elena blush "I have been calm in front of gunshot wounds. I have been calm in front of a man with a fork in his hand for six hours."
    elena "I am not calm right now. That's a yes. In case that wasn't clear. That's the most yes I've ever said."
    return

# Milestone: the first date
label elena_first:
    elena blush "Vitals check: heart rate elevated, patient happy. Prognosis good."
    return

# Milestone: the first kiss
label elena_kiss:
    "She walks you home and stops at the bottom of your stoop."
    elena blush "I spend all night being careful. I'm tired of being careful."
    $ ls_cg('elena-kiss')
    "She isn't careful at all. It's great."
    return

# Milestone: a night together (fades to black)
label elena_night:
    elena blush "I have the blackout curtains. Nobody will know if it's day or night. Come over."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('elena-morning')
    "You wake up and genuinely don't know what time it is. Elena's asleep with her hand on your arm, like she's checking your pulse. Maybe she is."
    return

# Caught: they found out about [other_name]
label elena_jealous:
    elena angry "A nurse on my floor saw you out with [other_name]. Nurses talk. You know that."
    elena "I spend all night with people who lied to themselves until it was too late. I don't have the energy to be one of them."
    elena sad "So. Is there something I should know?"
    return

# They end it
label elena_breakup:
    elena sad "I've given a lot of bad news. I'm good at it. It turns out I'm bad at giving it to myself."
    elena "This isn't working. I can see it on the monitor. I'm calling it."
    return

# You end it
label elena_dumped:
    elena sad "Okay."
    elena "No, really. Okay. I've had worse nights. I just can't think of one right now."
    "She pays for both coffees before you can stop her, and goes back to work."
    return

# Before a secret date
label elena_secret:
    elena neutral "Aren't you with someone? I'm not a nurse in my off hours. I don't clean up messes for free."
    return

# A date spot Elena loves
label elena_date_love:
    elena happy "Okay, this is perfect. I didn't think about a single patient for a whole hour."
    return

# A date spot Elena hates
label elena_date_hate:
    elena sad "Quiet rooms make me twitchy. Something always goes wrong in a quiet room."
    return

# Elena's lines on the bonfire date
label elena_date_bonfire:
    elena neutral "Fire, water, and a person I trust. Every ER nurse's fantasy, honestly."
    return

# Elena's lines on the riverwalk date
label elena_date_riverwalk:
    elena neutral "I run this path after shifts. It's nicer walking it. Slower. With you."
    return

# Elena's lines on the stargaze date
label elena_date_stargaze:
    elena neutral "I've seen a lot of sunrises. I've never stayed up on purpose for the dark part."
    return

# Elena's lines on any other date
label elena_date_generic1:
    elena neutral "I set four alarms to make sure I was awake for this. That's love. Or sleep deprivation."
    return

# Elena's lines on any other date
label elena_date_generic2:
    elena blush "I wore something that isn't scrubs. Don't stare. Okay, stare a little."
    return
