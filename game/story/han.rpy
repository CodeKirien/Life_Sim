# Han Tran: The Team Captain.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Options call ls_resolve(...) the moment they're picked; the number is the option's position in
# game/lifesim/data/people/han.py, so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: Trash Talk
label han_rank1:
    "Dellwood Courts, Saturday morning. A tall guy in a jersey hits a three and announces it to an empty court."
    han happy "And the crowd goes WILD. ...Hey. Crowd. You play?"
    han neutral "Han. Team captain, Harbor U. Not to brag. Okay, to brag a little."
    menu:
        "I'll play. Fair warning, I'm terrible.":
            $ ls_resolve(0)
            "You are terrible. He coaches you through a free throw with real patience. You make the fourth one. He lifts you off the ground."
            han happy "SHE SHOOTS, SHE- or he, or- you SCORE! Same time next week?"
        "I'll watch. You're pretty good.":
            $ ls_resolve(1)
            han neutral "Pretty good? Ouch. I'll work on it. Watch this one."
        "Do you always talk to yourself?":
            $ ls_resolve(2)
            han sad "Only when nobody else shows up. Which is a lot, I guess."
    return

# Rank 2: The Knee
label han_rank2:
    "After a game at Dellwood, Han sits down too carefully on the bench. He rubs his left knee when he thinks nobody's looking."
    han neutral "What? It's nothing. Old guy knee. I'm twenty-two."
    menu:
        "You're a nursing student. What would you tell a patient?":
            $ ls_resolve(0)
            han neutral "...I'd tell them to get it checked. Low-key immediately."
            han sad "Okay. Yeah. That's annoying. You're annoying. I'll book it."
        "Ice it, and take it easy for a week.":
            $ ls_resolve(1)
            han neutral "A week? Season starts in two. But yeah. Ice. Sure."
        "You're fine, you just hit four threes in a row.":
            $ ls_resolve(2)
            han happy "Right? Exactly. See, I'm fine."
            "He winces when he stands. You both pretend you didn't see it."
    return

# Rank 3: Nursing School
label han_rank3:
    "Harbor University, clinical lab. Han's practicing blood pressure readings on a dummy named Gary."
    han neutral "Everyone thinks I'm here for the scholarship. I am. But also my grandma was a nurse in Saigon. During the war. She stitched people up by flashlight."
    han "I want to be her. Basketball's just... how I pay for it."
    menu:
        "Tell me about her.":
            $ ls_resolve(0)
            han happy "She's tiny. Like four-eleven. Yells at doctors. Still does, she's ninety. She calls me \"tall nonsense.\""
            han neutral "She's the reason I'm here. Don't tell the team. They think I'm cool."
        "That's a lot of pressure to live up to.":
            $ ls_resolve(1)
            han neutral "Yeah. But it's good pressure. Mostly."
        "So basketball isn't really your thing?":
            $ ls_resolve(2)
            han angry "I didn't say that. I love it. I can love two things."
    return

# Rank 4: The Scan
label han_rank4:
    "Han's holding an MRI report in the hallway of Harbor General. He's reading it upside down. On purpose, maybe."
    han neutral "Partial ACL tear. They say surgery, or rest and rehab and maybe I play by March. Maybe."
    han sad "If I get surgery I miss my whole senior season. My last one."
    menu:
        "What does the nurse in you say? Not the captain.":
            $ ls_resolve(0)
            han sad "...The nurse says rehab, and do it right, and don't be an idiot."
            han neutral "The captain wants to punch the nurse. But the nurse is usually right."
        "Play through it. It's your last season.":
            $ ls_resolve(1)
            han neutral "That's what I want to hear. Which is how I know it's bad advice."
        "Maybe it's a sign to stop playing.":
            $ ls_resolve(2)
            han angry "It's a sign I tore a ligament. That's all it's a sign of."
    return

# Rank 5: Benched
label han_rank5:
    "Season opener. Han is in a suit on the bench, a brace on his knee, cheering louder than anyone on the court."
    "After, in the empty gym, he sits alone with a ball in his lap."
    han sad "I've never watched a game. I've played every one since I was eight. I didn't know what to do with my hands."
    menu:
        "Sit down next to him. \"You cheered louder than the whole crowd.\"":
            $ ls_resolve(0)
            han neutral "Yeah? ...Yeah. The freshman hit his first three and I lost my mind. That felt good. Different good."
        "Hand him a ball. \"Shoot free throws. Sitting down.\"":
            $ ls_resolve(1)
            "He laughs and does. He makes seven out of ten from a folding chair."
        "\"It's just one season.\"":
            $ ls_resolve(2)
            han sad "It's the last one. That's the whole thing."
        "💗 \"For the record, you look really good in a suit.\"" if ls_show(3):
            $ ls_resolve(3)
            han surprised "I... what? I look like a substitute teacher."
            han blush "...A hot one, though? You can say it. You basically said it."
    return

# Rank 6: Rehab
label han_rank6:
    "Physical therapy, Ironside Gym, 7 a.m. Han is doing leg raises with a resistance band and swearing quietly in Vietnamese."
    han angry "Ten more. She says ten more. I have done a thousand of these. My leg hates me."
    menu:
        "Get on the mat next to him. \"Race you.\"":
            $ ls_resolve(0)
            "You lose badly. But he finishes all ten, laughing, and then does ten more to show off."
            han happy "Okay. Okay, that was fun. Come every week. Please."
        "You're doing great. Keep going.":
            $ ls_resolve(1)
            han neutral "Thanks, coach. Eight. Nine. ...Nine and a half. Ten."
        "Maybe you should just get the surgery.":
            $ ls_resolve(2)
            han sad "I'm trying. Can I try first? Can I just try?"
    return

# Rank 7: Grandma
label han_rank7:
    han neutral "My grandma wants to meet you. She called me \"tall nonsense\" six times when I said your name. That means she likes you already."
    han "Sunday. Pho. She'll ask you a lot of questions. Some of them are rude. All of them are on purpose."
    menu:
        "I'll be there. I'll bring her flowers.":
            $ ls_resolve(0)
            "She's four-eleven and fierce and she checks your pulse at the table. \"Good,\" she says. \"Strong.\" Han is mortified. You love her."
            han happy "She's never checked anyone's pulse at dinner before. That's basically a blessing."
        "Sure. Should I be scared?":
            $ ls_resolve(1)
            han neutral "A little. It's healthy. She'll respect it."
        "I'm not really a meet-the-family person.":
            $ ls_resolve(2)
            han sad "Oh. Yeah. No, that's okay. I'll tell her you're busy."
        "💗 I'll be there. I want her to approve of me. I'm planning on sticking around." if ls_show(3):
            $ ls_resolve(3)
            han blush "You can't say that. I'm going to have to sit down. On my good knee."
            "At dinner, his grandma looks from him to you and says something in Vietnamese. He goes bright red. She refuses to translate."
    return

# Rank 8: Cleared
label han_rank8:
    "Han comes out of the doctor's office holding a piece of paper like it's a trophy."
    han surprised "Cleared. Limited minutes. For the conference final. In March. I can play. A little. In the last game."
    han neutral "Coach says I'll start. But the freshman's been carrying us all season. If I start, he sits."
    menu:
        "Talk to the freshman. Ask him what he wants.":
            $ ls_resolve(0)
            han neutral "...Ask him. Huh. Like a captain."
            han happy "He said, and I quote, \"bro, just play, it's your last game.\" Kid's going to be captain next year. I'm going to make sure."
        "You earned the start. Take it.":
            $ ls_resolve(1)
            han neutral "Maybe. It still feels weird. Taking it from him."
        "Let the freshman have it. You've had your turn.":
            $ ls_resolve(2)
            han sad "I didn't have my turn. I had my knee. That's different."
    return

# Rank 9: The Final
label han_rank9:
    "The night before the final. Han's in the empty Dellwood gym, shooting in the dark, the brace on."
    han neutral "Twelve minutes, max. Doc's orders. After that, it's over. Basketball's over. Nursing boards in May."
    han sad "I'm scared I'm going to be bad at being a person who doesn't play."
    menu:
        "You're already good at it. I've seen you on the bench.":
            $ ls_resolve(0)
            han happy "...Yeah. Yeah, the bench was okay. The bench was kind of great."
        "You don't have to stop forever. Pickup games, right?":
            $ ls_resolve(1)
            han neutral "Pickup. Right. Old guy league. I'll dominate."
        "Twelve minutes is plenty. Just don't get hurt.":
            $ ls_resolve(2)
            han neutral "Yeah. Thanks. Don't get hurt. Got it."
        "💗 Han, play your twelve minutes. Then come find me. I'm not going anywhere when the game's over." if ls_show("confess"):
            $ ls_resolve("confess")
            han surprised "Are you... wait, are you asking me out? Right now? Before the biggest game of my life?"
            han blush "Bad timing. GREAT timing. Yes. I'm going to play out of my mind tomorrow."
            han happy "I've been trying to ask you since that first free throw."
    return

# Rank 10: Twelve Minutes
label han_rank10:
    "The conference final. Han checks in with four minutes left in the first half. The crowd loses it."
    "He hits one three. Then a pass to the freshman, who hits the winner at the buzzer. Han's on the floor hugging him before anyone else."
    "After, he finds you, sweaty, crying, with a cut-down piece of net around his neck."
    han happy "We won. HE won. I just passed. Best pass of my life."
    menu:
        "Best twelve minutes I've ever seen.":
            $ ls_resolve(0)
            han happy "Eleven and a half. But I'll take it."
        "You're going to be an amazing coach someday.":
            $ ls_resolve(1)
            han neutral "Coach. Huh. Nurse by day, coach on Saturdays. Yeah. Yeah."
        "How's the knee?":
            $ ls_resolve(2)
            han happy "Screaming. Don't care. Nurse me later."
    return

# Hangout, from Rank 1
label han_hangout1:
    han happy "H-O-R-S-E. Loser buys bubble tea. I've never lost. I've also never played anyone who tried."
    return

# Hangout, from Rank 1
label han_hangout2:
    "Han teaches you to spin a basketball on your finger. You manage two seconds. He films it like it's a dunk."
    return

# Hangout, from Rank 1
label han_hangout3:
    han neutral "The team eats at the night market after every game. Win or lose. Losing tastes better, weirdly. Saltier."
    return

# Hangout, from Rank 4
label han_hangout4:
    han neutral "Took my first real blood draw today. Patient said I had gentle hands. Twenty years of basketball, gentle hands. Who knew."
    return

# Hangout, from Rank 4
label han_hangout5:
    "You ice his knee while he tells you about every buzzer-beater he's ever hit. Some of them are clearly made up."
    return

# Hangout, from Rank 7
label han_hangout6:
    han neutral "Grandma asks about you every Sunday. Before she asks about me. I'm second now. I've accepted it."
    return

# Hangout, from Rank 7
label han_hangout7:
    han blush "You're the first person I've told about the knee before I told the team. That means something. I'm not sure what. Something big."
    return

# Moment: The conference final (2030-03-14, evening)
label han_moment_han_final:
    "Dellwood Rec Center is packed and loud. Han finds your face in the stands during warmups and points. Everybody turns to look at you."
    han happy "You came! Okay. Okay. Now I can't miss."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: Twelve Minutes
label han_rank10_romance:
    $ ls_cg('han-rank10')
    "The conference final. Han checks in with four minutes left in the first half. The crowd loses it."
    "One three. One perfect pass. The freshman hits the winner at the buzzer."
    "Han limps straight past the celebration, into the stands, and puts the cut-down net around your neck."
    han blush "This is yours. Everything I won this year, you were in the stands for."
    menu:
        "I love you. I'd watch every game.":
            $ ls_resolve(0)
            han blush "I love you. Even the ones I'm benched for. Especially those. You'll have to sit next to me."
        "Your knee, Han.":
            $ ls_resolve(1)
            han happy "My knee says ow. My heart says don't care. The nurse in me is very confused."
        "You just walked away from your own victory celebration.":
            $ ls_resolve(2)
            han happy "I walked TOWARD my victory celebration. You're it."
    return

# After the confession, if you flirted at least twice before
label han_confess_warm:
    han blush "You said I looked hot in a suit. Then you said you were sticking around. I'm a point guard. I see the play coming."
    return

# Confessing from the phone, after Rank 9
label han_confess_phone:
    "The empty Dellwood gym, late. Han's shooting in the dark, brace on."
    han neutral "You said you had to tell me something. If it's \"don't play,\" too late."
    mc "Han, play your twelve minutes. Then come find me. I'm not going anywhere when the game's over."
    han surprised "Are you... wait, are you asking me out? Right now? Before the biggest game of my life?"
    han blush "Bad timing. GREAT timing. Yes. I'm going to play out of my mind tomorrow."
    return

# Milestone: the first date
label han_first:
    han blush "First date. I didn't trip once. On my bad knee. That's a personal best for two reasons."
    return

# Milestone: the first kiss
label han_kiss:
    "Dellwood Courts, after dark. He's shooting free throws, one per question he wants to ask you. He misses one."
    han blush "I've never missed a free throw on purpose before."
    $ ls_cg('han-kiss')
    "He has to lean down a long way. He doesn't mind."
    return

# Milestone: a night together (fades to black)
label han_night:
    han blush "So my roommate's at an away game. And I'm not. Because of my knee. Which is a sentence that's ending somewhere specific."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('han-morning')
    "Morning. He's icing his knee with a bag of frozen peas and making you eggs with the other hand. \"Multitasking,\" he says. \"Nurse skills.\""
    return

# Caught: they found out about [other_name]
label han_jealous:
    han sad "Saw you with [other_name]. I'm a point guard. I see the whole court."
    han angry "I don't play pickup with this stuff. I'm all in or I'm not. I thought you knew that."
    return

# They end it
label han_breakup:
    han sad "I think I'm gonna sit this one out. I keep looking up at the stands for you and you're not there."
    han "Take care of yourself, okay? Ice and rest. I'm serious."
    return

# You end it
label han_dumped:
    han sad "Oh. Yeah. Okay."
    han "That's... a foul I didn't see coming. I'm good. I'll be good. I'm gonna go shoot for a while."
    return

# Before a secret date
label han_secret:
    han neutral "Wait. Aren't you with someone? I don't play for two teams. Just saying."
    return

# A date spot Han loves
label han_date_love:
    han happy "This is so good. Top tier. MVP date. I'm giving it a trophy. The trophy is me."
    return

# A date spot Han hates
label han_date_hate:
    han sad "Everything is behind glass. I'm too tall for this place. I keep bumping into old bones."
    return

# Han's lines on the skating date
label han_date_skating:
    han happy "I'm going to fall. I'm going to fall SO much. Hold my hand. For balance. Not for other reasons. Both reasons."
    return

# Han's lines on the bonfire date
label han_date_bonfire:
    han neutral "Bonfire at Gull Point is a team tradition. But I've never brought anyone. You're the first. They'll be jealous."
    return

# Han's lines on the nightmarket date
label han_date_nightmarket:
    han happy "Okay, the mango sticky rice stall. Then the grilled squid. Then the other mango sticky rice stall. It's a ranking. We're ranking them."
    return

# Han's lines on any other date
label han_date_generic1:
    han neutral "I wore real shoes. Not sneakers. Look at me. I'm a whole adult."
    return

# Han's lines on any other date
label han_date_generic2:
    han blush "My grandma asked where I was going tonight. I said \"with [player_name].\" She said \"good, finally.\""
    return
