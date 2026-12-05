# Theo Park: The Neighbor in 4A.
# Converted from the HTML version (the converter, tools/to_renpy.js, is in git history). This file is the source now.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Each label leaves the stage as it found it. Options call ls_resolve(...) the moment they're picked;
# the number is the option's position in the person's data file (game/lifesim/data/people/), so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: The Roof
label theo_rank1:
    "The roof door sticks, then gives. A guy in a hoodie is sitting on an upturned bucket with a guitar."
    "He stops mid-chord the second he sees you, like he's been caught stealing."
    theo neutral "Oh. Hi. I'm, uh... Theo. 4A. You're the new 4B. I wasn't... that wasn't anything."
    menu:
        "Don't stop. That was really good.":
            $ ls_resolve(0)
            theo happy "...Really? Okay. Okay, maybe one more. Don't look at me while I play it."
        "What was that song?":
            $ ls_resolve(1)
            theo neutral "Nothing. A thing. It doesn't have a name yet. Anyway! Welcome to the building."
        "Kind of late for guitar, no?":
            $ ls_resolve(2)
            theo sad "Right. Yeah. Sorry. I'll... go."
    return

# Rank 2: The Notebook
label theo_rank2:
    "Theo hands you a beat-up composition notebook, then immediately tries to take it back."
    theo neutral "Lyrics. Don't read the early stuff. Or the middle stuff. Maybe just page forty."
    "Page forty is about leaving a hometown and not being sure if you left it or it left you."
    menu:
        "This one hit me. I just moved here. It's exactly that.":
            $ ls_resolve(0)
            theo happy "Yeah? ...Yeah. I wrote it my first year here. I didn't think it worked for anyone else."
        "It's good. Maybe the second verse is a bit long?":
            $ ls_resolve(1)
            theo sad "Right. No, totally. I knew that. I'll cut it."
            "He closes the notebook a little too fast."
        "You wrote all of these?":
            $ ls_resolve(2)
            theo neutral "Twelve years of them. Most are terrible. Some are only bad."
    return

# Rank 3: The Radio
label theo_rank3:
    "A song comes on at Spin Cycle. Theo turns it off so fast he knocks over a display."
    theo neutral "That's Jules. We had a band. Six years. She moved to LA and now she's on the radio and I'm... alphabetizing jazz."
    theo "Sorry. I don't usually talk about it."
    menu:
        "You don't have to be over it. I'm here if you want to talk.":
            $ ls_resolve(0)
            theo happy "...She wrote that song in my kitchen. I'm not mad she made it. I'm mad I stayed."
            theo "Thanks for not telling me to \"use it.\" Everyone says that."
        "Her song is kind of mid, honestly.":
            $ ls_resolve(1)
            theo neutral "Ha. It's not. But thank you. That's a very loyal lie."
        "You should've gone with her.":
            $ ls_resolve(2)
            theo sad "Yeah. I know. Thanks."
    return

# Rank 4: Thursday
label theo_rank4:
    "Open mic night. Theo announces every act. When the list runs out, someone yells \"Theo, you play!\""
    "He laughs it off, but his hand is shaking on the mic. He finds you in the crowd."
    "He doesn't play. Afterwards, outside:"
    theo neutral "I chickened out. Again. Eight years. Go ahead, say it."
    menu:
        "You'll do it when you're ready. And I'll be there when you do.":
            $ ls_resolve(0)
            theo happy "...You keep saying stuff like that. I'm starting to believe it."
        "Next week, for sure.":
            $ ls_resolve(1)
            theo neutral "Sure. Next week. Like the last four hundred."
        "Dude, you said you'd play tonight.":
            $ ls_resolve(2)
            theo sad "Yeah. I know what I said."
    return

# Rank 5: The Stairwell
label theo_rank5:
    "You find Theo sitting in the stairwell, head between his knees, breathing too fast."
    theo neutral "Lantern asked if I want a fifteen-minute slot. Real slot. With my name. I said yes and then my whole body said no."
    menu:
        "Sit down next to him. \"Breathe with me. In for four.\"":
            $ ls_resolve(0)
            "Four in. Four out. It takes ten minutes. He doesn't let go of your sleeve the whole time."
            theo happy "...Okay. Okay. I can still say yes. Right?"
        "\"You don't have to do it if you don't want to.\"":
            $ ls_resolve(1)
            theo neutral "I know. That's the problem. I do want to."
        "\"It's just fifteen minutes. You'll be fine.\"":
            $ ls_resolve(2)
            theo sad "Please don't \"just\" this. Not right now."
        "💗 Take my hand. I'm not going anywhere." if ls_show(3):
            $ ls_resolve(3)
            "He takes it. He holds on long after his breathing settles."
            theo blush "...Sorry. Your hand's just. Really steadying."
    return

# Rank 6: One Song
label theo_rank6:
    "Thursday. Theo puts his own name at the bottom of the list. He plays one song. Page forty."
    "His voice cracks on the bridge. He keeps going. The room goes very quiet, then very loud."
    theo neutral "I did it. I did it, right? That happened?"
    menu:
        "You did. I'm so proud of you.":
            $ ls_resolve(0)
            theo happy "Stop. Don't. I'm going to cry at the bar. ...I'm crying at the bar."
        "Your voice cracked, but nobody cared.":
            $ ls_resolve(1)
            theo neutral "It cracked?? Oh no. ...Wait, nobody cared? Okay. Okay!"
        "Now do a full set!":
            $ ls_resolve(2)
            theo sad "Can I... have like one night first?"
    return

# Rank 7: Harmony
label theo_rank7:
    theo neutral "Okay. Big ask. Huge. The song I'm working on needs a second voice. A real one, on stage, Thursday."
    theo "I don't want a professional. I want you. You're the reason I'm doing any of this."
    menu:
        "Let's do it. If you can, I can.":
            $ ls_resolve(0)
            "You're terrible at rehearsal and great on the night. He keeps looking over at you mid-song, grinning."
        "I'll try, but I might freeze.":
            $ ls_resolve(1)
            theo neutral "Then we freeze together. That's still a duet."
        "I don't think I'm the right person.":
            $ ls_resolve(2)
            theo sad "Oh. Right. No, that's fine. Sorry I asked."
        "💗 For you? I'd sing in front of the whole city." if ls_show(3):
            $ ls_resolve(3)
            theo blush "Okay, don't say things like that right before I have to write a bridge."
            "The bridge he writes that night is the best part of the song."
    return

# Rank 8: Jules Calls
label theo_rank8:
    "Theo shows you his phone. A text from Jules: \"heard you're playing again. want to write something together? I'm in town next month.\""
    theo neutral "Six years of nothing and now she wants to write. I don't know if I'm flattered or furious."
    menu:
        "What do YOU want? Not what you think you should want.":
            $ ls_resolve(0)
            theo happy "...I want to say yes. And I want her to hear the songs I wrote without her. Both. Is that allowed?"
            "It is. You tell him so."
        "You should definitely say yes. Huge opportunity.":
            $ ls_resolve(1)
            theo neutral "Maybe. It's just... complicated."
        "Ignore her. She left you.":
            $ ls_resolve(2)
            theo sad "She didn't leave me. I stayed. That's the whole thing."
    return

# Rank 9: The Headline
label theo_rank9:
    theo neutral "The Lantern offered me a full night. Headline. My name on the chalkboard outside. Forty-five minutes."
    theo "I'm going to say no. It's too soon. Right? It's too soon."
    "He's looking at you like he wants you to agree. Or like he desperately doesn't."
    menu:
        "I'll be in the front row. Whatever you decide.":
            $ ls_resolve(0)
            theo happy "...Front row. You promise?"
            "You promise. He texts the Lantern back before you've finished your drink."
        "It's not too soon. You're ready.":
            $ ls_resolve(1)
            theo neutral "You can't know that. ...But I like that you think so."
        "If you say no, you'll regret it forever.":
            $ ls_resolve(2)
            theo sad "Wow. No pressure. Thanks."
        "💗 Theo, I'll be in the front row. And I'd like to be more than your neighbor." if ls_show("confess"):
            $ ls_resolve("confess")
            theo surprised "You... wait. You mean..."
            theo blush "I wrote four songs about you. Four. I was going to take that to my grave."
            theo happy "Yes. Yes, okay, yes. Sorry. Yes."
    return

# Rank 10: 4B
label theo_rank10:
    "The Lantern is packed. Theo's name is on the chalkboard outside, spelled right."
    "Forty-five minutes. Then the last song."
    theo neutral "This one's new. It's about a building with a broken roof door, and someone who moved in across the hall."
    theo "It's called \"4B.\""
    "After, on the roof, he hands you the notebook. The first page now says \"for [player_name].\""
    menu:
        "You were incredible.":
            $ ls_resolve(0)
            theo happy "We were. I just played the guitar."
        "Play it again. Just for me.":
            $ ls_resolve(1)
            "He does. Quieter this time. The city hums along."
        "I can't believe you named a song after my apartment.":
            $ ls_resolve(2)
            theo happy "Your apartment. Our hallway. Same thing, really."
    return

# Hangout, from Rank 1
label theo_hangout1:
    theo neutral "Name a band. Any band. I'll tell you their worst album and why it's secretly their best."
    return

# Hangout, from Rank 1
label theo_hangout2:
    "Theo plays the same four bars over and over, changes one note, and grins like he just solved something."
    return

# Hangout, from Rank 1
label theo_hangout3:
    theo neutral "Spin Cycle got a box of records from an estate sale. Someone in 1974 had incredible taste and terrible handwriting."
    return

# Hangout, from Rank 4
label theo_hangout4:
    theo neutral "I played the bridge out loud today. At work. A customer clapped. I almost died."
    return

# Hangout, from Rank 4
label theo_hangout5:
    "You lie on the roof and he names the airplanes, inventing where each one is going."
    return

# Hangout, from Rank 7
label theo_hangout6:
    theo neutral "Remember when I couldn't play in front of you? I still kind of can't. But I do it anyway now. That's your fault."
    return

# Hangout, from Rank 7
label theo_hangout7:
    "He hums a melody you've never heard. \"It's about the building,\" he says. \"Don't tell anyone.\""
    return

# Moment: Theo's first real set (2029-09-29, evening)
label theo_moment_theo_set:
    "Fifteen minutes, five songs, one broken string. Theo plays every one of them."
    theo neutral "You came! You actually came. I looked up and you were there and I just... kept going."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: 4B
label theo_rank10_romance:
    $ ls_cg('theo-rank10')
    "The Lantern is packed. Theo's name is on the chalkboard outside, spelled right."
    "Forty-five minutes. Then the last song."
    theo neutral "This one's new. It's about a building with a broken roof door, and someone who moved in across the hall."
    theo blush "They're in the front row. Hi. It's called \"4B.\""
    "After, on the roof, he hands you the notebook. The first page now says \"for [player_name], who I love, obviously.\""
    menu:
        "I love you too. Obviously.":
            $ ls_resolve(0)
            theo happy "Okay. Okay. I'm going to need to write about five more songs now."
        "Play it again. Just for me.":
            $ ls_resolve(1)
            "He does. Quieter this time. Halfway through he stops playing and kisses you instead."
        "You told a whole bar you love me.":
            $ ls_resolve(2)
            theo blush "I told a whole bar a SONG. The song told them. It's different. It's not different."
    return

# After the confession, if you flirted at least twice before
label theo_confess_warm:
    theo happy "I mean. You held my hand in a stairwell for ten minutes. I had a feeling. I just didn't trust it."
    return

# Confessing from the phone, after Rank 9
label theo_confess_phone:
    "The roof. Theo's tuning the guitar he's already tuned twice."
    theo blush "You've been quiet all night. Did I do something?"
    mc "Theo, I'll be in the front row. And I'd like to be more than your neighbor."
    theo surprised "You... wait. You mean..."
    theo blush "I wrote four songs about you. Four. I was going to take that to my grave."
    theo happy "Yes. Yes, okay, yes. Sorry. Yes."
    return

# Milestone: the first date
label theo_first:
    theo blush "So that was a first date. I didn't throw up once. Personal best."
    return

# Milestone: the first kiss
label theo_kiss:
    "Outside your door. His door is four feet away. Neither of you moves toward either."
    theo blush "I wrote, like, eight versions of this moment. None of them had me this nervous."
    $ ls_cg('theo-kiss')
    "He kisses you like he's afraid you'll stop him. You don't."
    return

# Milestone: a night together (fades to black)
label theo_night:
    theo blush "Do you... want to come over? Not for the guitar. I mean, the guitar's there. But not for the guitar."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('theo-morning')
    "He hums in the morning, making terrible coffee. You recognize the tune. It's new. It's about you."
    return

# Caught: they found out about [other_name]
label theo_jealous:
    theo sad "I saw you with [other_name]. I wasn't looking. I just. Saw."
    theo angry "I know I'm a lot. I know I'm anxious. But I don't think I'm making this one up."
    theo sad "Am I?"
    return

# They end it
label theo_breakup:
    theo sad "I can't write anymore. Every song is about waiting for you to text back."
    theo "I think I need to stop. Just for a while. I'm sorry. I'm always sorry."
    "His door clicks shut across the hall. You hear the guitar start, then stop."
    return

# You end it
label theo_dumped:
    theo sad "Oh."
    theo "No, I. I get it. I'm okay. I'm going to be okay. I'm going to go inside now."
    "Four feet of hallway has never felt so long."
    return

# Before a secret date
label theo_secret:
    theo neutral "This is a little... I mean. Aren't you with someone? I don't want to be a song someone else writes."
    return

# A date spot Theo loves
label theo_date_love:
    theo happy "This is my favorite thing we've done. I'm writing it down before I forget it."
    return

# A date spot Theo hates
label theo_date_hate:
    theo sad "Sorry. Crowds. I'm okay. I'm mostly okay. Can we find a corner?"
    return

# Theo's lines on the records_booth date
label theo_date_records_booth:
    theo happy "I've wanted to bring someone in here for a year. Then I thought: not someone. You."
    return

# Theo's lines on the stargaze date
label theo_date_stargaze:
    theo neutral "Our roof. I'm saying \"our\" now. Is that okay? That's okay."
    return

# Theo's lines on the lantern date
label theo_date_lantern:
    theo neutral "It's weird being here and not on the stage. Good weird. I get to look at you instead of my shoes."
    return

# Theo's lines on any other date
label theo_date_generic1:
    theo neutral "I made a playlist for this. Twenty songs. Don't look at the titles, they're very obvious."
    return

# Theo's lines on any other date
label theo_date_generic2:
    theo blush "I changed my shirt three times. This is the third one. I'm committed to it now."
    return
