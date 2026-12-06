# Vic Castellano: The Bike Courier.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Options call ls_resolve(...) the moment they're picked; the number is the option's position in
# game/lifesim/data/people/vic.py, so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: One Wheel
label vic_rank1:
    "Riverside Path, 8 a.m. A courier with a red bob takes the corner on one wheel and nearly clips you."
    vic happy "MORNING! Sorry! Not sorry! Sorry!"
    "She skids to a stop twenty feet later and walks back, helmet under her arm."
    vic neutral "You okay? You did the thing where you freeze. Most people jump into the river."
    menu:
        "I'm fine. That was actually incredible.":
            $ ls_resolve(0)
            vic happy "Right?? Nobody ever says that. They say \"slow down.\" I'm Vic. I don't slow down."
        "Maybe watch the corners?":
            $ ls_resolve(1)
            vic neutral "I watch every corner. That's how I know where you were. ...Fair, though."
        "You could have killed me.":
            $ ls_resolve(2)
            vic angry "Could have. Didn't. That's the whole job."
            "She's back on the bike and gone before you can answer."
    return

# Rank 2: Derby
label vic_rank2:
    "Hollins Park Rink, Tuesday night. Women in helmets and kneepads slam into each other at full speed. Vic waves at you from the bench, not skating."
    vic neutral "Harbor Hellcats. I'm the jammer. I score the points. Or I used to. I'm \"taking it easy\" this month."
    menu:
        "Why are you taking it easy?":
            $ ls_resolve(0)
            vic neutral "...Crashed in April. Bike. Bad one. Broken wrist, concussion. I'm fine. Doctor says I'm fine."
            vic sad "I just haven't gotten back on skates. Don't tell the team I said that."
        "This looks terrifying. I love it.":
            $ ls_resolve(1)
            vic happy "It IS terrifying. Come back Saturday, there's a bout. Bring earplugs."
        "Isn't this a little violent?":
            $ ls_resolve(2)
            vic angry "It's a sport. Football's violent. Nobody asks football."
    return

# Rank 3: The Route
label vic_rank3:
    "Vic lets you ride along on her route. She's on her bike, you're on a rental, and you're losing badly."
    vic happy "Docks to downtown in twelve minutes. Downtown to the hospital in eight. I know every pothole in this city by name."
    "At a red light, she stops a lot more carefully than she used to. You notice her hands shaking on the bars."
    menu:
        "Hey. Your hands. You okay?":
            $ ls_resolve(0)
            vic neutral "...Yeah. No. Yeah. It's this intersection. This is where it happened."
            vic sad "I take it every day. I make myself. It doesn't get easier."
        "You're so fast. How do you do it?":
            $ ls_resolve(1)
            vic neutral "Don't think. Just go. Thinking's what gets you hurt."
        "Can we go slower? I'm dying back here.":
            $ ls_resolve(2)
            vic neutral "Slower's not really an option for me. Sorry."
    return

# Rank 4: The Fear
label vic_rank4:
    "The diner, late. Vic is stabbing a slice of pie with a fork and not eating it."
    vic neutral "Team asked me to jam at the September bout. Their first home game since my crash. Everyone's expecting me back."
    vic sad "I put my skates on last night. Alone. In my kitchen. I couldn't stand up. I'm the jammer. I'm the fearless one."
    menu:
        "Fearless people aren't people who don't get scared. They're people who get up anyway.":
            $ ls_resolve(0)
            vic neutral "...That's a poster. That's a cheesy poster in a gym."
            vic happy "It's also kind of true. Ugh. Okay. Okay, okay."
        "Then don't jam. Sit this one out.":
            $ ls_resolve(1)
            vic neutral "I could. I don't want to. That's the annoying part."
        "You were literally riding on one wheel when we met.":
            $ ls_resolve(2)
            vic angry "Yeah, because the bike I can handle. You don't get it."
    return

# Rank 5: Practice
label vic_rank5:
    "The rink, empty, midnight. Vic has a key. She's sitting on the bench, skates on, not moving."
    vic neutral "I want to get up. I just need. I don't know what I need."
    menu:
        "Put on rental skates. \"I've never done this. We'll fall together.\"":
            $ ls_resolve(0)
            "You fall immediately. She laughs so hard she stands up without noticing. Then she's skating circles around you, yelling instructions."
            vic happy "I'm UP! I didn't even think about it! You're the worst skater I've ever seen! I love it!"
        "Hold out your hands. \"I've got you.\"":
            $ ls_resolve(1)
            "She takes them. She stands. One lap, slow. Then she lets go."
        "\"Just do it. Rip the band-aid off.\"":
            $ ls_resolve(2)
            vic angry "Yeah. Thanks, coach. Super helpful."
        "💗 Hold out your hands. \"Just you and me out there. Nobody watching. Nobody but me.\"" if ls_show(3):
            $ ls_resolve(3)
            vic blush "That's... a lot of eye contact. Okay. Okay."
            "She takes your hands. Halfway around the rink she doesn't let go, even though she could."
    return

# Rank 6: The Bout
label vic_rank6:
    "September. The Hellcats' home bout. Vic jams in the second period. The crowd chants her name. She gets knocked down twice."
    "She gets up twice. On the third jam she scores fourteen points."
    vic happy "I fell! I fell and got up! Did you SEE that hit? That girl's built like a mailbox!"
    menu:
        "I saw. You got up. Every time.":
            $ ls_resolve(0)
            vic happy "Every time. Write that on the poster."
        "Fourteen points! That's a lot, right?":
            $ ls_resolve(1)
            vic neutral "It's a LOT. You have no idea how much that is. Learn derby. I'm making you."
        "You looked like you were going to get hurt again.":
            $ ls_resolve(2)
            vic sad "...Yeah. I could have. That's derby. Can you not right now?"
    return

# Rank 7: Her Brother
label vic_rank7:
    "Vic's quieter than usual. She's holding a letter."
    vic neutral "My little brother, Teo. He's nineteen. He wants to quit college and be a courier. Like me. Because I made it look cool."
    vic sad "I crashed. I could've died. And he wants this. Because of me. I have to talk him out of it. I'm the worst person to do it."
    menu:
        "You're the best person to do it. You'll tell him the truth.":
            $ ls_resolve(0)
            "She tells him everything. The crash, the hospital, the shaking at the intersection. He stays in school. He also asks her to teach him to skate."
            vic happy "He's going to be a terrible jammer. I'm going to love it."
        "Maybe he'd be good at it.":
            $ ls_resolve(1)
            vic neutral "Maybe. That's what scares me. He'd be good, and then he'd be me."
        "It's his life. Stay out of it.":
            $ ls_resolve(2)
            vic angry "He's my BROTHER. That's not staying out of it. That's leaving."
        "💗 You'll do it right. You do everything with your whole heart. That's what I like about you." if ls_show(3):
            $ ls_resolve(3)
            vic blush "My whole... you don't get to say \"what I like about you\" and then just stand there."
            "She talks to Teo that night. She calls you after. She talks for an hour, mostly about you, accidentally."
    return

# Rank 8: The Offer
label vic_rank8:
    "The courier company offered Vic a dispatcher job. Desk. Headset. Safe. More money."
    vic neutral "I'd never ride for work again. I'd tell other people where to ride. I'd sit."
    vic "Everyone thinks I should take it. My mom cried when I told her. Happy crying."
    menu:
        "What do YOU want? Not your mom. You.":
            $ ls_resolve(0)
            vic neutral "...I want to ride. But I want to ride because I want to. Not because I'm scared I'll stop being me if I don't."
            vic happy "Part-time. I'm going to ask for part-time. Dispatch three days. Ride two. Is that allowed? I'm going to make it allowed."
        "Take it. Safe is good.":
            $ ls_resolve(1)
            vic neutral "Safe is good. I know. I keep telling myself that. Safe is good."
        "You'd hate a desk job.":
            $ ls_resolve(2)
            vic sad "Everyone knows that about me. Nobody asks if I'd hate it less than the hospital."
    return

# Rank 9: The Intersection
label vic_rank9:
    "Vic stops her bike at the intersection where she crashed. She takes her helmet off."
    vic neutral "I came here every day for six months to prove I wasn't scared. Today I want to come here and just. Be scared. Out loud."
    vic sad "I was scared. I am scared. I'm going to ride anyway. That's it. That's the whole thing."
    menu:
        "Thank you for telling me. That was the bravest thing I've seen you do.":
            $ ls_resolve(0)
            vic happy "Braver than fourteen points? ...Yeah. Yeah, it was."
        "Do you want to ride through it together?":
            $ ls_resolve(1)
            vic neutral "Yeah. Slow. Then fast. Then slow again."
        "You don't have to keep coming here.":
            $ ls_resolve(2)
            vic neutral "I know. I want to. It's mine now. It's not the crash's."
        "💗 Vic, be scared with me. I'll be right here. I want to be right here. With you." if ls_show("confess"):
            $ ls_resolve("confess")
            vic surprised "With... you mean. Like. With with."
            vic blush "Ugh. Yes. Obviously yes. I've been riding past your place on purpose for two months. I'm not subtle."
            vic happy "C'mere. Helmet off. Okay. Yeah."
    return

# Rank 10: Full Speed
label vic_rank10:
    "The last bout of the season. Vic jams the final period. She's knocked down. She gets up. She scores the winning points with two seconds left."
    "The team carries her around the rink on their shoulders. She's shouting at them to put her down. She doesn't mean it."
    vic happy "Did you see?! I fell! Three times! I got up three times!"
    menu:
        "Every time. I counted.":
            $ ls_resolve(0)
            vic happy "Of course you counted. Okay. Next season, you're on the team. Learn to skate."
        "You're the fastest person in this city.":
            $ ls_resolve(1)
            vic happy "I'm the fastest person in this city who falls down. That's better. That's the best one."
        "Put her down, she's going to fall again!":
            $ ls_resolve(2)
            vic happy "LET me fall! I'll get UP!"
    return

# Hangout, from Rank 1
label vic_hangout1:
    vic neutral "I know a shortcut from the diner to the docks that goes through a parking garage, a hotel lobby and a bakery. Legally? Mostly."
    return

# Hangout, from Rank 1
label vic_hangout2:
    "Vic teaches you to pop a wheelie. You don't. She does four in a row, showing off, and nearly hits a pigeon."
    return

# Hangout, from Rank 1
label vic_hangout3:
    vic neutral "My derby name is Vic Torious. Yes, I know. I picked it when I was twenty. I'm not changing it. It's iconic."
    return

# Hangout, from Rank 4
label vic_hangout4:
    vic happy "Skated three laps today without thinking. My body just went. I didn't even notice until I stopped."
    return

# Hangout, from Rank 4
label vic_hangout5:
    "You split a pie at the diner at 2 a.m. She eats the crust first. She says it's the best part. She's wrong."
    return

# Hangout, from Rank 7
label vic_hangout6:
    vic neutral "Teo came to practice. He fell nine times. He got up nine times. He's a Castellano."
    return

# Hangout, from Rank 7
label vic_hangout7:
    vic blush "I used to ride fast so I didn't have to think. Now I ride fast so I can get back here quicker. That's different. That's you."
    return

# Moment: The Hellcats' home bout (2029-09-15, evening)
label vic_moment_vic_bout:
    "Hollins Park Rink is packed and screaming. Vic laces up on the bench. She sees you in the bleachers and taps her helmet twice."
    vic happy "You came! Okay. I'm scared out of my mind. I'm going anyway. Watch me."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: Full Speed
label vic_rank10_romance:
    $ ls_cg('vic-rank10')
    "The last bout of the season. Vic scores the winning points with two seconds left."
    "The team lifts her onto their shoulders. She points into the crowd. At you. Then she makes them carry her over to the rail."
    vic blush "C'mere. I'm not getting down. You come up here."
    menu:
        "Climb up. Kiss her in front of the whole rink.":
            $ ls_resolve(0)
            "The Hellcats lose their minds. Somebody throws a kneepad. Vic is laughing into your mouth."
        "I love you. Even when you scare me.":
            $ ls_resolve(1)
            vic blush "I love you. Especially when you're scared. You're scared and you still stay. That's derby."
        "Your team is going to drop you.":
            $ ls_resolve(2)
            vic happy "Then I'll fall. And you'll help me up. That's how it works now."
    return

# After the confession, if you flirted at least twice before
label vic_confess_warm:
    vic blush "You held my hands at the rink and didn't let go. And you said what you like about me. Out loud. I'm loud, but you were louder."
    return

# Confessing from the phone, after Rank 9
label vic_confess_phone:
    "The intersection. Vic is standing next to her bike with her helmet off."
    vic neutral "You said you'd come. You came. What did you want to say?"
    mc "Vic, be scared with me. I'll be right here. I want to be right here. With you."
    vic surprised "With... you mean. Like. With with."
    vic blush "Ugh. Yes. Obviously yes. I've been riding past your place on purpose for two months. I'm not subtle."
    return

# Milestone: the first date
label vic_first:
    vic blush "That was a date. I didn't leave early. I always leave early. I didn't want to."
    return

# Milestone: the first kiss
label vic_kiss:
    "The empty rink after practice. You're both on the floor, too tired to get up."
    vic blush "I've been thinking about this since the first lap. The one where you fell on me."
    $ ls_cg('vic-kiss')
    "She doesn't wait for an answer. She never waits for anything."
    return

# Milestone: a night together (fades to black)
label vic_night:
    vic blush "So, I could ride home. Or. I could not. I'm leaning not. I'm leaning really hard toward not."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('vic-morning')
    "Morning. She's gone, of course. Then there's a knock: she's back with two coffees, out of breath. \"Rode to the good place,\" she says. \"Twelve minutes.\""
    return

# Caught: they found out about [other_name]
label vic_jealous:
    vic angry "I saw you with [other_name]. I'm a courier. I see the whole city."
    vic sad "I don't do halfway. Not on the bike. Not on the track. Not with you."
    return

# They end it
label vic_breakup:
    vic sad "I need to ride for a while. Alone. Fast. Don't follow me. I'll be okay. I'm always okay."
    return

# You end it
label vic_dumped:
    vic sad "Oh."
    vic "Yeah. Okay. I'm. I'm going to go. Fast. Don't watch."
    return

# Before a secret date
label vic_secret:
    vic neutral "Hang on. Aren't you with someone? I don't sneak. I go through the front door at full speed."
    return

# A date spot Vic loves
label vic_date_love:
    vic happy "THIS. This is the best. I'm not leaving. You can't make me. You don't want to make me."
    return

# A date spot Vic hates
label vic_date_hate:
    vic sad "I'm sitting very still. I'm being very good. My leg's bouncing. Can we go for a walk after? A fast walk?"
    return

# Vic's lines on the skating date
label vic_date_skating:
    vic happy "Ice skating. Easy. It's just derby without the hitting. ...I'm going to hit you a little. Affectionately."
    return

# Vic's lines on the nightmarket date
label vic_date_nightmarket:
    vic neutral "I deliver to half these stalls. Free samples. Free everything. They love me. They're scared of me. Both."
    return

# Vic's lines on the bonfire date
label vic_date_bonfire:
    vic neutral "The team does bonfires after we win. We usually lose. This is better anyway."
    return

# Vic's lines on any other date
label vic_date_generic1:
    vic neutral "I locked up my bike. For a whole date. That's how serious I am."
    return

# Vic's lines on any other date
label vic_date_generic2:
    vic blush "I wore a skirt. Don't say anything. I can still do a wheelie in it. I checked."
    return
