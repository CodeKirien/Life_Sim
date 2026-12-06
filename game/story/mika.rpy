# Mika Sato: The Streamer.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Options call ls_resolve(...) the moment they're picked; the number is the option's position in
# game/lifesim/data/people/mika.py, so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: Boss Fight
label mika_rank1:
    "Night Market Row. A girl with a huge pink ponytail is holding her phone up to a plate of dumplings."
    mika happy "Okay chat, this is the FINAL BOSS. Pork and chive. It has defeated me twice. I am going in."
    "She bites. She burns her mouth. She sees you watching."
    mika surprised "OW. Hi! Sorry! Do you want to be on stream? You don't have to be on stream."
    menu:
        "Wave at chat. \"Hi chat. She's doing great.\"":
            $ ls_resolve(0)
            mika happy "CHAT LOVES YOU. They're spamming hearts. You're famous now. I'm Mika. Sit, sit!"
        "No stream, thanks. But are you okay?":
            $ ls_resolve(1)
            mika neutral "Fine! Burned. Brave. Okay, turning the camera this way. You're safe."
        "Do you film everything you eat?":
            $ ls_resolve(2)
            mika sad "...Most things. It's my job. Kind of. Sorry. Bye!"
    return

# Rank 2: Off Stream
label mika_rank2:
    "Juniper Café, Tuesday. Mika's at a corner table with a laptop. No camera. She looks smaller without it."
    mika neutral "This is my off-stream day. I come here to work on... a thing. A game. Don't tell chat. Nobody knows."
    menu:
        "Can I see it? I won't tell anyone.":
            $ ls_resolve(0)
            "It's a tiny pixel bunny walking through a forest at night, collecting lost things and returning them. It's beautiful. It's unfinished."
            mika blush "It's been four years. It's not done. It's never done. You're the first person who's seen it."
        "A game? Like, you code?":
            $ ls_resolve(1)
            mika neutral "Code, art, music, all of it. Badly. Slowly. But yes."
        "Why not just stream it? Your fans would love it.":
            $ ls_resolve(2)
            mika sad "That's exactly why I don't. Then it's theirs. I want one thing that's mine."
    return

# Rank 3: The Numbers
label mika_rank3:
    "Mika's apartment. Three monitors, ring lights, a wall of plushies. She's staring at a graph."
    mika neutral "Forty thousand followers. Average viewers: two thousand. Down from three last month. If I take a week off, it drops again."
    mika sad "I haven't taken a day off in two years. I streamed from the hospital when I had my tonsils out."
    menu:
        "Two thousand people watching is huge. But you're not a number.":
            $ ls_resolve(0)
            mika surprised "...Not a number. I am kind of a number, though. That's the job."
            mika neutral "But thanks. It's nice to hear from someone who doesn't care about the graph."
        "Maybe stream fewer hours, but better ones?":
            $ ls_resolve(1)
            mika neutral "Fewer hours. The algorithm doesn't like fewer. But... maybe. Maybe."
        "You streamed from a hospital? That's a little much.":
            $ ls_resolve(2)
            mika angry "I KNOW it's a little much. Everything I do is a little much. That's the brand."
    return

# Rank 4: Comments
label mika_rank4:
    "Karaoke, Wednesday. Mika's not singing. She's reading comments on her phone, scrolling and scrolling."
    mika sad "Somebody made a whole video about how I'm \"fake cute.\" Ninety thousand views. More than any of mine."
    mika neutral "It's fine. It's the internet. It's fine. I'm going to keep reading it."
    menu:
        "Take her phone gently. \"Sing with me instead.\"":
            $ ls_resolve(0)
            "She resists for a second. Then she picks the loudest song on the machine. By the second chorus she's laughing."
            mika happy "That's the first time I've sung without a camera since I was eighteen."
        "Block them and report it.":
            $ ls_resolve(1)
            mika neutral "I did. Twice. There's always another one. But yeah. Blocked."
        "Maybe there's some truth in it?":
            $ ls_resolve(2)
            mika angry "Wow. Okay. Thanks. Great. Really helpful."
    return

# Rank 5: The Break
label mika_rank5:
    "Mika posts a message: \"Taking a week off. Love you chat. Be nice to each other.\" Then she turns off her phone and stares at you."
    mika neutral "I did it. I don't know what people do with a week. What do people DO?"
    menu:
        "We're going to work on the bunny game. All week. No camera.":
            $ ls_resolve(0)
            "Seven days. You do the testing. She does everything else. By Sunday the bunny can swim. She cries when it swims."
            mika happy "I made more progress in one week than in a year. Because nobody was watching."
        "We're going to do nothing. Movies. Snacks. Sleep.":
            $ ls_resolve(1)
            mika neutral "Nothing. Okay. I'll try nothing. I'm going to be terrible at nothing."
        "Check your follower count after. I bet it's fine.":
            $ ls_resolve(2)
            mika sad "Why would you... now I'm going to check. Great."
        "💗 We're going to do whatever you want. As long as I'm there for all of it." if ls_show(3):
            $ ls_resolve(3)
            mika blush "All of it? Like ALL of it? Even the boring parts? ...That's a lot of you. I want a lot of you."
            "She spends the whole week with her head on your shoulder, working on the bunny game. On day five she falls asleep there."
    return

# Rank 6: The Demo
label mika_rank6:
    "Mika's back streaming. But she's done something. She's submitted a demo of the bunny game to an indie showcase."
    mika neutral "Under a fake name. Nobody knows it's me. I wanted to know if it's good, or if people only like it because I'm Mika."
    "Her phone buzzes. She reads it. She sits down on the floor."
    mika surprised "It got in. It got IN. Twelve games picked from eight hundred. They didn't know it was me."
    menu:
        "It's good because it's good. Not because of who made it.":
            $ ls_resolve(0)
            mika happy "...It's good because it's good. I'm going to put that on a pillow."
        "Now you have to finish it.":
            $ ls_resolve(1)
            mika neutral "Oh no. You're right. Oh no. Oh, I'm so excited. Oh no."
        "Are you going to tell people it's you?":
            $ ls_resolve(2)
            mika neutral "Not yet. Can I have one minute of it being just good? Before it's mine?"
    return

# Rank 7: Reveal
label mika_rank7:
    mika neutral "The showcase is a livestream. Twelve devs. They want me to come on and talk about the game. As the dev. With my face."
    mika sad "If I say it's me, the hate video guy wins. Everyone'll say I only got picked because I'm a streamer."
    menu:
        "But they picked it blind. You have proof. Tell that story.":
            $ ls_resolve(0)
            mika surprised "...They picked it blind. Before they knew. That's... that IS the story. Oh my god."
            mika happy "I'm going to tell everyone. The whole thing. Fake name. Blind pick. All of it."
        "You can stay anonymous. It's allowed.":
            $ ls_resolve(1)
            mika neutral "I could. I want people to know, though. I want my name on it. I think."
        "People are going to say that no matter what.":
            $ ls_resolve(2)
            mika sad "Yeah. I know. Thanks for the reminder."
        "💗 Tell them. And then tell them who your playtester is. I want the credit." if ls_show(3):
            $ ls_resolve(3)
            mika blush "You want to be in the credits? Like. In MY game? Forever?"
            mika happy "Okay. \"Special thanks: my favorite person.\" No, that's too much. It's exactly enough."
    return

# Rank 8: The Showcase
label mika_rank8:
    "Mika's on the showcase stream. She tells the truth. The blind pick. The fake name. Four years."
    "Chat goes wild. Some of it's mean. Most of it isn't. Her game gets wishlisted eight thousand times in one hour."
    mika neutral "Eight thousand. For a bunny. Picking up lost things. I can't breathe."
    menu:
        "Breathe. You did it. With your own name.":
            $ ls_resolve(0)
            mika happy "With my own name. Mika Sato. Developer. That's a different person than the one who eats dumplings on camera. It's also the same person. Both."
        "Now you need a release date.":
            $ ls_resolve(1)
            mika neutral "Release date. Yes. I'm going to pick one. Soon. Ish. March. Ish."
        "Did you read the mean comments?":
            $ ls_resolve(2)
            mika sad "Not until you asked. Now I'm going to."
    return

# Rank 9: Launch
label mika_rank9:
    "The game is done. Mika's planning a launch party at The Lantern. No stream. Real people. She's terrified."
    mika neutral "On stream, I know what to do. In a room, people look at you with their actual faces. What if nobody comes? What if everyone comes?"
    menu:
        "I'll be there first. I'll stand by the door and say hi to everyone.":
            $ ls_resolve(0)
            mika happy "Door duty. You're a bouncer now. A nice one. Okay. Okay okay okay."
        "Just treat it like a stream. Pretend there's a camera.":
            $ ls_resolve(1)
            mika neutral "That's a good trick. I'll pretend. It's what I do best."
        "It's just a party. Relax.":
            $ ls_resolve(2)
            mika sad "It's not just a party. It's four years. It's everything."
        "💗 Mika, I'll be there first. And I'd like to be there for every launch after this. As your player two." if ls_show("confess"):
            $ ls_resolve("confess")
            mika surprised "Player two. As in. Co-op. As in, you mean..."
            mika blush "YES. Okay. YES. I've been hoping for like five months. I made you a bunny. I was going to give it to you at the party."
            mika happy "Here. It's a little you. It's very cool. You're very cool. Okay. Player two. Okay."
    return

# Rank 10: Save Point
label mika_rank10:
    "The Lantern. The game's on every screen in the bar. Real people are playing it with real faces."
    "A kid finds a secret area Mika hid in the first level. He screams. She screams. They scream together."
    mika happy "He found the secret! Nobody was supposed to find it for MONTHS!"
    menu:
        "What's in the secret area?":
            $ ls_resolve(0)
            mika happy "A campfire. A bench. A save point. That's all. Just somewhere to rest. Every game needs one."
        "You did it. Four years.":
            $ ls_resolve(1)
            mika happy "Four years and one week off. The week off was the most important part."
        "Look at all these people.":
            $ ls_resolve(2)
            mika happy "Real people! With faces! I'm not even scared! I'm a little scared! It's GREAT!"
    return

# Hangout, from Rank 1
label mika_hangout1:
    mika happy "Rate my plushie wall. Out of ten. The bunny on top is a ten. The rest are fighting for second."
    return

# Hangout, from Rank 1
label mika_hangout2:
    "Mika tries to teach you a fighting game. You win by mashing buttons. She demands a rematch. And another. And another."
    return

# Hangout, from Rank 1
label mika_hangout3:
    mika neutral "Fun fact: I'm actually really shy. The stream is a costume. A very loud, pink costume."
    return

# Hangout, from Rank 4
label mika_hangout4:
    mika happy "I added a fishing minigame to the bunny game. The bunny catches boots. Only boots. It's beautiful."
    return

# Hangout, from Rank 4
label mika_hangout5:
    "You go thrifting and she buys a sweater with a bunny on it. Then she buys you the matching one. You both wear them. Immediately."
    return

# Hangout, from Rank 7
label mika_hangout6:
    mika neutral "I muted the hate video guy. Not blocked. Muted. He can talk all he wants. I just don't have to hear it anymore."
    return

# Hangout, from Rank 7
label mika_hangout7:
    mika blush "When I'm with you I forget where the camera is. That never happens. That's the best thing that's ever happened."
    return

# Moment: Mika's game launch party (2030-03-01, evening)
label mika_moment_mika_launch:
    "The Lantern, decorated in pink. Every screen runs the bunny game. Mika stands in the middle, no phone in her hand."
    mika happy "You came!! You're my first guest! I'm putting you in the credits as \"first guest.\" That's a real credit now."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: Save Point
label mika_rank10_romance:
    $ ls_cg('mika-rank10')
    "The Lantern. The game's on every screen. A kid finds the secret area: a campfire, a bench, a save point."
    "Next to the bunny at the fire, there's a second little character. It looks a lot like you."
    mika blush "That's my save point. Every game needs one. Mine's you."
    menu:
        "I love you. Player one.":
            $ ls_resolve(0)
            mika blush "I love you, player two. That's the best dialogue I've ever written and I didn't write it."
        "I'm in your game.":
            $ ls_resolve(1)
            mika happy "You're in ALL my games. Forever. Sorry. That's the license agreement."
        "The kid's asking who the second character is.":
            $ ls_resolve(2)
            mika happy "Tell him! No, I'll tell him. \"That's my person.\" He said \"gross.\" He's right. It's great."
    return

# After the confession, if you flirted at least twice before
label mika_confess_warm:
    mika blush "You spent my whole week off with me. And you asked to be in the credits. I'm not dense!! I'm just pink!!"
    return

# Confessing from the phone, after Rank 9
label mika_confess_phone:
    "Mika's apartment. The ring light is off. Just the glow of the bunny game on one monitor."
    mika neutral "You said you needed to tell me something before the launch. Is it bad? It's bad. Tell me fast."
    mika neutral "...Wait. You're smiling. Okay. Go."
    mc "Mika, I'll be there first. And I'd like to be there for every launch after this. As your player two."
    mika surprised "Player two. As in. Co-op. As in, you mean..."
    mika blush "YES. Okay. YES. I've been hoping for like five months."
    return

# Milestone: the first date
label mika_first:
    mika blush "First date! No stream! I didn't even want to stream it! That's how you know it's real!"
    return

# Milestone: the first kiss
label mika_kiss:
    "Her apartment, the ring light off. She's showing you the last level of the bunny game. The bunny reaches the end."
    mika blush "This is where the credits roll. I don't want the credits to roll."
    $ ls_cg('mika-kiss')
    "So you don't let them."
    return

# Milestone: a night together (fades to black)
label mika_night:
    mika blush "No stream tomorrow. I already posted. \"Offline. Personal reasons.\" You're the personal reasons."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('mika-morning')
    "Morning. Mika is under three blankets and a plushie pile, wearing the bunny sweater, and refusing to be awake. \"Five more minutes,\" she says. It's noon."
    return

# Caught: they found out about [other_name]
label mika_jealous:
    mika sad "I saw you with [other_name]. It wasn't even on the internet. It was in real life. Which is worse."
    mika angry "I'm a lot. I know. But I'm all in. I thought you were too."
    return

# They end it
label mika_breakup:
    mika sad "I think I need to log off. Not from the stream. From this. I'm sorry. I'm really sorry."
    return

# You end it
label mika_dumped:
    mika sad "Oh. Oh, okay. Game over. Ha. Ha ha."
    mika "Sorry. I do jokes when I'm sad. I'm going to go do a lot of jokes, alone, for a while."
    return

# Before a secret date
label mika_secret:
    mika neutral "Wait. Aren't you with someone? I'm not a side quest. I'm a main story. I worked really hard on my main story."
    return

# A date spot Mika loves
label mika_date_love:
    mika happy "THIS IS THE BEST!!! Best date!!! I'd give it a speedrun record!!!"
    return

# A date spot Mika hates
label mika_date_hate:
    mika sad "It's just... walking. By water. For a long time. ...Can we walk faster? Can we walk to a dumpling place?"
    return

# Mika's lines on the nightmarket date
label mika_date_nightmarket:
    mika happy "Boss rematch! Pork and chive! I'm not streaming it. You're my whole audience. Watch me win."
    return

# Mika's lines on the skating date
label mika_date_skating:
    mika happy "I'm going to fall like a cartoon. Hold my hand! Both hands! I'm holding on to you like a controller!"
    return

# Mika's lines on the records_booth date
label mika_date_records_booth:
    mika neutral "I'm looking for the weirdest record they have. For my game's soundtrack. It has to be weird. Help me find a weird one."
    return

# Mika's lines on any other date
label mika_date_generic1:
    mika neutral "My phone's in my bag. On airplane mode. Chat thinks I'm asleep. I'm not asleep. I'm with you."
    return

# Mika's lines on any other date
label mika_date_generic2:
    mika blush "I wore the bow. The big one. It's my date bow. It's the only bow."
    return
