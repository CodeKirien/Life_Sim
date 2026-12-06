# Sasha Volkova: The DJ.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Options call ls_resolve(...) the moment they're picked; the number is the option's position in
# game/lifesim/data/people/sasha.py, so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: Thirty Seconds
label sasha_rank1:
    "Spin Cycle Records. A girl with long silver hair and huge headphones has been playing the same thirty seconds of a record for an hour. Eyes closed."
    "When she finally opens them, you're the first thing she sees."
    sasha neutral "...What. It's a good thirty seconds."
    menu:
        "Can I hear it?":
            $ ls_resolve(0)
            "She puts the headphones on you. It's a horn line, warm and wobbly, like an old film. You close your eyes too."
            sasha happy "Right? That's a sample. That's going in something. Sasha. I DJ. You have good ears."
        "Must be a really good thirty seconds.":
            $ ls_resolve(1)
            sasha neutral "Best thirty seconds on this record. The rest is filler. Don't buy it."
        "Isn't that annoying for everyone else?":
            $ ls_resolve(2)
            sasha neutral "That's what the headphones are for."
            "She closes her eyes again. Conversation over."
    return

# Rank 2: The Set
label sasha_rank2:
    "Night Market Row, Friday, 1 a.m. The block party's packed. Sasha's behind the decks, under a string of red lanterns, and the whole street is moving."
    "She spots you and nods toward the speaker. You go stand there. She plays the horn sample. Just for you, you think."
    menu:
        "Dance. Badly. Commit to it.":
            $ ls_resolve(0)
            "You're terrible. She's laughing so hard she nearly drops the needle. After the set, she finds you."
            sasha happy "Worst dancer on the street. Best energy. Come back next Friday."
        "Nod along by the speaker.":
            $ ls_resolve(1)
            sasha neutral "You came. Cool. You nod on the beat. That's more than most."
        "Ask her to turn it down a bit.":
            $ ls_resolve(2)
            sasha angry "It's a block party. It's supposed to be loud."
    return

# Rank 3: Ringing
label sasha_rank3:
    "Riverside Path, Sunday morning. Sasha's sitting on a bench, headphones on, but they're not plugged into anything."
    sasha neutral "Ears are ringing. They ring after every set. Usually it stops by Sunday. It's Sunday. It's not stopping."
    sasha "I wear these so it's quieter. Not so I can hear. Funny, right."
    menu:
        "That's not funny. Have you seen a doctor?":
            $ ls_resolve(0)
            sasha sad "...No. Because if I go, they'll tell me. And then it's real."
            sasha neutral "Okay. Okay. I'll make an appointment. You're annoying. Thank you."
        "Maybe take a week off from playing.":
            $ ls_resolve(1)
            sasha neutral "A week. Maybe. Friday's a big one, though."
        "Ringing's normal for DJs, right?":
            $ ls_resolve(2)
            sasha neutral "Yeah. Normal. That's what I keep telling myself."
    return

# Rank 4: The Audiologist
label sasha_rank4:
    "Sasha comes out of the audiologist with a printout and no expression."
    sasha neutral "Tinnitus. Mild hearing loss in the high range. Early. Reversible? No. Stoppable? Yes. If I'm careful."
    sasha sad "Earplugs. Lower monitors. Shorter sets. Breaks. Basically, everything I've never done once."
    menu:
        "Then we make it a routine. I'll help you stick to it.":
            $ ls_resolve(0)
            sasha surprised "A routine. Me. With a schedule."
            sasha neutral "...Okay. Write it down. If it's written down, I might do it."
        "At least it's not getting worse.":
            $ ls_resolve(1)
            sasha neutral "Not if I listen to them. Big if."
        "Maybe it's time to quit DJing.":
            $ ls_resolve(2)
            sasha angry "It's the only thing I'm good at. You don't just quit what you're good at."
    return

# Rank 5: Earplugs
label sasha_rank5:
    "Friday. Sasha's first set with earplugs. She's convinced everything will sound like it's underwater."
    sasha neutral "What if I can't hear the mix? What if I play it wrong and everyone knows?"
    menu:
        "Stand by the speaker. \"If it sounds wrong, I'll tell you. Thumbs up or down.\"":
            $ ls_resolve(0)
            "Thumbs up. Thumbs up. Thumbs up. She stops checking you by the third track. The crowd never notices a thing."
            sasha happy "It was fine. It was GOOD. I could hear everything that mattered."
        "You'll be fine. You know this stuff by heart.":
            $ ls_resolve(1)
            sasha neutral "By heart. Maybe. Let's find out."
        "Just skip the earplugs for one more night.":
            $ ls_resolve(2)
            sasha sad "One more night. That's how it got like this."
        "💗 Stand by the speaker. \"Watch me instead of the crowd. I'll be your mix.\"" if ls_show(3):
            $ ls_resolve(3)
            sasha blush "Watch... you. For a whole set. That's very distracting. That's a bad idea. I'm going to do it."
            "She watches you the whole set. You watch her back. Somewhere in the middle she plays the horn sample again, and doesn't break eye contact once."
    return

# Rank 6: The Label
label sasha_rank6:
    "A small label emailed Sasha. They heard a set someone posted. They want an album. Ten tracks. Her own music, not a DJ mix."
    sasha surprised "An album. Me. With a cover and a name and everything."
    sasha neutral "I've never finished a track. I make thirty seconds. Then I move on. I'm good at thirty seconds."
    menu:
        "Then make ten tracks out of thirty seconds you love. Start with the horn.":
            $ ls_resolve(0)
            sasha neutral "...Start with the horn. Huh. Build out from there."
            sasha happy "Okay. Okay, I have to go. I have to go make something. Bye. Thank you. Bye."
        "That's huge. Say yes!":
            $ ls_resolve(1)
            sasha neutral "I said yes already. Before I thought. Now I'm thinking."
        "Can you do an album with your ears like this?":
            $ ls_resolve(2)
            sasha sad "Thanks. I hadn't thought of that until right now."
    return

# Rank 7: Field Recordings
label sasha_rank7:
    "Sasha wants to make the album out of the city. Real sounds. She's bought a little recorder and wants you to come with her to collect them."
    sasha neutral "Quiet sounds. That's the point. I've spent ten years making things loud. I want to see if I can hear the small stuff still."
    menu:
        "Let's go everywhere. The river, the market, the roof.":
            $ ls_resolve(0)
            "You spend a whole day collecting the city. A bike bell. The river under the bridge. A pigeon. Someone laughing at a café. She records your footsteps on the roof."
            sasha happy "I could hear all of it. Every bit. I didn't know how much I'd missed."
        "Sounds like a lot of walking. I'm in, though.":
            $ ls_resolve(1)
            sasha neutral "A lot of walking. And standing still. Mostly standing still."
        "Isn't it easier to just download sound effects?":
            $ ls_resolve(2)
            sasha neutral "Easier. Sure. They wouldn't be ours, though."
        "💗 Let's go everywhere. Record me too. I want to be on the album." if ls_show(3):
            $ ls_resolve(3)
            sasha blush "You want to be... okay. Say something. Anything. ...No, that's too nice, I can't use that, I'll cry in the studio."
            "She records you laughing at a pigeon on the riverwalk. She plays it back four times. She doesn't let you hear it."
    return

# Rank 8: Her Mother
label sasha_rank8:
    "Sasha's mother calls. Sasha puts her on speaker. A woman's voice, sharp, Russian accent: \"You are still doing the music? With your ears?\""
    "Sasha hangs up without saying goodbye."
    sasha sad "She was a concert pianist. Moscow, then here. She lost hearing in one ear at forty. Stopped playing. Never touched a piano again."
    sasha neutral "She thinks I'm doing the same thing. Only faster."
    menu:
        "Tell her about the routine. Show her you're doing it differently.":
            $ ls_resolve(0)
            "Sasha calls her back. She explains the earplugs, the levels, the breaks. Her mother is quiet for a long time. Then: \"Send me the album. When it's done.\""
            sasha happy "She wants to hear it. She hasn't wanted to hear anything in fifteen years."
        "She's scared for you. That's all.":
            $ ls_resolve(1)
            sasha neutral "I know. Scared sounds a lot like angry, in our family."
        "Maybe she's right?":
            $ ls_resolve(2)
            sasha angry "She's not right. She just stopped. I'm not stopping."
    return

# Rank 9: The Last Track
label sasha_rank9:
    "Nine tracks done. Sasha's stuck on the tenth. The last one. She plays you a draft. It's all the quiet sounds you collected. Then it just stops."
    sasha neutral "It needs an ending. Something that says... I don't know. That I'm going to be okay. That it's not about losing anything."
    menu:
        "End it with the horn sample. Where it all started.":
            $ ls_resolve(0)
            sasha surprised "...The first thirty seconds. At the end. Full circle."
            sasha happy "That's it. That's the whole album. I'm going to finish it tonight. Don't call me. Call me in the morning."
        "Let it fade into silence. That's an ending too.":
            $ ls_resolve(1)
            sasha neutral "Silence. Hm. Brave. Maybe too brave."
        "Just add a big drop. People love a drop.":
            $ ls_resolve(2)
            sasha neutral "That's the opposite of the point. But okay. I'll think about it."
        "💗 Sasha, end it with something that sounds like us. I want to be the last track. And the next thing after it." if ls_show("confess"):
            $ ls_resolve("confess")
            sasha surprised "The next... like. After. Like, you and me after."
            sasha blush "I already put you on it. Your laugh. From the riverwalk. It's the last thing you hear. I didn't know how to tell you except like that."
            sasha happy "So yeah. Yes. You're the last track. Obviously."
    return

# Rank 10: Quiet
label sasha_rank10:
    "The album release party. Night Market Row. Sasha plays all ten tracks live, earplugs in, levels down, under the red lanterns."
    "The last track ends with the horn sample. The whole street goes quiet to hear it. Somebody's grandmother is crying."
    "Afterwards, Sasha takes off her headphones, puts them around your neck, and just listens to the market for a minute."
    sasha happy "I can hear everything. The grill. The kids. You breathing. It's so good."
    menu:
        "You did it. And you can still hear it.":
            $ ls_resolve(0)
            sasha happy "I can still hear it. That's the part I'm proudest of. More than the album."
        "Your mom's on the phone.":
            $ ls_resolve(1)
            sasha neutral "She listened to the whole thing on speaker. She said \"the horn is good.\" That's a standing ovation, from her."
        "Play the horn again.":
            $ ls_resolve(2)
            sasha happy "Thirty seconds. Just for you. Like the first day."
    return

# Hangout, from Rank 1
label sasha_hangout1:
    sasha neutral "Every record has one perfect moment. Usually it's an accident. Somebody coughing. A door. That's the stuff I want."
    return

# Hangout, from Rank 1
label sasha_hangout2:
    "Sasha teaches you to beatmatch two records. You get it right once. She says \"see, you have ears\" and doesn't smile, but she's smiling."
    return

# Hangout, from Rank 1
label sasha_hangout3:
    sasha neutral "I run on Sundays. No music. Just the river. It's the only quiet I get."
    return

# Hangout, from Rank 4
label sasha_hangout4:
    sasha happy "Ringing stopped. First time in a month. I heard my fridge hum. I've never been so happy to hear a fridge."
    return

# Hangout, from Rank 4
label sasha_hangout5:
    "You sit on the roof with her, headphones off, and she names every sound she can hear. She gets to forty before the city drowns her out."
    return

# Hangout, from Rank 7
label sasha_hangout6:
    sasha neutral "I keep a log now. Set length, volume, breaks. On paper. Like a nerd. You made me a nerd."
    return

# Hangout, from Rank 7
label sasha_hangout7:
    sasha blush "I used to wear the headphones so nobody'd talk to me. I take them off around you so I don't miss anything you say."
    return

# Moment: Sasha's first headline set (2029-08-25, late)
label sasha_moment_sasha_headline:
    "Night Market Row, the main stage for the first time. The whole street is packed. Sasha finds you by the speaker before the first track."
    sasha happy "You came! Okay. Stand there. Don't move. I'm playing to you."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: Quiet
label sasha_rank10_romance:
    $ ls_cg('sasha-rank10')
    "The album release. Night Market Row. Ten tracks under the red lanterns, earplugs in, levels down."
    "The last track ends with the river, a bike bell, and a laugh. Your laugh. The whole street goes quiet to hear it."
    "Sasha takes off her headphones and puts them on you."
    sasha blush "That's you. You're the last thing on my first record. I wanted everybody to hear the best sound I know."
    menu:
        "I love you. Loud and quiet.":
            $ ls_resolve(0)
            sasha blush "I love you. Say it again. I want to hear it without anything in my ears."
        "You put my laugh on a record.":
            $ ls_resolve(1)
            sasha happy "Pressed into vinyl. Forever. You can't take it back. I checked."
        "Everyone's looking at us.":
            $ ls_resolve(2)
            sasha happy "Let them. Best crowd I've ever had. Best person in it."
    return

# After the confession, if you flirted at least twice before
label sasha_confess_warm:
    sasha blush "You told me to watch you for a whole set. And you wanted to be on the album. I'm half deaf in the high range. I still heard that."
    return

# Confessing from the phone, after Rank 9
label sasha_confess_phone:
    "Sasha's tiny studio. Egg-crate foam on every wall. Nine finished tracks on the screen."
    sasha neutral "You said you wanted to talk somewhere quiet. This is the quietest room I own. Go."
    mc "Sasha, end it with something that sounds like us. I want to be the last track. And the next thing after it."
    sasha surprised "The next... like. After. Like, you and me after."
    sasha blush "I already put you on it. Your laugh. From the riverwalk. It's the last thing you hear. I didn't know how to tell you except like that."
    return

# Milestone: the first date
label sasha_first:
    sasha blush "First date. I took the headphones off for the whole thing. That's never happened. That's a record. Ha. Record."
    return

# Milestone: the first kiss
label sasha_kiss:
    "The listening booth at Spin Cycle. You both have one ear of her headphones on. The horn sample plays."
    sasha blush "This is the thirty seconds. The perfect ones. I've been waiting for them to come around."
    $ ls_cg('sasha-kiss')
    "She kisses you right on the horn line. You're going to hear it every time, forever."
    return

# Milestone: a night together (fades to black)
label sasha_night:
    sasha blush "No set tonight. I took the night off. On purpose. Part of the routine. Also, part of a different plan. Involving you. Staying."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('sasha-morning')
    "Morning. Sasha's lying with her ear against your chest, eyes closed. \"Shh,\" she says. \"I'm listening. It's my favorite song.\""
    return

# Caught: they found out about [other_name]
label sasha_jealous:
    sasha sad "Saw you with [other_name]. I don't need good ears for that."
    sasha angry "I don't do background noise. Either I'm the track or I'm not."
    return

# They end it
label sasha_breakup:
    sasha sad "I need to go quiet for a while. That's new for me. I'm going to put the headphones back on. Don't text."
    return

# You end it
label sasha_dumped:
    sasha sad "Oh. Okay."
    sasha "That's... yeah. I'm going to go make something loud. Really loud. With earplugs in. Don't worry."
    return

# Before a secret date
label sasha_secret:
    sasha neutral "Aren't you with someone? I'm not a sample you lift and hide in the mix."
    return

# A date spot Sasha loves
label sasha_date_love:
    sasha happy "This is a good one. I'm recording it. In my head. Best quality. No compression."
    return

# A date spot Sasha hates
label sasha_date_hate:
    sasha sad "Ice is slippery and the music here is terrible. Hold my hand. For safety. And because of the music."
    return

# Sasha's lines on the records_booth date
label sasha_date_records_booth:
    sasha happy "My booth. My crates. My person. Three of my favorite things in a room the size of a closet."
    return

# Sasha's lines on the lantern date
label sasha_date_lantern:
    sasha neutral "I'm judging the playlist. Silently. It's fine. It's mostly fine. The third song's a crime."
    return

# Sasha's lines on the nightmarket date
label sasha_date_nightmarket:
    sasha neutral "Usually I'm behind the decks here. It's weird being in the crowd. Good weird. I can actually taste the food."
    return

# Sasha's lines on any other date
label sasha_date_generic1:
    sasha neutral "I made a playlist for tonight. Thirty songs. Thirty seconds of each. The best thirty seconds."
    return

# Sasha's lines on any other date
label sasha_date_generic2:
    sasha blush "No headphones. Look. My neck feels naked. It's fine. I want to hear you."
    return
