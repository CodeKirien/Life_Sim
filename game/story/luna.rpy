# Luna Reyes: The Lifeguard.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Options call ls_resolve(...) the moment they're picked; the number is the option's position in
# game/lifesim/data/people/luna.py, so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: Backflip
label luna_rank1:
    "Gull Point Beach, Saturday morning. The lifeguard tower has a girl with long wavy hair and a whistle around her neck."
    "She does a perfect backflip off the tower into the sand. A seagull screams. She apologizes to it."
    luna happy "Sorry! Sorry, buddy! ...Oh! Hi! You saw that! Was it good? It felt good."
    menu:
        "It was perfect. The seagull's just jealous.":
            $ ls_resolve(0)
            luna happy "HA! He IS jealous! He can't do backflips! I'm Luna! I'm on duty! I'm allowed to do one backflip per shift!"
        "Shouldn't you be watching the water?":
            $ ls_resolve(1)
            luna neutral "I am! Look, nobody's in yet. It's 7 a.m. I'm watching very hard."
        "That seemed kind of dangerous.":
            $ ls_resolve(2)
            luna sad "Oh. Yeah. I guess. I'm a lifeguard, though. I'm trained. ...Okay. No more backflips."
    return

# Rank 2: The Pool
label luna_rank2:
    "Dellwood Pool, Monday. Luna's teaching a class of five-year-olds to put their faces in the water. One of them is crying. She's in the water with him, holding his hands."
    luna neutral "It's okay, Mateo. Bubbles first. Just bubbles. Watch me. Blub blub blub."
    "Mateo does bubbles. Then he puts his whole face in. Luna cheers so loudly the lifeguard on the other side jumps."
    menu:
        "You're incredible with them.":
            $ ls_resolve(0)
            luna happy "I have three at home! Siblings! Practice! Mateo's going to be an Olympian. I've decided."
        "Do you ever get tired of all the screaming?":
            $ ls_resolve(1)
            luna neutral "The screaming's the fun part! The quiet ones worry me. Quiet means scared."
        "I'd lose my mind teaching little kids.":
            $ ls_resolve(2)
            luna neutral "Ha. Yeah. Everyone says that. It's okay, it's not for everyone."
    return

# Rank 3: Three Kids
label luna_rank3:
    "Luna invites you over for dinner. It's a tiny apartment with three kids, one dog, and a lot of noise. Her mom's at work. She's always at work, nights."
    luna neutral "Sofia's fifteen, Diego's eleven, Pepa's seven. I make dinner. I do homework. I teach swimming. I take night classes. I'm fine!"
    "Pepa spills juice on you. Luna has a towel in her hand before it hits the floor."
    menu:
        "\"You're doing a lot. When do you get a break?\"":
            $ ls_resolve(0)
            luna surprised "A break? Um. I... sleep? Is that a break? That's a break."
            luna sad "...I haven't had a day off in like two years. I didn't notice until you said it."
        "Help with dishes without being asked.":
            $ ls_resolve(1)
            luna happy "Oh my gosh, a guest who does dishes. Sofia, look. Take notes."
        "\"Wow, how do you have time for anything else?\"":
            $ ls_resolve(2)
            luna neutral "I don't! It's fine! I don't need anything else!"
    return

# Rank 4: Night Class
label luna_rank4:
    "Harbor Community College. Luna's in the back of a biology night class, falling asleep on her textbook."
    luna neutral "Marine bio. I want to transfer to the university. Study sea turtles. That's the dream. It's a dumb dream. It's a big dream."
    luna sad "But I can only take one class a semester. At this rate I'll graduate when Pepa does."
    menu:
        "It's not dumb. Tell me about the turtles.":
            $ ls_resolve(0)
            luna happy "Okay. OKAY. So leatherbacks dive deeper than whales. Like four thousand feet. And they come back to the SAME beach they were born on. Every time. To lay eggs. Isn't that—"
            "She talks until the janitor turns off the lights."
        "One class at a time is still progress.":
            $ ls_resolve(1)
            luna neutral "That's true. That's what I tell myself. Slow progress."
        "Is it really worth it at this pace?":
            $ ls_resolve(2)
            luna sad "...I don't know. I hope so. I really hope so."
    return

# Rank 5: The Rescue
label luna_rank5:
    "Gull Point. A swimmer goes under, past the rocks. Luna's in the water before her whistle hits the sand."
    "She brings him in. He's okay. Coughing, scared, okay. The crowd claps."
    "Twenty minutes later, you find her behind the tower, shaking."
    luna sad "I've done that a hundred times. A hundred. Why am I shaking now?"
    menu:
        "Sit down with her. \"Because you care. That's why you're good at it.\"":
            $ ls_resolve(0)
            luna neutral "...Because I care. Yeah. Okay."
            "She leans on your shoulder for a minute. Then she's back up in the tower, whistle ready."
        "Bring her water. Don't say anything.":
            $ ls_resolve(1)
            "She drinks it all. She nods at you. That's enough for now."
        "\"He's fine. You can relax.\"":
            $ ls_resolve(2)
            luna sad "I know he's fine. That's not. Never mind."
        "💗 Hold her hands until they stop shaking. \"I've got you. For once, I've got you.\"" if ls_show(3):
            $ ls_resolve(3)
            luna blush "For once. Ha. Yeah. Nobody's ever... yeah."
            "Her hands stop shaking. She doesn't let go for a long time after that."
    return

# Rank 6: The Brochure
label luna_rank6:
    "Luna's holding a brochure. A summer research program on a boat off the coast. Sea turtle tagging. Ten weeks. Paid. Credits toward a degree."
    luna neutral "My professor gave it to me. She said I'd be perfect. She said she'd write a letter."
    luna sad "Ten weeks. Who makes dinner? Who takes Pepa to camp? I can't. I'm going to throw it away. I'm going to throw it away in a minute."
    menu:
        "Don't throw it away. Not yet. Let's figure it out first.":
            $ ls_resolve(0)
            luna surprised "Figure it out? Like... it's possible?"
            luna happy "Okay. Not throwing it away. Putting it on the fridge. Where I have to look at it."
        "Ask your mom. Maybe she can switch shifts.":
            $ ls_resolve(1)
            luna neutral "Maybe. She's working so hard already. I hate asking."
        "Your family needs you. That's more important.":
            $ ls_resolve(2)
            luna sad "Yeah. That's what I keep thinking. Thanks."
    return

# Rank 7: Sofia
label luna_rank7:
    "Luna's sister Sofia corners you in the kitchen while Luna's putting Pepa to bed."
    "\"She's going to say no to the boat. Because of us. Help me make her go. I can cook. I'm fifteen, not five. Nobody ever lets me do anything.\""
    menu:
        "\"Let's show her. You make dinner tomorrow. I'll help.\"":
            $ ls_resolve(0)
            "Sofia makes arroz con pollo for six. It's slightly burned. Luna eats two plates and cries. Diego says it's \"better than Luna's.\" Luna throws a napkin at him."
            luna happy "She can cook. She can COOK. When did that happen? When did she grow up?"
        "\"You should tell Luna that yourself.\"":
            $ ls_resolve(1)
            "Sofia does. Luna listens. Then she says, \"I'll think about it,\" which in Luna is almost a yes."
        "\"I don't want to get in the middle of family stuff.\"":
            $ ls_resolve(2)
            "Sofia rolls her eyes and goes back to her room. Nobody brings it up again."
        "💗 \"She deserves this. And I'll help. I'll be here as much as you need. For her.\"" if ls_show(3):
            $ ls_resolve(3)
            "Sofia gives you a long look. \"You like her,\" she says. \"Like LIKE her.\" Then she grins. \"Good. Somebody should.\""
            "From the hallway, Luna drops a laundry basket. She heard."
            luna blush "I didn't hear anything. I'm doing laundry. Very loudly. Bye."
    return

# Rank 8: The Plan
label luna_rank8:
    "Luna's kitchen table. A huge sheet of paper. A schedule for ten weeks. Sofia cooks Mondays and Wednesdays. Their aunt takes Pepa to camp. Diego walks the dog. Their mom switched to day shifts for July."
    luna surprised "It works. On paper. It actually works."
    luna neutral "I applied. Yesterday. I didn't tell anyone. Except you. Now."
    menu:
        "You asked for help. That's huge, Luna.":
            $ ls_resolve(0)
            luna happy "I asked for help! I did! Everybody said yes! Why didn't I ever ask before?"
        "Now you just have to get in.":
            $ ls_resolve(1)
            luna neutral "Oh no. Right. That part. I'm going to check my email every four seconds."
        "What if something goes wrong while you're gone?":
            $ ls_resolve(2)
            luna sad "...I've been trying not to think about that. Now I'm thinking about it."
    return

# Rank 9: The Letter
label luna_rank9:
    "Luna's sitting on the lifeguard tower at sunset, holding her phone in both hands."
    luna neutral "The email came. I haven't opened it. If it's a no, I'm fine. I'll be fine. If it's a yes... I don't know how to be someone who gets a yes."
    menu:
        "Open it together. Whatever it says.":
            $ ls_resolve(0)
            "She opens it. She reads it. She reads it again. Then she does a backflip off the tower."
            luna happy "YES! YES! I'M GOING ON A BOAT! WITH TURTLES!"
        "You've earned a yes. Open it.":
            $ ls_resolve(1)
            "She opens it. It's a yes. She just stares at it for a long time, very quietly, and then smiles."
        "Maybe wait until tomorrow?":
            $ ls_resolve(2)
            luna neutral "Tomorrow? I'll explode. I'll open it. ...It's a yes. Oh."
        "💗 Luna, whatever it says, I want to be the one waiting on the beach when you come back. Every time." if ls_show("confess"):
            $ ls_resolve("confess")
            luna surprised "Waiting... like. Like a turtle. Coming back to the same beach. You mean..."
            luna blush "Oh my gosh. Yes. YES. I've liked you since the seagull. Since the BACKFLIP."
            "She opens the email with you holding her hand. It's a yes. She screams. You scream. The seagull screams."
    return

# Rank 10: The Same Beach
label luna_rank10:
    "End of summer. The research boat pulls into the harbor. Luna's on the deck, sunburned, salt in her hair, waving both arms."
    "Her whole family's on the dock. Sofia, Diego, Pepa with a sign that says WELCOME BACK TURTLE LADY. Her mom, on her day off."
    "Luna hugs all of them at once. Then she finds you."
    luna happy "Forty-one turtles! I tagged forty-one turtles! And everybody's okay! Sofia only burned dinner twice!"
    menu:
        "Like the leatherbacks. You came back to the same beach.":
            $ ls_resolve(0)
            luna happy "I came back to the same beach! You remembered! You remembered the turtle thing!"
        "Tell me about every single turtle.":
            $ ls_resolve(1)
            luna happy "Okay. Number one. Her name was Gloria. She bit me. I loved her."
        "Your family's so proud of you.":
            $ ls_resolve(2)
            luna neutral "My mom cried. My mom doesn't cry. She cried at a boat. I'm going to remember that forever."
    return

# Hangout, from Rank 1
label luna_hangout1:
    luna happy "Race you to the buoy! Loser buys churros! I'm going to win! I'm a professional! Give yourself a head start!"
    return

# Hangout, from Rank 1
label luna_hangout2:
    "Luna teaches you the dead man's float. You sink. She laughs so hard she sinks too. You both come up spluttering."
    return

# Hangout, from Rank 1
label luna_hangout3:
    luna neutral "Every morning before my shift I check the tide pools. Little crabs. Anemones. It's like a city. A tiny wet city."
    return

# Hangout, from Rank 4
label luna_hangout4:
    luna happy "Got an A on my biology quiz! Ninety-eight! The two points were spelling. Spelling's not science!"
    return

# Hangout, from Rank 4
label luna_hangout5:
    "You help her cook dinner for the kids. Pepa calls you \"Luna's friend\" with very heavy air quotes. She's seven. Where did she learn air quotes."
    return

# Hangout, from Rank 7
label luna_hangout6:
    luna neutral "I took a whole Saturday off. My first one in two years. I went to the beach. As a customer. It was weird. I kept counting swimmers."
    return

# Hangout, from Rank 7
label luna_hangout7:
    luna blush "I take care of everybody. You're the first person who takes care of me back. I didn't know how nice that was."
    return

# Moment: The Gull Point beach cleanup (2029-09-15, morning)
label luna_moment_luna_cleanup:
    "Gull Point, early. Forty volunteers with gloves and bags. Luna's organized the whole thing. She has a clipboard. She's never been happier."
    luna happy "You came!! Here's a bag! Here's gloves! Every bottle cap you pick up is one a turtle doesn't eat! Go! Go go go!"
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: The Same Beach
label luna_rank10_romance:
    $ ls_cg('luna-rank10')
    "End of summer. The research boat pulls into the harbor. Luna's on the deck, sunburned and waving both arms."
    "She hugs her whole family at once. Then she runs down the dock, straight past them, and jumps into your arms."
    luna blush "Same beach. Every time. I came back to the same beach. I thought about you every night on that boat."
    menu:
        "I love you. Welcome home.":
            $ ls_resolve(0)
            luna blush "I love you! I love you so much! I've been saying it to the turtles for ten weeks! Now I get to say it to you!"
        "You smell like a fish.":
            $ ls_resolve(1)
            luna happy "I smell like SCIENCE. Kiss me anyway."
        "Your siblings are watching.":
            $ ls_resolve(2)
            luna happy "Let them! Pepa's making a face! Sofia's filming! Diego's pretending to throw up! It's perfect!"
    return

# After the confession, if you flirted at least twice before
label luna_confess_warm:
    luna blush "You held my hands after the rescue. And Sofia told me what you said in the kitchen. I take care of people for a living. I know when someone's taking care of me."
    return

# Confessing from the phone, after Rank 9
label luna_confess_phone:
    "The lifeguard tower at sunset. Luna's holding her phone, the unopened email on the screen."
    luna neutral "You came! You said you wanted to tell me something before I open it. Okay. I'm ready. Kind of."
    mc "Luna, whatever it says, I want to be the one waiting on the beach when you come back. Every time."
    luna surprised "Waiting... like. Like a turtle. Coming back to the same beach. You mean..."
    luna blush "Oh my gosh. Yes. YES. I've liked you since the seagull. Since the BACKFLIP."
    return

# Milestone: the first date
label luna_first:
    luna blush "First date! My aunt has the kids! I'm free! I'm FREE and I'm with you! Best night ever!"
    return

# Milestone: the first kiss
label luna_kiss:
    "Gull Point, after her shift. The tower's empty. The sun's going down. She's teaching you to whistle with your fingers. You can't."
    luna blush "You're terrible at this. You're so terrible. Come here."
    $ ls_cg('luna-kiss')
    "She tastes like salt and sunscreen. The seagull watches. This time, it doesn't scream."
    return

# Milestone: a night together (fades to black)
label luna_night:
    luna blush "The kids are at my aunt's. All night. All three. I've never had the apartment to myself. I don't want it to myself. I want it with you."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('luna-morning')
    "Morning. Luna sleeps until nine. She wakes up panicking, then remembers there's nobody to get ready for school. She laughs and falls back asleep."
    return

# Caught: they found out about [other_name]
label luna_jealous:
    luna sad "I saw you with [other_name]. I wasn't looking. I'm a lifeguard. I see everything on the beach."
    luna angry "I give everybody everything. I thought, just once, somebody was giving it back."
    return

# They end it
label luna_breakup:
    luna sad "I think I need to look after me for a while. I'm bad at it. I'm going to try. I'm sorry. I'm so sorry."
    return

# You end it
label luna_dumped:
    luna sad "Oh. Oh, okay."
    luna "That's okay! It's okay! I'm going to go swim. Really far. And then come back. I always come back."
    return

# Before a secret date
label luna_secret:
    luna neutral "Wait, aren't you with someone? I'm a lifeguard. I don't let people drown. Not even in this."
    return

# A date spot Luna loves
label luna_date_love:
    luna happy "THIS IS THE BEST! I love it! I love it so much! I'm going to bring the kids here! No! This is ours! Just ours!"
    return

# A date spot Luna hates
label luna_date_hate:
    luna sad "It's very small and very dark and very old. Can we go outside after? Where there's sky?"
    return

# Luna's lines on the bonfire date
label luna_date_bonfire:
    luna happy "My beach! At night! With a fire! I never get to stay after dark. I'm always rushing home. Not tonight."
    return

# Luna's lines on the riverwalk date
label luna_date_riverwalk:
    luna neutral "River water goes to the sea. Every drop. Eventually. Even the ones under the bridge. I love thinking about that."
    return

# Luna's lines on the stargaze date
label luna_date_stargaze:
    luna happy "There's the moon! That's me! Luna! It's named after me! It wasn't. But it should've been."
    return

# Luna's lines on any other date
label luna_date_generic1:
    luna neutral "I left my phone on loud in case the kids call. Sorry. It won't ring. It might ring. It won't ring."
    return

# Luna's lines on any other date
label luna_date_generic2:
    luna blush "I wore the pink shirt! It's my favorite! It's the only one without sunscreen stains!"
    return
