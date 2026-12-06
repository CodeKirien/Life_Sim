# Ash Moreau: The Night Sky Senior.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Options call ls_resolve(...) the moment they're picked; the number is the option's position in
# game/lifesim/data/people/ash.py, so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: Lying Down
label ash_rank1:
    "Hollins Park, midnight. A guy in a brown hoodie is lying on the grass, perfectly still, a green laser pointer in one hand."
    "You assume he's dead for a second. Then the laser flicks up and draws a line between two stars."
    ash neutral "That's Vega. That's Altair. You're standing on Deneb's spot."
    menu:
        "Lie down next to him. \"Show me the third one.\"":
            $ ls_resolve(0)
            ash happy "...Okay. Left. Further. There. That's a triangle. People sailed oceans by that triangle."
            ash neutral "I'm Ash. Most people don't lie down."
        "Are you okay? You're lying in the wet grass.":
            $ ls_resolve(1)
            ash neutral "I'm always lying in the wet grass. It's the only place the trees don't block anything."
        "Sorry, I'll move. Weird hobby, though.":
            $ ls_resolve(2)
            ash sad "Yeah. I've heard."
            "He goes back to the sky like you were never there."
    return

# Rank 2: Open Night
label ash_rank2:
    "Harbor University's observatory is a white dome on top of the science building. The sign says OPEN NIGHT. The room is empty except for Ash."
    ash neutral "Nobody comes. I put up forty flyers. I think the wind took thirty of them."
    ash "You came, though."
    menu:
        "I came for the telescope. And the tour guide.":
            $ ls_resolve(0)
            ash surprised "The... tour guide is me. Okay. Come here. Saturn's rings are tilted this year. Look."
            "It looks fake. It looks like a sticker someone stuck on the night. You gasp. He looks very pleased."
        "Maybe make the flyers bigger?":
            $ ls_resolve(1)
            ash neutral "Bigger. Right. That's a real note. I'll make them bigger."
        "No wonder nobody comes, it's freezing up here.":
            $ ls_resolve(2)
            ash sad "The dome has to be cold, or the air shimmers. ...I'll find you a blanket."
    return

# Rank 3: The Call
label ash_rank3:
    "Ash's phone buzzes on the observatory desk. DAD. He lets it ring out, then it rings again."
    ash neutral "He wants me to take the internship at his firm. Risk analysis. He says astronomy is a hobby with a library card."
    ash "I haven't told him I applied to a telescope in Chile. Atacama. The darkest sky on Earth."
    menu:
        "You don't owe anyone a smaller sky. Tell me about Chile.":
            $ ls_resolve(0)
            ash happy "...It's a desert so dry nothing grows. You can see your shadow by starlight. Your own shadow."
            ash neutral "I've never said that out loud to anyone."
        "Maybe do both? Internship now, Chile later.":
            $ ls_resolve(1)
            ash neutral "Maybe. That's what I tell myself. Later keeps getting further away, though."
        "Risk analysis pays a lot better than stars.":
            $ ls_resolve(2)
            ash sad "That's exactly what he says. Word for word, kind of."
    return

# Rank 4: The Talk
label ash_rank4:
    "The department needs someone to give the public talk at the next open night. Thirty minutes. Microphone. Real audience."
    ash neutral "They asked me. I said yes before I thought about it. Now I've thought about it."
    ash "I can talk to one person about the universe. I can't talk to thirty people about anything."
    menu:
        "Practice on me. Pretend I'm thirty people.":
            $ ls_resolve(0)
            "He starts off staring at his shoes. By minute ten he's waving his arms about neutron stars. By minute twenty you're actually learning something."
            ash happy "You're a good thirty people."
        "Just read off the slides.":
            $ ls_resolve(1)
            ash neutral "The slides are mostly pictures. I'd be reading the word \"wow\" a lot."
        "Then why did you say yes?":
            $ ls_resolve(2)
            ash sad "Because I wanted to be the kind of person who says yes. Apparently I'm not."
    return

# Rank 5: Cloudy
label ash_rank5:
    "The night of the talk, the sky is solid cloud. No telescope, no stars. Ash stands at the front of a room of forty people with nothing to show them."
    "He looks at you in the second row like a drowning man looks at a boat."
    menu:
        "Mouth \"talk about Chile\" at him.":
            $ ls_resolve(0)
            "He blinks. Then he talks about the desert where you can see your own shadow by starlight. Nobody misses the telescope."
            ash happy "I talked for forty minutes. I went over. I never go over."
        "Give him a thumbs up.":
            $ ls_resolve(1)
            "He gets through it. It's stiff, but people clap. He looks relieved more than proud."
        "Leave early to beat the crowd.":
            $ ls_resolve(2)
            "You hear later that he finished. He doesn't mention that you left. He doesn't have to."
        "💗 Squeeze his hand before he goes up. \"I'll be right here the whole time.\"" if ls_show(3):
            $ ls_resolve(3)
            "He looks at his hand, then at you. Then he walks up there and talks for forty minutes without looking at his shoes once."
            ash blush "Your hand was warm. That's... an observation. Scientifically."
    return

# Rank 6: The Email
label ash_rank6:
    "Ash is sitting on the observatory steps with his laptop open, not moving."
    ash surprised "Atacama wrote back. They want me. Twelve months, starting in the fall. Data assistant on the big array."
    ash neutral "I've read it eleven times. I keep waiting for the part where it says \"just kidding.\""
    menu:
        "Ash! You did it! You're going to see your shadow by starlight.":
            $ ls_resolve(0)
            ash happy "I'm going to see my shadow by starlight."
            "He says it like a spell. Then he laughs, a real one, loud enough to echo off the dome."
        "Congrats. Now you have to tell your dad.":
            $ ls_resolve(1)
            ash neutral "Yeah. Thanks. I was trying to have one minute first."
        "A whole year? That's a long time to be gone.":
            $ ls_resolve(2)
            ash sad "...Yeah. I know. I thought you'd be happy."
    return

# Rank 7: Dinner
label ash_rank7:
    ash neutral "My dad's in town Sunday. Dinner. I'm going to tell him about Chile."
    ash "Would you come? You don't have to say anything. Just... be a person I'm not scared in front of."
    menu:
        "I'll be there. And I'll say something if he's unfair.":
            $ ls_resolve(0)
            "His dad is polite and cold and asks about salaries. Ash tells him anyway. His voice shakes. He doesn't stop."
            ash happy "He didn't say yes. But he didn't say no. That's never happened."
        "I'll come, but this is between you two.":
            $ ls_resolve(1)
            "You sit quietly. Ash gets it out. His dad says \"we'll talk about it\" and pays the bill."
        "I don't think I should get involved with family stuff.":
            $ ls_resolve(2)
            ash sad "No. Right. That's fair. I'll be fine."
        "💗 I'll come. I want to meet the man who made you. I like what he made." if ls_show(3):
            $ ls_resolve(3)
            ash blush "You can't say things like that before I have to be brave. I'll forget my whole speech."
            "He doesn't. Under the table, he holds on to your knee the whole time he talks."
    return

# Rank 8: Light Pollution
label ash_rank8:
    "The city's approved a new stadium next to campus. Floodlights. Ash has the plans spread over the observatory floor."
    ash angry "They'll wash out the whole southern sky. The open nights are done. Thirty years of open nights."
    ash neutral "I keep thinking, I'm leaving anyway. Why should I care. But I do."
    menu:
        "Then fight it. Public comment is next week. I'll help you write it.":
            $ ls_resolve(0)
            "You spend two nights writing. Ash brings photos of the same patch of sky, before and after a parking lot went in. It's devastating."
            ash happy "If we lose, at least it'll be on the record. That somebody noticed."
        "You'll have the darkest sky on Earth soon. Let this one go.":
            $ ls_resolve(1)
            ash neutral "Maybe. But this was the first one. You don't let the first one go."
        "It's just a stadium. People need those too.":
            $ ls_resolve(2)
            ash sad "I know. People need a lot of things. I'm just never on the list."
    return

# Rank 9: The Last Open Night
label ash_rank9:
    "The city council voted. The floodlights face down now, shielded, dark sky rules. Ash's letter got read out loud."
    "He's planned one more open night before he decides about Chile. The line goes down the stairs."
    ash neutral "There's a staff job here now. Full time. Running the observatory. They offered it to me this morning."
    ash "Chile or here. Darkest sky on Earth, or the one I fought for. I don't know which one is braver."
    menu:
        "Whichever one you pick, I'm proud of you.":
            $ ls_resolve(0)
            ash happy "...You always say the thing that makes it simple. I'll pick. I just needed someone to not pick for me."
        "Chile. You'll regret it otherwise.":
            $ ls_resolve(1)
            ash neutral "Maybe. I've regretted plenty already. I've survived it."
        "Stay. Obviously.":
            $ ls_resolve(2)
            ash sad "Obviously. Right. Everyone always knows what I should do."
        "💗 Ash, I don't want to tell you where to go. I just want to be wherever you look up from." if ls_show("confess"):
            $ ls_resolve("confess")
            ash surprised "You... that's. That's the best thing anyone's ever said to me and it's about astronomy."
            ash blush "I like you. I've liked you since you lay down in the wet grass. I didn't know how to say it without a telescope."
            ash happy "So. Yes. Whatever this is. Yes."
    return

# Rank 10: Your Shadow
label ash_rank10:
    "Ash takes the observatory job. He signs on the dome steps, in pen, with you watching."
    "Then he turns off every light in the building and takes you up to the roof."
    ash neutral "Look down."
    "It's faint. It's barely there. But the stars are bright enough tonight that you can see your shadow."
    ash happy "It's not Chile. But it's ours. Somebody had to keep it dark."
    menu:
        "You kept it dark. You kept it.":
            $ ls_resolve(0)
            ash happy "We did. I'm putting your name on the plaque. Small font. Still counts."
        "Is that... my shadow? From starlight?":
            $ ls_resolve(1)
            ash happy "From Venus, mostly. Don't tell anyone. It ruins the speech."
        "You'll still go to Chile one day.":
            $ ls_resolve(2)
            ash neutral "One day. For a visit. And I'll send you a picture of my shadow. And yours'll be here."
    return

# Hangout, from Rank 1
label ash_hangout1:
    ash neutral "Every atom of iron in your blood was made in a star that died. Sorry. I say that to everyone. It's still true."
    return

# Hangout, from Rank 1
label ash_hangout2:
    "Ash teaches you to find the North Star from the Big Dipper. You find it on the third try. He claps exactly twice."
    return

# Hangout, from Rank 1
label ash_hangout3:
    ash neutral "I run at five in the morning because Mercury's only up before sunrise. That's the whole reason. I hate running."
    return

# Hangout, from Rank 4
label ash_hangout4:
    ash happy "A kid at open night asked if aliens are real. I said \"probably, but they're very far away and they're probably shy.\" She said \"like you.\" Rude. Accurate."
    return

# Hangout, from Rank 4
label ash_hangout5:
    "You lie on the grass and he narrates satellites going over. One of them is a weather satellite. He waves at it."
    return

# Hangout, from Rank 7
label ash_hangout6:
    ash neutral "My dad sent me an article about the Atacama array. No message. Just the link. That's the nicest thing he's ever done."
    return

# Hangout, from Rank 7
label ash_hangout7:
    ash blush "I used to only feel calm with the sky. Now it's the sky and one other thing. You're the other thing. That's the whole sentence."
    return

# Moment: The Geminid meteor shower (2029-12-13, late)
label ash_moment_ash_geminids:
    "Hollins Park. It's his birthday, and it's below freezing, and he's brought two sleeping bags and a thermos."
    "The meteors come one every minute, then two. Ash stops counting at sixty."
    ash happy "Best birthday. You came. And the sky came. Everything showed up."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: Your Shadow
label ash_rank10_romance:
    $ ls_cg('ash-rank10')
    "Ash takes the observatory job. He signs on the dome steps, in pen, with you watching."
    "Then he turns off every light in the building and takes you up to the roof."
    ash neutral "Look down."
    "Two faint shadows on the concrete, side by side, from starlight alone."
    ash blush "I didn't need Chile to see it. I just needed someone standing next to me in the dark."
    menu:
        "I love you. Even in the dark. Especially.":
            $ ls_resolve(0)
            ash blush "I love you. I've been saving that one for a clear night. This is the clearest one."
        "Our shadows are touching.":
            $ ls_resolve(1)
            ash happy "They do that. Physics. Also me, leaning."
        "You turned off a whole building for this.":
            $ ls_resolve(2)
            ash neutral "Facilities is going to kill me. Worth it."
    return

# After the confession, if you flirted at least twice before
label ash_confess_warm:
    ash blush "You held my hand before the talk. And at dinner. I'm bad at signals but I'm not THAT bad."
    return

# Confessing from the phone, after Rank 9
label ash_confess_phone:
    "The observatory steps. Ash is pretending to check the weather app, again."
    ash neutral "You said you needed to tell me something. Is it about the stadium? Because I've moved on. Mostly."
    mc "Ash, I don't want to tell you where to go. I just want to be wherever you look up from."
    ash surprised "You... that's. That's the best thing anyone's ever said to me and it's about astronomy."
    ash blush "I like you. I've liked you since you lay down in the wet grass. I didn't know how to say it without a telescope."
    ash happy "So. Yes. Whatever this is. Yes."
    return

# Milestone: the first date
label ash_first:
    ash blush "That was a date. I checked. I asked myself and I said yes."
    return

# Milestone: the first kiss
label ash_kiss:
    "The observatory dome, the slit open to the sky. He's trying to show you the Andromeda galaxy. You're not looking at it."
    ash blush "You're supposed to look through the eyepiece."
    $ ls_cg('ash-kiss')
    "You kiss him instead. Somewhere two and a half million light-years away, Andromeda waits."
    return

# Milestone: a night together (fades to black)
label ash_night:
    ash blush "It's going to cloud over at one. I checked. So there's no reason to stay up. Unless. You know."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('ash-morning')
    "Morning. He's already up, writing sunrise times on your bathroom mirror in your eyeliner. \"So you know when to wake me,\" he says."
    return

# Caught: they found out about [other_name]
label ash_jealous:
    ash sad "I saw you with [other_name]. I wasn't looking for it. I'm very good at noticing small things in the dark."
    ash angry "I don't know the rules. I've never done this. But I don't think the rules are this."
    ash sad "Tell me if I'm wrong. Please."
    return

# They end it
label ash_breakup:
    ash sad "I keep checking the sky for you. That's a bad sign. In my field, that's a bad sign."
    ash "I think I need to go back to looking at things that don't look back. Just for a while."
    "He walks off toward the dome. The slit stays closed all night."
    return

# You end it
label ash_dumped:
    ash sad "Oh. Okay."
    ash "Light from some stars takes years to get here. I think this is going to take a while to reach me. I'll be fine when it does."
    return

# Before a secret date
label ash_secret:
    ash neutral "Aren't you seeing someone? I'm bad at people, but I'm good at orbits. This one looks unstable."
    return

# A date spot Ash loves
label ash_date_love:
    ash happy "This is a good one. Top three. I'm going to remember the exact time. 9:41."
    return

# A date spot Ash hates
label ash_date_hate:
    ash sad "It's very loud. I can't hear myself think. I can hear you, though. Just you. That's okay."
    return

# Ash's lines on the stargaze date
label ash_date_stargaze:
    ash happy "Your roof has a terrible horizon and too much light and I love it. That's Orion. Don't let him take credit for anything."
    return

# Ash's lines on the museum_night date
label ash_date_museum_night:
    ash neutral "There's a meteorite in the east wing. You can touch it. It's four billion years old. So, older than both of us. Barely."
    return

# Ash's lines on the riverwalk date
label ash_date_riverwalk:
    ash neutral "The river reflects the moon. That's the closest the city gets to two of anything in the sky."
    return

# Ash's lines on any other date
label ash_date_generic1:
    ash neutral "I brought a star map. For later. In case. I always have a star map. It's not weird. It's a little weird."
    return

# Ash's lines on any other date
label ash_date_generic2:
    ash blush "I practiced conversation topics. I have eleven. Ten are about space. You get to pick one."
    return
