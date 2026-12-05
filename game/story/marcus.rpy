# Marcus Bell: The Gym Regular.
# Converted from the HTML version by tools/to_renpy.js. This file is the source now: edit it directly.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Each label leaves the stage as it found it. Options call ls_resolve(...) the moment they're picked;
# the number is the option's position in the person's data file (game/lifesim/data/people/), so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: Spotter
label marcus_rank1:
    "You're mid-rep and losing. A hand catches the bar. Its owner is wearing glasses at the gym, which feels like a choice."
    marcus neutral "Whoa, whoa. You were about to fold up like a lawn chair, friend."
    marcus "Marcus. I'm here every Monday, Wednesday, Friday. I'm like a gym ghost. With better knees. Well. One better knee."
    menu:
        "Lawn chairs are very sturdy, actually. Thanks for the save.":
            $ ls_resolve(0)
            marcus happy "HA. Okay. Okay, I like you. Same time Wednesday, lawn chair."
        "Thanks. I didn't really need help, though.":
            $ ls_resolve(1)
            marcus neutral "Sure, sure. Bar was just resting on your neck for fun."
        "I had it. Don't touch my bar.":
            $ ls_resolve(2)
            marcus sad "My bad. Won't happen again."
            "He walks off. It is very obvious you did not have it."
    return

# Rank 2: Kiara
label marcus_rank2:
    "Marcus shows you his phone lock screen: a girl in a basketball jersey four sizes too big."
    marcus neutral "Kiara. Nine. Smarter than me, faster than me, meaner than me. I'm so proud."
    marcus "I fix buses during the day. She thinks that's the coolest job in the world. I'm not correcting her."
    menu:
        "Fixing buses IS the coolest job. You keep the whole city moving.":
            $ ls_resolve(0)
            marcus happy "Oh, you get it. You get it. Okay, I'm telling her you said that."
        "She's adorable.":
            $ ls_resolve(1)
            marcus neutral "Don't tell her that. She'll make you pay for it."
        "You never wanted to do something bigger?":
            $ ls_resolve(2)
            marcus sad "Bigger than buses? Nah. ...Gotta finish my set."
    return

# Rank 3: The Brace
label marcus_rank3:
    "You finally ask about the knee brace."
    marcus neutral "This? Oh, I got in a fight with a staircase in Lisbon. The staircase won."
    "There's a story under the joke. He's waiting to see if you push."
    menu:
        "Lisbon's got aggressive staircases. Famous for it.":
            $ ls_resolve(0)
            marcus happy "...Ha. Yeah. Played over there for a bit. Semi-pro. Another time, yeah?"
            "He means it. Another time."
        "Does it still hurt?":
            $ ls_resolve(1)
            marcus neutral "Only when it rains. Or when I think about it. Mostly when it rains."
        "Come on. What really happened?":
            $ ls_resolve(2)
            marcus sad "That IS what happened. Drop it, man."
    return

# Rank 4: Hard Foul
label marcus_rank4:
    "Pickup game. A teenager fouls Marcus hard. Marcus gets right in the kid's face, yelling."
    "The kid looks scared. The whole court goes quiet. Marcus walks off and sits on the bench, breathing hard."
    marcus neutral "What? He fouled me."
    menu:
        "That was a lot, man. He's like sixteen.":
            $ ls_resolve(0)
            marcus happy "...Yeah. Yeah, it was."
            "He gets up and goes to apologize. He's back ten minutes later, quiet."
            marcus "Thanks for not letting me off the hook."
        "Lighten up, it's just pickup.":
            $ ls_resolve(1)
            marcus neutral "Yeah. Just pickup."
        "Yeah, that kid had it coming.":
            $ ls_resolve(2)
            marcus sad "...Did he, though?"
            "He doesn't sound convinced, and now he doesn't sound like he trusts you either."
    return

# Rank 5: Lisbon
label marcus_rank5:
    "Late, after the gym closes. Marcus sits on the curb outside."
    marcus neutral "Lisbon. I was 27. Playoff game, came down on a guy's foot. ACL, meniscus, the whole menu."
    marcus "One second I had a career. Next second I had a bus garage. And I've been mad about it for eight years."
    menu:
        "Eight years is a long time to be mad. So what now?":
            $ ls_resolve(0)
            marcus happy "\"So what now.\" ...Nobody's asked me that. Everyone just says \"sorry.\""
            marcus "I don't know. But I want to."
        "I'm really sorry, Marcus.":
            $ ls_resolve(1)
            marcus neutral "Thanks. Everybody's sorry. Me too."
        "At least you got to play pro at all.":
            $ ls_resolve(2)
            marcus sad "Wow. Yeah. \"At least.\" Thanks."
        "💗 For what it's worth, I'm glad you ended up here instead." if ls_show(3):
            $ ls_resolve(3)
            marcus blush "...Here. On a curb. With you."
            marcus neutral "Yeah. Okay. Maybe I am too."
    return

# Rank 6: The Flyer
label marcus_rank6:
    "Marcus hands you a crumpled flyer: KIARA'S SCHOOL NEEDS A VOLUNTEER BASKETBALL COACH."
    marcus neutral "Kiara keeps leaving these in my lunchbox. Not my thing. I'm not a coach. I'm a mechanic."
    menu:
        "You light up every time you talk about the game. Every single time.":
            $ ls_resolve(0)
            marcus happy "...Man. Don't do that. Don't say the true thing."
            "He flattens the flyer out on his knee. He doesn't throw it away."
        "You'd be a good coach, I think.":
            $ ls_resolve(1)
            marcus neutral "Maybe. Maybe not."
        "Fair enough. It's a lot of work.":
            $ ls_resolve(2)
            marcus sad "Right. Yeah. A lot of work."
            "He crumples the flyer back up."
    return

# Rank 7: Homework
label marcus_rank7:
    "You're training together. Marcus winces on every lunge."
    marcus neutral "It's fine. PT gave me exercises but they're boring. Rubber bands. I'm a grown man."
    menu:
        "You want to coach kids to do their drills, but you skip yours?":
            $ ls_resolve(0)
            marcus happy "...Okay, that's cold. That's cold and correct."
            "The next week, he shows you the rubber band. Proudly."
        "Just be careful with it.":
            $ ls_resolve(1)
            marcus neutral "Always am."
            "He isn't."
        "You know your body best.":
            $ ls_resolve(2)
            marcus sad "Exactly."
            "He limps for a week."
        "💗 Do your rubber bands, Coach. I'd like you in one piece." if ls_show(3):
            $ ls_resolve(3)
            marcus blush "Oh, you'd LIKE that, huh?"
            "He does the rubber bands. Every single day. He sends you a video of each one."
    return

# Rank 8: Moving
label marcus_rank8:
    "Marcus doesn't do a single set. He's just sitting on the bench, phone in hand."
    marcus neutral "Kiara's mom got a job in Columbus. She wants to take Kiara. Next year."
    marcus "I just signed up to coach. I just... I finally had a thing."
    "He's not joking. There's no joke under this one."
    menu:
        "Sit with him. \"That's awful. I'm here. We'll figure it out.\"":
            $ ls_resolve(0)
            "He leans his shoulder into yours. Neither of you says anything for a long time."
            marcus happy "...Thanks. For not making it a lesson."
        "Have you talked to her about it?":
            $ ls_resolve(1)
            marcus neutral "Not yet. I will. I need a minute first."
        "Okay, but you need to fight for this.":
            $ ls_resolve(2)
            marcus sad "I know what I need to do. Right now I just need a second."
    return

# Rank 9: First Practice
label marcus_rank9:
    "The rec center gym. Twelve nine-year-olds, twelve basketballs, zero discipline."
    marcus neutral "Okay, Coach [player_name], you're on rebound drills. I'm on... whatever that is."
    "\"That\" is a kid trying to dunk on a ladder. Halfway through, Marcus freezes. A kid is crying. He looks at you."
    menu:
        "Run the next drill so he can go sit with the kid.":
            $ ls_resolve(0)
            "You blow the whistle. Marcus kneels down by the crying kid. Five minutes later, they're both laughing."
            marcus happy "We make a good team, lawn chair."
        "Call out \"you got this, coach!\"":
            $ ls_resolve(1)
            marcus neutral "Do I, though?! ...Yeah. Okay. Yeah."
        "Tell the kid to walk it off.":
            $ ls_resolve(2)
            marcus sad "Whoa. No. We don't do that here."
        "💗 Coach. After the season, I want to take you out. Just us. No whistle." if ls_show("confess"):
            $ ls_resolve("confess")
            marcus surprised "Wait. Wait wait wait. Out out? Like a date out?"
            marcus blush "Man, I've been trying to figure out how to ask you since you folded like a lawn chair. I had a whole speech."
            marcus happy "Yes. Yeah. Kiara's gonna be unbearable about this."
    return

# Rank 10: Coach Bell
label marcus_rank10:
    "Final buzzer. The Dellwood Hornets win their first game ever, 18 to 16. Kiara hit the last basket."
    "Marcus is crying openly in the middle of the court. Kiara is pretending she doesn't know him."
    marcus neutral "Her mom's job got pushed back a year. And Columbus has a league. I already looked. I'll drive. I'll drive every weekend."
    marcus "Eight years mad. Then you showed up at my gym and folded like a lawn chair."
    menu:
        "Coach Bell. It suits you.":
            $ ls_resolve(0)
            marcus happy "Say it again. Nah, don't, I'll start crying again. Too late."
        "Kiara's going to be unstoppable.":
            $ ls_resolve(1)
            "Kiara" "I already AM unstoppable."
            marcus happy "She is. God help us."
        "You did this. I just showed up.":
            $ ls_resolve(2)
            marcus happy "Showing up was the whole thing, friend. You know that."
    return

# Hangout, from Rank 1
label marcus_hangout1:
    marcus neutral "Knees over toes. No. Over. There you go. Look at you, almost an athlete."
    return

# Hangout, from Rank 1
label marcus_hangout2:
    "Marcus tells you about a bus engine that caught fire \"in a very personal way.\" You laugh until you have to stop lifting."
    return

# Hangout, from Rank 1
label marcus_hangout3:
    marcus neutral "Kiara wants a dog. I said when you can do ten push-ups. She's at eight. I'm scared."
    return

# Hangout, from Rank 4
label marcus_hangout4:
    marcus neutral "Did my PT exercises. All of them. Don't look at me like that, I'm serious."
    return

# Hangout, from Rank 4
label marcus_hangout5:
    "You shoot free throws until the court lights flicker on. He talks about Kiara's science fair the whole time."
    return

# Hangout, from Rank 7
label marcus_hangout6:
    marcus neutral "Coach Bell. Say it out loud. ...Yeah, it sounds weird to me too."
    return

# Hangout, from Rank 7
label marcus_hangout7:
    "He shows you a video of Kiara's team running a play he drew on a napkin. He's watched it fifty times."
    return

# Moment: Kiara's all-star game (2030-03-09, morning)
label marcus_moment_marcus_kiara:
    "The bleachers are full of parents. Marcus is in the front row, standing the whole time."
    "Kiara scores twice and points at the bleachers both times. At her dad. Then, the second time, at you."
    marcus neutral "You came. Man. You came."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: Coach Bell
label marcus_rank10_romance:
    $ ls_cg('marcus-rank10')
    "Final buzzer. The Dellwood Hornets win their first game ever, 18 to 16. Kiara hit the last basket."
    "Marcus is crying openly in the middle of the court. Kiara is pretending she doesn't know him."
    "Kiara" "Dad. DAD. Your girlfriend is right there, stop crying."
    marcus blush "She's allowed to see me cry, Kiara, that's the deal."
    marcus neutral "Her mom's job got pushed back a year. Columbus has a league. I already looked. I'll drive. And I was thinking, maybe, some weekends... you'd ride with us."
    menu:
        "Every weekend. I'll bring the snacks.":
            $ ls_resolve(0)
            marcus happy "The good snacks. Not the healthy ones. Kiara has rules."
        "I love you, Coach Bell.":
            $ ls_resolve(1)
            marcus happy "Say it again. Nah, don't, I'll start crying again. Too late."
            "Kiara" "GROSS."
        "Kiara's going to be unstoppable.":
            $ ls_resolve(2)
            "Kiara" "I already AM unstoppable."
            marcus happy "She is. God help us. Both of you."
    return

# After the confession, if you flirted at least twice before
label marcus_confess_warm:
    marcus happy "Rubber bands every day. For you. You think I do that for anybody?"
    return

# Confessing from the phone, after Rank 9
label marcus_confess_phone:
    "The gym after closing. Marcus is wiping down a bench that's already clean."
    marcus blush "You've got a look. That's a \"we need to talk\" look. Am I benched?"
    mc "Coach. After the season, I want to take you out. Just us. No whistle."
    marcus surprised "Wait. Wait wait wait. Out out? Like a date out?"
    marcus blush "Man, I've been trying to figure out how to ask you since you folded like a lawn chair. I had a whole speech."
    marcus happy "Yes. Yeah. Kiara's gonna be unbearable about this."
    return

# Milestone: the first date
label marcus_first:
    marcus blush "Okay, report card: A-plus. I'm giving you the plus. Don't tell Kiara I gave out a plus."
    return

# Milestone: the first kiss
label marcus_kiss:
    "He walks you to your door like it's 1955."
    marcus blush "I'm gonna be honest, I've been thinking about this since the rec center."
    $ ls_cg('marcus-kiss')
    "He kisses you carefully, like a man who knows exactly how much he can lift and is being very gentle about it."
    return

# Milestone: a night together (fades to black)
label marcus_night:
    marcus blush "Kiara's at her mom's till Monday. House is quiet. Too quiet, honestly. Wanna fix that?"
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('marcus-morning')
    "In the morning he makes pancakes in the shape of basketballs. They're just circles. He insists."
    return

# Caught: they found out about [other_name]
label marcus_jealous:
    marcus angry "Hey. Heard you were out with [other_name]. Heard it from three different people. Dellwood's small."
    marcus "I got a kid who watches everything I do. I can't bring someone into her life who's halfway out the door."
    marcus sad "So are you in or not?"
    return

# They end it
label marcus_breakup:
    marcus sad "I sat on that curb again last night. Thinking."
    marcus "I'm done being benched in my own life. And I feel benched with you. I don't think you mean to. But I do."
    marcus "We're good. We're friends. I just can't be your maybe."
    return

# You end it
label marcus_dumped:
    marcus sad "...Yeah. Okay."
    marcus "Nah, it's cool. It's cool. I've had worse news. I had a knee explode in Lisbon."
    "He laughs. It doesn't quite land. He gives you a fist bump anyway, because he's Marcus."
    return

# Before a secret date
label marcus_secret:
    marcus neutral "Hold up. Aren't you seeing somebody? I don't want to be that guy."
    return

# A date spot Marcus loves
label marcus_date_love:
    marcus happy "See, THIS is a date. Moving around. Being dumb. Love it."
    return

# A date spot Marcus hates
label marcus_date_hate:
    marcus sad "It's nice. It's nice! I just keep wanting to touch stuff and there's a guard."
    return

# Marcus's lines on the skating date
label marcus_date_skating:
    marcus neutral "Pro athlete, folks. Watch this. Watch me. Don't watch me."
    return

# Marcus's lines on the bonfire date
label marcus_date_bonfire:
    marcus happy "Kiara's at her mom's this weekend. Which means I'm allowed to have fun past nine."
    return

# Marcus's lines on the nightmarket date
label marcus_date_nightmarket:
    marcus neutral "I'm gonna eat one of everything and you can't stop me. Knee's fine. Stomach's ready."
    return

# Marcus's lines on any other date
label marcus_date_generic1:
    marcus neutral "I put on cologne. Kiara said I smell like a department store. Is that bad? Be honest."
    return

# Marcus's lines on any other date
label marcus_date_generic2:
    marcus blush "Haven't been on a real date in, like, nine years. If I'm rusty, that's why."
    return
