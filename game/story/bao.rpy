# Bao Pham: The Class Clown.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Options call ls_resolve(...) the moment they're picked; the number is the option's position in
# game/lifesim/data/people/bao.py, so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: The Ballad
label bao_rank1:
    "Lucky Seven Karaoke, Thursday. The host, a guy with peach-orange hair and a red jacket, is on his knees singing a power ballad to a fire extinguisher."
    "The whole bar is on its feet. He bows to the extinguisher. Then he spots you laughing."
    bao happy "YOU. Laugher. You're up next. No, I don't care if you can sing. Nobody here can sing. That's the point."
    menu:
        "Grab the mic. \"Only if you do the harmony.\"":
            $ ls_resolve(0)
            "You're awful. He's worse, on purpose, so you sound better. By the chorus the whole bar is singing."
            bao happy "BAO. That's me. You're my new favorite person. That happens a lot but I mean it this time."
        "I'll just watch. You're very good at this.":
            $ ls_resolve(1)
            bao neutral "Watching's allowed. Clapping is mandatory. Okay, next up!"
        "I came here for a quiet drink, actually.":
            $ ls_resolve(2)
            bao sad "At karaoke? Oh, buddy. Okay. I'll keep it down. I won't keep it down."
    return

# Rank 2: Improv
label bao_rank2:
    "Bao drags you to an improv club meeting at Harbor University. Nine people in a black box theater. He's the president."
    bao happy "Rule one of improv: say \"yes, and.\" Rule two: never say no. Rule three: is the same as rule one."
    "He throws you into a scene. You're a dentist. He's a tooth."
    menu:
        "Yes, and... you're my most difficult patient.":
            $ ls_resolve(0)
            "He commits so hard to being a tooth he falls off the stage. The club gives you a standing ovation."
            bao happy "A NATURAL. I knew it. I always know."
        "Um... open wide?":
            $ ls_resolve(1)
            bao neutral "Open wide! Good! Simple! Now the tooth is going to cry, go with it!"
        "I don't really do this.":
            $ ls_resolve(2)
            bao sad "Rule two, though. Never say no. ...It's okay. Sit with me in the audience."
    return

# Rank 3: The Grade
label bao_rank3:
    "Outside the theater building, Bao's staring at his phone. For once, he isn't talking."
    bao neutral "Academic probation. GPA's under two. One more bad semester and I'm out."
    bao sad "My mom cleans offices downtown so I can be here. She thinks I'm on the dean's list. I told her I was on the dean's list."
    menu:
        "That's a lot to carry while being everyone's entertainment.":
            $ ls_resolve(0)
            bao sad "...Yeah. Yeah, it is. If I'm funny, nobody asks how I'm doing. That's the trick. That's always been the trick."
        "You can turn it around. One semester at a time.":
            $ ls_resolve(1)
            bao neutral "One semester. Sure. That's what I said last semester."
        "Maybe spend less time doing karaoke.":
            $ ls_resolve(2)
            bao angry "Karaoke pays my rent. I'm not doing it for fun. Okay, I'm doing it a little for fun."
    return

# Rank 4: Study Buddy
label bao_rank4:
    "The library. Bao is physically there. He has been there for twenty minutes. He has opened one book."
    bao neutral "I can do a whole Shakespeare monologue from memory. Give me a history textbook and my brain leaves the building."
    menu:
        "Then do the history like a monologue. Act it out.":
            $ ls_resolve(0)
            "He performs the entire French Revolution in a whisper, playing every role. The librarian shushes him twice. He memorizes all of it."
            bao happy "I'm going to ACE this. Marie Antoinette has never been played with this much nuance."
        "Flashcards. Boring, but they work.":
            $ ls_resolve(1)
            bao neutral "Flashcards. Okay. I'll draw little faces on them. That's allowed."
        "You just have to focus harder.":
            $ ls_resolve(2)
            bao sad "Oh, focus harder. Why didn't I think of that. Thanks."
    return

# Rank 5: The Audition
label bao_rank5:
    "The theater department's spring play is a drama. Serious. A father and son who don't talk. Bao wants to audition for the son."
    bao neutral "Everyone thinks I'm the funny guy. They're going to laugh when I walk in. Not the good kind."
    menu:
        "Run the lines with me. Not funny. Real.":
            $ ls_resolve(0)
            "He reads the son's monologue to you in an empty classroom. He doesn't do a voice. He doesn't do a bit. By the end his voice is cracking. So is yours."
            bao surprised "...Whoa. Okay. That was. I didn't know I had that."
        "You'll be great. Just don't make jokes.":
            $ ls_resolve(1)
            bao neutral "Don't make jokes. The hardest note anyone's ever given me."
        "Maybe audition for the comic relief instead?":
            $ ls_resolve(2)
            bao sad "There isn't one. That's why I want it."
        "💗 Read it to me again. I could listen to you for hours. Even when you're not joking." if ls_show(3):
            $ ls_resolve(3)
            bao blush "Okay that's... that's not fair. You can't say stuff like that and expect me to stay in character."
            "He reads it again. This time he looks at you the whole time."
    return

# Rank 6: The Cast List
label bao_rank6:
    "The cast list goes up. Bao reads it four times. Then he sits down in the hallway, right on the floor."
    bao surprised "I'm the son. The lead. They gave me the lead. In a DRAMA."
    menu:
        "Sit down on the floor with him. \"You earned it.\"":
            $ ls_resolve(0)
            bao happy "I earned it. I did. I really did, didn't I. Oh no. I'm going to cry in the hallway."
        "Now you just have to learn all those lines.":
            $ ls_resolve(1)
            bao neutral "Lines are the easy part. It's the feelings part I'm worried about."
        "Wow. They must have been short on actors.":
            $ ls_resolve(2)
            bao sad "...That's a joke, right? That was a bit? Please tell me that was a bit."
    return

# Rank 7: Mom
label bao_rank7:
    bao neutral "My mom's coming to opening night. She bought the tickets herself. She's never seen me do anything except karaoke."
    bao sad "I have to tell her about the probation first. Before she sees me up there and thinks everything's fine. I can't lie to her face in the front row."
    bao "Will you come with me? When I tell her?"
    menu:
        "I'll be there. Right next to you.":
            $ ls_resolve(0)
            "His mom listens to the whole thing in her work uniform. Then she says, \"I clean the offices of people with good grades. I don't need you to be them. I need you to be happy.\""
            bao happy "She hugged me. She hit me first. Then she hugged me."
        "I'll wait outside. You've got this.":
            $ ls_resolve(1)
            "He comes out an hour later, red-eyed, holding a plastic bag of homemade spring rolls. \"She knew,\" he says. \"Moms always know.\""
        "This seems like a family thing.":
            $ ls_resolve(2)
            bao sad "Yeah. Right. Okay."
        "💗 I'll be there. I want to meet the woman who raised the best person I know." if ls_show(3):
            $ ls_resolve(3)
            bao blush "You can't say \"best person\" before I have to have a serious conversation. I'll lose the serious."
            "His mom looks from him to you and asks if you're the reason he's been studying. He says yes before you can."
    return

# Rank 8: The Father
label bao_rank8:
    "Rehearsals. Bao keeps getting stuck on the last scene, where the son finally talks to his father."
    bao sad "My dad left when I was six. I don't know what you say to a father. I don't know what that conversation sounds like."
    menu:
        "Say what you'd say to yours. You don't have to perform it.":
            $ ls_resolve(0)
            "He tries. Halfway through, it isn't the play anymore. The director stops the music and lets him finish."
            bao neutral "...I think that's the scene. I think that was it."
        "Just act it. That's what actors do.":
            $ ls_resolve(1)
            bao neutral "Right. Act it. I can act it. I'll get there."
        "Maybe ask the director to cut the scene.":
            $ ls_resolve(2)
            bao sad "It's the whole point of the play. You can't cut the point."
    return

# Rank 9: Grades
label bao_rank9:
    "Midterm grades are out. Bao's holding his phone in both hands outside the theater."
    bao surprised "Three B's and an A. An A. In HISTORY. Marie Antoinette did that."
    bao neutral "I'm off probation. And opening night is next week. Everything's going right. I don't trust it."
    menu:
        "Trust it. You did this. Not luck.":
            $ ls_resolve(0)
            bao happy "...Not luck. Me. Okay. I'm going to try believing that. It feels weird. Like new shoes."
        "Don't jinx opening night.":
            $ ls_resolve(1)
            bao neutral "Theater people are superstitious. You're right. Knock on wood. I'm knocking on my head."
        "There's still finals, though.":
            $ ls_resolve(2)
            bao sad "Wow. Thanks. One whole minute of happy. Great run."
        "💗 Bao, I'm so proud of you. And I'd like to be more than your audience." if ls_show("confess"):
            $ ls_resolve("confess")
            bao surprised "More than... is this a bit? Tell me this isn't a bit. I'll die if it's a bit."
            mc "It's not a bit."
            bao blush "Oh. Oh no. Okay. YES. Yes, and. Yes, and EVERYTHING. That's improv. That's also just how I feel."
    return

# Rank 10: Curtain
label bao_rank10:
    "Opening night. Bao is the son. In the last scene he stands across from his stage father and says what he never got to say."
    "The theater is silent. Then it's on its feet. Front row, a small woman in a work uniform is screaming his name."
    "Backstage, he's still crying. He finds you first."
    bao happy "Did you see? Did you SEE? Nobody laughed. The good kind of nobody laughed."
    menu:
        "You were incredible. Not funny. Incredible.":
            $ ls_resolve(0)
            bao happy "I'm going to put that on my headshot. \"Not funny. Incredible.\" A real review."
        "Your mom is still screaming.":
            $ ls_resolve(1)
            bao happy "She's going to scream until closing night. We have six shows. She bought tickets to all six."
        "So, karaoke to celebrate?":
            $ ls_resolve(2)
            bao happy "Obviously. I'm singing the fire extinguisher song. It's tradition now."
    return

# Hangout, from Rank 1
label bao_hangout1:
    bao happy "Give me a word. Any word. I'll make up a song about it. ...\"Lamp\"? Okay. Lamp, lamp, you light up my life..."
    return

# Hangout, from Rank 1
label bao_hangout2:
    "Bao does impressions of everyone at the beach. He's alarmingly good at the seagulls."
    return

# Hangout, from Rank 1
label bao_hangout3:
    bao neutral "My mom makes spring rolls every Sunday. If you ever come over she'll make you eat forty. That's not a figure of speech."
    return

# Hangout, from Rank 4
label bao_hangout4:
    bao happy "Got a B-plus on the history quiz. My professor wrote \"great energy\" in the margin. I think she means my essay was a monologue. It was."
    return

# Hangout, from Rank 4
label bao_hangout5:
    "You run lines with him on the beach. A seagull steals his script. He finishes the scene from memory."
    return

# Hangout, from Rank 7
label bao_hangout6:
    bao neutral "I've started saying when I'm sad. Out loud. Like a normal person. It's terrifying. It's so much better."
    return

# Hangout, from Rank 7
label bao_hangout7:
    bao blush "You laugh at my jokes. But you also don't, when it's not funny. You're the only one who does both. That's my favorite thing."
    return

# Moment: Opening night of Bao's play (2030-03-21, evening)
label bao_moment_bao_opening:
    "Harbor University's main stage. The curtain rises on Bao, alone in a pool of light, not smiling. Nobody laughs. Everyone leans in."
    bao happy "You came! I saw you in the crowd and I didn't break. I almost broke. I didn't."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: Curtain
label bao_rank10_romance:
    $ ls_cg('bao-rank10')
    "Opening night. Bao is the son. In the last scene, he says what he never got to say to his father."
    "The theater is silent, then on its feet. His mom is screaming in the front row."
    "At curtain call, he breaks the line. He walks to the edge of the stage, finds you, and points."
    bao blush "That one. That's my person. Okay. Back to the bow."
    menu:
        "Mouth \"I love you\" over the applause.":
            $ ls_resolve(0)
            "He mouths it back, misses his bow entirely, and the cast has to pull him off the stage."
        "You broke the blocking!":
            $ ls_resolve(1)
            bao happy "I improvised! Yes, and! The director's going to kill me! Worth it!"
        "Your mom is now screaming at ME.":
            $ ls_resolve(2)
            bao happy "She's screaming \"good!\" That's her highest praise. You're in. You're so in."
    return

# After the confession, if you flirted at least twice before
label bao_confess_warm:
    bao blush "You said you could listen to me for hours. Then you called me the best person you know. To my MOM. I'm dramatic, but I'm not dense."
    return

# Confessing from the phone, after Rank 9
label bao_confess_phone:
    "The empty karaoke bar, before open. Bao's untangling mic cables."
    bao neutral "You said you wanted to talk. Is it serious? It's serious. You have the serious face."
    mc "Bao, I'm so proud of you. And I'd like to be more than your audience."
    bao surprised "More than... is this a bit? Tell me this isn't a bit. I'll die if it's a bit."
    mc "It's not a bit."
    bao blush "Oh. Oh no. Okay. YES. Yes, and. Yes, and EVERYTHING."
    return

# Milestone: the first date
label bao_first:
    bao blush "First date! I didn't do one bit. Okay, three bits. That's my personal low. I was nervous."
    return

# Milestone: the first kiss
label bao_kiss:
    "The karaoke bar, after close. He's singing the fire extinguisher song to you this time. Badly. On purpose."
    bao blush "Okay this is the part where the song ends and I don't have a punchline."
    $ ls_cg('bao-kiss')
    "You give him one."
    return

# Milestone: a night together (fades to black)
label bao_night:
    bao blush "So my roommate's at a cast party. And I'm not at a cast party. I'm here. With you. And I'm not being funny right now. At all."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('bao-morning')
    "Morning. Bao is making you breakfast and narrating it like a cooking show. It's the best eggs you've ever had. He accepts your applause."
    return

# Caught: they found out about [other_name]
label bao_jealous:
    bao sad "I saw you with [other_name]. And I laughed it off. That's what I do. I laughed it off."
    bao angry "I'm not laughing now. I'm really tired of laughing things off."
    return

# They end it
label bao_breakup:
    bao sad "I think I'm doing the funny thing again. Where I pretend I'm fine. I'm not fine. I need to go be not fine somewhere else."
    return

# You end it
label bao_dumped:
    bao sad "Oh. Ha. Okay."
    bao "That's... no, that's fine. That's a good scene. Very dramatic. I'm going to go. Stage left."
    return

# Before a secret date
label bao_secret:
    bao neutral "Wait. Aren't you with someone? I'm the comic relief, not the other guy. I don't want to be the other guy."
    return

# A date spot Bao loves
label bao_date_love:
    bao happy "This is the BEST. Ten out of ten. Standing ovation. I'm standing. Everyone's looking. Worth it."
    return

# A date spot Bao hates
label bao_date_hate:
    bao sad "It's so quiet in here. I'm scared to laugh. I'm going to laugh. I'm going to get us kicked out."
    return

# Bao's lines on the nightmarket date
label bao_date_nightmarket:
    bao happy "I know every vendor. Hi Auntie! Hi Uncle! This is my date! They're giving us free stuff. Be cool."
    return

# Bao's lines on the bonfire date
label bao_date_bonfire:
    bao neutral "Firelight's the best stage lighting. Everyone looks good. You look amazing. Not because of the fire. The fire just helps."
    return

# Bao's lines on the lantern date
label bao_date_lantern:
    bao happy "Open mic! I'm not going up. I'm NOT. Okay, if they ask. They won't ask. They're asking."
    return

# Bao's lines on any other date
label bao_date_generic1:
    bao neutral "I prepared zero bits for tonight. Zero. I just want to talk to you. Like a person."
    return

# Bao's lines on any other date
label bao_date_generic2:
    bao blush "I wore the jacket. The red one. It's my lucky jacket. It's my date jacket now. It's retired from everything else."
    return
