# Nia Okafor: The Scholar.
# Converted from the HTML version (the converter, tools/to_renpy.js, is in git history). This file is the source now.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Each label leaves the stage as it found it. Options call ls_resolve(...) the moment they're picked;
# the number is the option's position in the person's data file (game/lifesim/data/people/), so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: The Window Table
label nia_rank1:
    "The only free seat in the library is across from a woman behind a fortress of books."
    nia neutral "That seat is taken."
    "It is very clearly not taken."
    nia "...By my books. They need space. They're emotionally fragile."
    menu:
        "I'll be quiet. Mostly. I can't promise about my stomach.":
            $ ls_resolve(0)
            nia happy "...Fine. Nia. If you chew loudly, I'll know."
        "Sorry, I'll find somewhere else.":
            $ ls_resolve(1)
            nia neutral "...You can sit. I was being dramatic. Nia."
        "It's a public library.":
            $ ls_resolve(2)
            nia sad "Yes. Thank you. I'd heard."
            "She doesn't look up again."
    return

# Rank 2: Okafor
label nia_rank2:
    "Nia's phone buzzes. \"DAD\" fills the screen. She declines it."
    nia neutral "You're in 4B, right? Okafor Properties? Yeah. That's him. I'm the landlord's daughter."
    nia "Before you ask: no, I can't get you a discount."
    menu:
        "Does he know you're this scary?":
            $ ls_resolve(0)
            nia happy "Where do you think I learned it?"
            "It's the first time you've seen her laugh."
        "I wasn't going to ask.":
            $ ls_resolve(1)
            nia neutral "Everyone asks. Okay. Point to you."
        "Not even a small one?":
            $ ls_resolve(2)
            nia sad "And there it is."
    return

# Rank 3: Heat Islands
label nia_rank3:
    nia neutral "You actually want to know what I study? People usually ask to be polite."
    nia "Some blocks in this city are ten degrees hotter than others. No trees, more asphalt. Guess which blocks are poorer."
    nia "People die in heat waves because of where a city planner put a parking lot in 1962."
    menu:
        "So the fix is trees? Who decides where they go?":
            $ ls_resolve(0)
            nia happy "THAT is the right question. Nobody asks that. Okay, sit down, this is going to take an hour."
        "That's really important work.":
            $ ls_resolve(1)
            nia neutral "Thanks. It's also really slow work."
        "Huh. Wild. Anyway, want to get food?":
            $ ls_resolve(2)
            nia sad "Sure. ...Polite question, then. Got it."
    return

# Rank 4: Fine
label nia_rank4:
    "Nia has been on the same page for an hour. She's highlighted the entire thing."
    nia neutral "I'm fine. Don't look at me like that. I'm fine."
    menu:
        "You're not fine. You've highlighted the whole page. Close the laptop.":
            $ ls_resolve(0)
            nia happy "...Rude. Accurate. Okay."
            "She closes it. You walk. She talks for an hour about everything except her thesis."
        "You've got this! You're so smart.":
            $ ls_resolve(1)
            nia neutral "Being smart isn't the problem. But thanks."
        "Okay, if you say so.":
            $ ls_resolve(2)
            nia sad "...Right. Yeah."
    return

# Rank 5: The Other Version
label nia_rank5:
    nia neutral "My dad wanted me to be a doctor. Real doctor. \"A doctor of trees is not a doctor, Nia.\""
    nia "Sometimes I think about quitting. Getting a job with the parks department. Actually planting the trees instead of writing about them."
    menu:
        "Are you quitting the PhD, or quitting your dad's version of it?":
            $ ls_resolve(0)
            nia happy "...Okay. That's annoying. That's a really annoying question."
            nia "I need to think about it. Don't look smug."
        "Do whatever makes you happy.":
            $ ls_resolve(1)
            nia neutral "If I knew what that was, I wouldn't be here."
        "You're so close, though. Don't quit now.":
            $ ls_resolve(2)
            nia sad "Wow. You sound exactly like him."
        "💗 For the record, I like this version of you. The one who plants trees." if ls_show(3):
            $ ls_resolve(3)
            nia blush "That's... not a footnote. That's a whole thesis statement."
            nia neutral "Noted. Shut up. Noted."
    return

# Rank 6: Red Ink
label nia_rank6:
    "Nia slaps a printout on the table. Every page is covered in red ink."
    nia neutral "My advisor says chapter three \"lacks a clear argument.\" Four months of work. I'm going to the parks department. I'm done."
    menu:
        "So prove him wrong. Chapter three. Tonight. I'll bring food.":
            $ ls_resolve(0)
            nia happy "...Tonight?"
            nia "Fine. But you're bringing the good dumplings, not the sad ones."
        "That's awful. I'm sorry.":
            $ ls_resolve(1)
            nia neutral "Yeah. It is."
        "Maybe the parks job is the right call.":
            $ ls_resolve(2)
            nia sad "I didn't mean it. You were supposed to know I didn't mean it."
    return

# Rank 7: Chapter Three
label nia_rank7:
    nia neutral "Read it. All of it. Tell me what's wrong with it. If you tell me it's good I'll know you didn't read it."
    "You read it twice. It's smart. It's also three different arguments wearing a trench coat."
    menu:
        "You're making three arguments. The strongest is the one in the footnote on page 12.":
            $ ls_resolve(0)
            nia happy "..."
            nia "Oh no. Oh, you're right. It's the footnote. It was always the footnote."
        "It's a bit long, maybe?":
            $ ls_resolve(1)
            nia neutral "Everything's a bit long. That's academia. What else?"
        "Honestly, I think it's great.":
            $ ls_resolve(2)
            nia sad "You didn't read it."
        "💗 The footnote on page 12. Also, you look good when you're furious at your own chapter." if ls_show(3):
            $ ls_resolve(3)
            nia surprised "...It's the footnote. Oh no. And also: what?"
            nia blush "Focus. One crisis at a time."
    return

# Rank 8: The Sensors
label nia_rank8:
    "Nia takes you to a block in Dellwood. Small white boxes are strapped to the lampposts."
    nia neutral "My sensors. Two years of data. Every one of these streets, every hour."
    nia "What if it's not enough? What if I'm just a person who was good at school and that's all there is?"
    "For once, she doesn't look like she wants to be argued with."
    menu:
        "You're the smartest person I know. And you're exhausted. Both things are true.":
            $ ls_resolve(0)
            nia happy "...Okay. Okay. I needed someone to say the second part out loud."
        "Two years of data is a lot of data.":
            $ ls_resolve(1)
            nia neutral "It is. Thanks. That helps a little."
        "Then work harder. Prove it.":
            $ ls_resolve(2)
            nia sad "Not now. I can't do challenge mode right now."
    return

# Rank 9: The Mock Defense
label nia_rank9:
    nia neutral "Defense is in three weeks. I need you to grill me. Like a committee. No mercy."
    "She stands at the whiteboard. You have her draft and a highlighter."
    menu:
        "\"Your data is from one summer. How do you know it isn't just a weird year?\"":
            $ ls_resolve(0)
            nia happy "...Oh, that's mean. That's exactly what Dr. Hale will ask."
            "She answers it. Then answers it better. By midnight she's unshakable."
        "\"What inspired you to study this?\"":
            $ ls_resolve(1)
            nia neutral "That's a softball. Committees don't throw softballs. Again."
        "\"You'll be great, you don't need practice.\"":
            $ ls_resolve(2)
            nia sad "I asked you for one thing."
        "💗 One more question for the committee: can I take you out after the defense? As a date." if ls_show("confess"):
            $ ls_resolve("confess")
            nia surprised "...That is not a committee question."
            nia happy "That is a hypothesis. And I've been collecting data on it since the library."
            nia blush "The data says yes. Strongly. Statistically significant. Stop smiling."
    return

# Rank 10: Dr. Okafor
label nia_rank10:
    "The door opens. Nia walks out of the defense room and just stands there."
    nia neutral "They said \"Congratulations, Dr. Okafor.\""
    "Mr. Okafor, your landlord, is in the hallway with flowers. He's crying harder than she is."
    "Mr. Okafor" "A doctor! Of trees! My daughter!"
    nia "The acknowledgments page has your name on it, by the way. Second paragraph. Right after \"the footnote on page 12.\""
    menu:
        "Congratulations, Dr. Okafor.":
            $ ls_resolve(0)
            nia happy "Say it again. No, actually, don't. I'll get insufferable."
        "I'm so proud of you.":
            $ ls_resolve(1)
            nia happy "I know. ...Me too. That's new."
        "Does this mean you'll finally sleep?":
            $ ls_resolve(2)
            nia happy "For a week. Then the parks department starts. I took the job. And kept the degree."
    return

# Hangout, from Rank 1
label nia_hangout1:
    nia neutral "Did you know asphalt can hit 140 degrees in July? That's my whole personality now. Sorry."
    return

# Hangout, from Rank 1
label nia_hangout2:
    "You study side by side in silence. Every so often Nia sighs at her laptop like it betrayed her personally."
    return

# Hangout, from Rank 1
label nia_hangout3:
    nia neutral "My dad asks every week if you're paying rent on time. I tell him you're \"fine.\" That's high praise from me."
    return

# Hangout, from Rank 4
label nia_hangout4:
    nia neutral "Ask me a hard question about my research. Go. No, harder."
    return

# Hangout, from Rank 4
label nia_hangout5:
    "She falls asleep on her notes. You move her coffee so she doesn't knock it over. She pretends she didn't notice."
    return

# Hangout, from Rank 7
label nia_hangout6:
    nia neutral "I wrote four pages today. Four good pages. I don't know who I am anymore."
    return

# Hangout, from Rank 7
label nia_hangout7:
    "She reads you a paragraph and watches your face the whole time. When you nod, she exhales."
    return

# Moment: Nia's conference talk (2029-10-18, afternoon)
label nia_moment_nia_talk:
    "Twenty minutes, sixty slides, one laser pointer she keeps accidentally aiming at the ceiling."
    "The question session runs over. Someone from the city planning office asks for her email."
    nia neutral "You came. You sat through sixty slides. That's basically a blood oath."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: Dr. Okafor
label nia_rank10_romance:
    $ ls_cg('nia-rank10')
    "The door opens. Nia walks out of the defense room and just stands there."
    nia neutral "They said \"Congratulations, Dr. Okafor.\""
    "Mr. Okafor is in the hallway with flowers. He's crying harder than she is. Then he hands half the flowers to you."
    "Mr. Okafor" "For you also. She says you are the reason for page 12. I do not know what is on page 12, but thank you."
    nia blush "The acknowledgments, second paragraph. It doesn't say \"a friend.\" It says your name. And then it says \"who I love,\" which my committee found very unprofessional."
    menu:
        "I love you, Dr. Okafor.":
            $ ls_resolve(0)
            nia happy "Say it again. No, actually, do. I've earned it."
        "I'm so proud of you.":
            $ ls_resolve(1)
            nia happy "I know. ...Me too. Kiss me before my dad starts crying again."
        "Your dad likes me.":
            $ ls_resolve(2)
            nia happy "He's been dropping hints about a wedding since October. Ignore him. ...For now."
    return

# After the confession, if you flirted at least twice before
label nia_confess_warm:
    nia happy "Also, you flirt like a peer reviewer. Annoyingly well-cited. I noticed every time."
    return

# Confessing from the phone, after Rank 9
label nia_confess_phone:
    "The library, closing time. Nia is pretending to read the same page for the third time."
    nia blush "You're staring. You have a question face. Ask it."
    mc "One more question for the committee: can I take you out after the defense? As a date."
    nia surprised "...That is not a committee question."
    nia blush "That is a hypothesis. And I've been collecting data on it since the library."
    nia "The data says yes. Strongly. Statistically significant. Stop smiling."
    return

# Milestone: the first date
label nia_first:
    nia blush "Preliminary findings: that was a very good date. More research is needed."
    return

# Milestone: the first kiss
label nia_kiss:
    "Outside the library, under the one streetlight that works."
    nia blush "I have a theory. I'd like to test it."
    "She kisses you, then pulls back, considering."
    $ ls_cg('nia-kiss')
    nia "Theory confirmed. Repeat the experiment."
    return

# Milestone: a night together (fades to black)
label nia_night:
    nia blush "My dad's at his cousin's in Jersey until Sunday. I'm just. Stating a fact. A relevant fact."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('nia-morning')
    "You wake up to her already working, laptop on her knees, wearing your shirt. She doesn't look up. She does hold your hand."
    return

# Caught: they found out about [other_name]
label nia_jealous:
    nia angry "Observation: you were with [other_name]. Observation: you didn't mention it."
    nia "I build models for a living. I know what pattern this looks like. I would very much like to be wrong."
    nia sad "Am I wrong?"
    return

# They end it
label nia_breakup:
    nia sad "I've run this every way I can. The result doesn't change."
    nia "I can't finish a dissertation and also wonder where you are every night. One of them has to go."
    nia "It's not going to be the dissertation. I'm sorry."
    return

# You end it
label nia_dumped:
    nia sad "Right. Okay."
    nia "That's... a clean result, at least. I hate a messy result."
    "She gathers her books very carefully, one at a time, and doesn't look at you."
    return

# Before a secret date
label nia_secret:
    nia neutral "Hypothetically. If someone were already seeing someone. What would this be?"
    return

# A date spot Nia loves
label nia_date_love:
    nia happy "Okay. This one goes in the acknowledgments too."
    return

# A date spot Nia hates
label nia_date_hate:
    nia sad "For the record, ice is just water being rude. Next time, a library."
    return

# Nia's lines on the museum_night date
label nia_date_museum_night:
    nia neutral "I've been here forty times. I've never been here with someone who reads the plaques."
    return

# Nia's lines on the riverwalk date
label nia_date_riverwalk:
    nia neutral "Those are London planes. Very tolerant of pollution. Like me, with you."
    return

# Nia's lines on the nightmarket date
label nia_date_nightmarket:
    nia happy "Golden Fold, but outside. My two favorite things: dumplings and not being in the lab."
    return

# Nia's lines on any other date
label nia_date_generic1:
    nia neutral "I closed my laptop for this. Physically closed it. You should feel honored."
    return

# Nia's lines on any other date
label nia_date_generic2:
    nia blush "I made a list of things to talk about. Then I lost the list. So you're getting the real me."
    return
