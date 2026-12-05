# Jordan Hale: The Photographer.
# Converted from the HTML version (the converter, tools/to_renpy.js, is in git history). This file is the source now.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Each label leaves the stage as it found it. Options call ls_resolve(...) the moment they're picked;
# the number is the option's position in the person's data file (game/lifesim/data/people/), so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: The Puddle
label jordan_rank1:
    "Old Harbor District. Someone in a paint-splattered jacket is lying face-down on the cobblestones, camera an inch from a puddle."
    jordan neutral "Don't step in it. Please. You're in the reflection. Hold still."
    "Click. They roll over and look up at you."
    jordan "Sorry. You were standing in exactly the right spot. That never happens."
    menu:
        "Lie down next to them and look at the puddle too.":
            $ ls_resolve(0)
            "The puddle has the whole sky in it, and a gull, and the two of you, upside down."
            jordan happy "Oh, you're one of THOSE. I'm Jordan. They/them. Welcome to the puddle."
        "Ask what the photo is of.":
            $ ls_resolve(1)
            jordan neutral "You, I guess. Upside down. Jordan, they/them. I'll show you when it's developed."
        "You know you're lying in the street, right?":
            $ ls_resolve(2)
            jordan sad "Yep. That's where the street is."
            "They go back to the puddle."
    return

# Rank 2: Permission
label jordan_rank2:
    "Jordan photographs a woman laughing at a bus stop. She doesn't notice. Jordan lowers the camera, conflicted."
    jordan neutral "Here's the thing I never figured out. The best ones are the ones where they don't know. But that's also kind of stealing."
    jordan "What do you think?"
    menu:
        "Go show her. Ask if she wants it.":
            $ ls_resolve(0)
            "Jordan goes. The woman looks at the screen, then at Jordan, then bursts into tears. Good tears. They exchange emails."
            jordan happy "...She hasn't seen herself laugh in years. She said that. Out loud."
        "It's art. That's what street photography is.":
            $ ls_resolve(1)
            jordan neutral "Maybe. That's what the books say. The books didn't meet her."
        "Delete it. It's creepy.":
            $ ls_resolve(2)
            jordan sad "Wow. Okay. I mean, I asked."
            "They don't delete it."
    return

# Rank 3: Thirty-Six Frames
label jordan_rank3:
    "Jordan puts a cheap film camera in your hands. One roll. Thirty-six frames."
    jordan neutral "Your assignment: the city, but only things nobody else would photograph. Go."
    "Three hours later, you've shot thirty-five. One left. Jordan is waiting."
    menu:
        "Turn around and take the last one of Jordan.":
            $ ls_resolve(0)
            jordan surprised "Oh. Oh, that's cheating. That's... really good cheating."
            "When it's developed, it's the best photo on the roll. They make you sign it."
        "A pigeon eating a whole croissant.":
            $ ls_resolve(1)
            jordan neutral "Classic. Strong pigeon energy. Solid B."
        "The skyline at sunset.":
            $ ls_resolve(2)
            jordan sad "Every person in this city has that photo. You had one frame left and you used it on a postcard."
    return

# Rank 4: Nine Rejections
label jordan_rank4:
    "Jordan's apartment. One wall is covered in framed rejection letters. Nine of them."
    jordan neutral "Number ten came today. I don't know if I'm going to frame this one."
    jordan "Maybe my mom's right. Maybe this is just an expensive hobby with a sad wall."
    menu:
        "Ask to see the photos they submitted. All of them.":
            $ ls_resolve(0)
            "You go through them one by one. Halfway through you stop and point at a picture of the plant guy in the window."
            jordan happy "...That one's not in the submission. That one's just mine."
            jordan "Huh. Maybe that's the problem. I'm sending them the ones I think they want."
        "Ten is nothing. Famous artists got hundreds.":
            $ ls_resolve(1)
            jordan neutral "Yeah, yeah. Survivor bias. I know. Thanks, though."
        "Maybe take a break from submitting for a while.":
            $ ls_resolve(2)
            jordan sad "You sound like my mom."
    return

# Rank 5: Mom
label jordan_rank5:
    "Night Market Row. Jordan has been looking at their phone for ten minutes without shooting anything."
    jordan neutral "My mom's visiting. Next week. She wants to \"see what I do all day.\" I think she wants to see if I've given up yet."
    jordan "Should I just... pretend I have a normal job for a week?"
    menu:
        "Take her on a photo walk. Make her hold the camera.":
            $ ls_resolve(0)
            jordan happy "...Make her hold the camera. Make her see what I see."
            jordan "That's either the best idea anyone's had or a disaster. Either way it's a good photo."
        "Just be honest with her about what you do.":
            $ ls_resolve(1)
            jordan neutral "I have been. For six years. It's the hearing part she has trouble with."
        "A week of pretending isn't the worst idea.":
            $ ls_resolve(2)
            jordan sad "I've been pretending for her since I was twelve. I thought you'd be on my side."
        "💗 If you need a distraction, I'm very distracting. Ask anyone." if ls_show(3):
            $ ls_resolve(3)
            jordan blush "I don't need to ask anyone. I've got forty frames of evidence."
            "They take your photo. You're laughing in it. They don't show it to you."
    return

# Rank 6: Golden Hour
label jordan_rank6:
    "The roof of an abandoned warehouse in Old Harbor. Jordan knows the guy who has the key. Of course they do."
    jordan neutral "Golden hour. Fifteen minutes where everything in the city looks like it's been forgiven."
    "They're shooting fast. Then they stop, and just hand you the camera."
    jordan "You. You take the last ten minutes. I want to see what you see."
    menu:
        "Take photos of the city, and one of Jordan in the light.":
            $ ls_resolve(0)
            jordan happy "You keep doing that. Turning the camera around."
            jordan "Nobody turns the camera around on me. I don't know what I look like when I'm happy."
        "Take the classic skyline shots. They're classic for a reason.":
            $ ls_resolve(1)
            jordan neutral "Fair. The city earned it tonight."
        "Hand it back. You'd rather just watch.":
            $ ls_resolve(2)
            jordan sad "Oh. Okay. Sure."
            "They shoot the rest alone. It's quieter than before."
    return

# Rank 7: The Proposal
label jordan_rank7:
    jordan neutral "Kiln & Co. wants to give me their back room for a show. One month. My show. My photos. Not the ones I think people want."
    jordan "Problem: I have to pick thirty. Out of four thousand. And write an artist statement. I hate artist statements. They're lies with fonts."
    menu:
        "Don't write a statement. Write a list of the people in the photos.":
            $ ls_resolve(0)
            jordan happy "...Names. Where it was taken. What they were doing. Nothing else."
            jordan "That's not a statement. That's a guest list. That's perfect."
        "Pick your thirty favorites and stop overthinking.":
            $ ls_resolve(1)
            jordan neutral "My thirty favorites are all the plant guy. That's not a show. That's a restraining order."
        "Just use AI to write the statement.":
            $ ls_resolve(2)
            jordan sad "I'm going to pretend you didn't say that. Out of love."
        "💗 Thirty photos. Can one of them be the one you won't show me?" if ls_show(3):
            $ ls_resolve(3)
            jordan blush "...You noticed that. Of course you noticed that."
            jordan happy "Maybe. If it's the last one on the wall. Where you have to walk the whole show to get to it."
    return

# Rank 8: The Walk
label jordan_rank8:
    "Jordan's mom is visiting. You're all three in Old Harbor. Jordan's mom is holding the camera, horrified."
    "Jordan's mom" "I don't know what to take a picture OF. There's nothing here. It's a street."
    "Jordan looks at you. Help."
    menu:
        "Point out the plant guy in the window. Tell her to wait for 4:15.":
            $ ls_resolve(0)
            "4:15. The plant guy appears with his watering can. Jordan's mom takes the photo. Then she gasps."
            "Jordan's mom" "He does that every day? ...Jordan. Is this what you do? You wait for people to be beautiful?"
            jordan happy "...Yeah, Mom. That's what I do."
        "Tell her to photograph Jordan.":
            $ ls_resolve(1)
            "She does. Jordan squirms. It's a sweet photo, slightly blurry."
        "Tell her Jordan's really talented, she should be proud.":
            $ ls_resolve(2)
            "Jordan's mom" "I know they're talented. Talented doesn't pay rent."
            "Jordan stops talking for the rest of the walk."
    return

# Rank 9: Hanging the Show
label jordan_rank9:
    "Kiln & Co., the night before the opening. Twenty-nine photos are on the wall. One spot is empty."
    jordan neutral "I can't pick the last one. I've got two. One's the best photo I've ever taken. One's the most honest."
    "They hold up both. The first is the woman laughing at the bus stop. The second is you, on the warehouse roof, in the light."
    menu:
        "The honest one. Whatever it costs.":
            $ ls_resolve(0)
            jordan happy "...Yeah. Yeah, it was always going to be that one."
            "They hang it. They step back. They don't say anything for a long time."
        "The best one. It's a show. Lead with your strongest.":
            $ ls_resolve(1)
            jordan neutral "Strongest. Sure. That's what a professional would do."
        "Why not neither? Leave the space empty. Artsy.":
            $ ls_resolve(2)
            jordan sad "An empty space is a cop-out. I know. I've used it before."
        "💗 Hang the honest one. And let me stand next to it at the opening. As yours." if ls_show("confess"):
            $ ls_resolve("confess")
            jordan surprised "..."
            jordan happy "I've been taking pictures of you for eight months because I couldn't figure out how to say it."
            jordan blush "Yes. As mine. I'm going to need to retitle the show."
    return

# Rank 10: Harbor Light
label jordan_rank10:
    "Opening night of \"Harbor Light: Thirty People Who Didn't Know.\" The back room of Kiln & Co. is packed."
    "The plant guy came. He brought his whole family. He's pointing at his photo and telling everyone \"that's me.\""
    "Jordan's mom is in the corner, holding a wine glass, looking at every single photo. Twice."
    jordan neutral "Someone from the Harbor City Museum asked about acquiring three of them. Three. For the permanent collection."
    menu:
        "Turn the camera around one more time. Take Jordan's picture right now.":
            $ ls_resolve(0)
            "Click. They're laughing, crying a little, wine in hand, surrounded by everyone they ever noticed."
            jordan happy "Oh. That's what I look like happy. Huh."
        "Go tell your mom.":
            $ ls_resolve(1)
            "Jordan goes. Their mom hugs them for a long time. Over Jordan's shoulder, she mouths \"thank you\" at you."
        "You did it.":
            $ ls_resolve(2)
            jordan happy "Thirty-six frames. I used them all. One of them was you."
    return

# Hangout, from Rank 1
label jordan_hangout1:
    jordan neutral "See that guy? Third window up. He waters his plants at exactly 4:15 every day. I have forty pictures of him. He has no idea he's famous."
    return

# Hangout, from Rank 1
label jordan_hangout2:
    "Jordan hands you the camera. \"Just one frame. Don't think. Shoot.\" You shoot. They grin like you've passed a test."
    return

# Hangout, from Rank 1
label jordan_hangout3:
    jordan neutral "Phones are fine. But film makes you choose. Thirty-six frames. You have to actually mean it."
    return

# Hangout, from Rank 4
label jordan_hangout4:
    "They show you contact sheets on the hood of a car. You find yourself in three of them, laughing at something off frame."
    return

# Hangout, from Rank 4
label jordan_hangout5:
    jordan neutral "Gallery number ten said no today. I'm buying a bigger frame for it. That one deserves a big frame."
    return

# Hangout, from Rank 7
label jordan_hangout6:
    "You walk Old Harbor at dusk without the camera, for once. Jordan keeps framing things with their fingers anyway."
    return

# Hangout, from Rank 7
label jordan_hangout7:
    jordan neutral "My mom called. We talked for twenty minutes. Nobody said \"phase.\" I'm counting it as a win."
    return

# Moment: Jordan's zine launch (2029-07-21, evening)
label jordan_moment_jordan_zine:
    "A photocopied zine called PUDDLES, stapled by hand. Jordan is selling them out of a milk crate for three dollars."
    jordan neutral "You came! Page 14. Don't look at page 14. Okay, look."
    "Page 14 is you, upside down, in a puddle, the day you met. The caption says \"the right spot.\""
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: Harbor Light
label jordan_rank10_romance:
    $ ls_cg('jordan-rank10')
    "Opening night of \"Harbor Light: Thirty People Who Didn't Know, and One Who Did.\" The back room of Kiln & Co. is packed."
    "The plant guy came, with his whole family. Jordan's mom is in the corner, looking at every single photo. Twice."
    "At the end of the room, the last photo: you, on the warehouse roof, in the light. The card next to it just says your name."
    jordan blush "People keep asking who you are. I keep saying \"mine.\" I'm sorry. I'm not sorry."
    menu:
        "Take Jordan's hand. \"Yours.\"":
            $ ls_resolve(0)
            jordan happy "Okay. Okay. Somebody take a picture of this. No. Nobody. This one's just ours."
        "I love you, you know that?":
            $ ls_resolve(1)
            jordan happy "I know. It's in thirty-six frames. I love you too. That's in about four hundred."
        "Turn the camera around. One more.":
            $ ls_resolve(2)
            "Click. Two of you this time. It's blurry. It's perfect. It goes on the fridge, not the wall."
    return

# After the confession, if you flirted at least twice before
label jordan_confess_warm:
    jordan happy "You kept turning the camera around. Nobody does that unless they want to be seen back."
    return

# Confessing from the phone, after Rank 9
label jordan_confess_phone:
    "The darkroom in Jordan's closet. Red light. A photo of you floating in the tray, slowly appearing."
    jordan blush "You're quiet. You're never quiet in here. What's up?"
    mc "Hang the honest one. And let me stand next to it at the opening. As yours."
    jordan surprised "..."
    jordan blush "I've been taking pictures of you for eight months because I couldn't figure out how to say it."
    jordan "Yes. As mine. I'm going to need to retitle the show."
    return

# Milestone: the first date
label jordan_first:
    jordan blush "I took one photo tonight. You weren't looking. You'll see it when it's developed. It's good."
    return

# Milestone: the first kiss
label jordan_kiss:
    "Under the one streetlight in Old Harbor that flickers."
    jordan blush "I've been framing this shot in my head for months. Bad composition. Too close."
    $ ls_cg('jordan-kiss')
    "They close the gap anyway. Nobody photographs it. That's the point."
    return

# Milestone: a night together (fades to black)
label jordan_night:
    jordan blush "My place has a darkroom in the closet and the best light in the morning. Stay and see it."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('jordan-morning')
    "The morning light comes through the window exactly the way they promised. They don't reach for the camera. They reach for you."
    return

# Caught: they found out about [other_name]
label jordan_jealous:
    jordan angry "I take pictures for a living. I see things. I saw you with [other_name]."
    jordan "I've spent my whole life noticing what people aren't saying. Don't make me notice it with you."
    jordan sad "Just tell me what I'm looking at."
    return

# They end it
label jordan_breakup:
    jordan sad "I went through every photo of us. I can see it. Somewhere in the summer you stopped looking back at the camera."
    jordan "I think I'm done waiting for you to look up."
    return

# You end it
label jordan_dumped:
    jordan sad "Oh. Right."
    jordan "I'm going to go for a walk. A long one. I'll probably take some really good photos. Sad ones are always better."
    "They don't raise the camera once while you can see them."
    return

# Before a secret date
label jordan_secret:
    jordan neutral "You're with someone, right? I've seen you two. I don't want to be the thing outside the frame."
    return

# A date spot Jordan loves
label jordan_date_love:
    jordan happy "I didn't take a single photo. I didn't want to miss any of it."
    return

# A date spot Jordan hates
label jordan_date_hate:
    jordan sad "Inside, all night? I'm twitchy. There's a sunset happening somewhere without me."
    return

# Jordan's lines on the museum_night date
label jordan_date_museum_night:
    jordan neutral "My photos are going to be in here one day. I'm saying it out loud so it counts."
    return

# Jordan's lines on the riverwalk date
label jordan_date_riverwalk:
    jordan neutral "The light off the water does a thing at this time. Look. No, look at it, not at me. Okay, look at me."
    return

# Jordan's lines on the records_booth date
label jordan_date_records_booth:
    jordan happy "Album covers are the best photography nobody talks about."
    return

# Jordan's lines on any other date
label jordan_date_generic1:
    jordan neutral "I left the camera at home. On purpose. This is a big deal for me. Notice it."
    return

# Jordan's lines on any other date
label jordan_date_generic2:
    jordan blush "I brought the camera. I'm only going to take one photo. You'll know when."
    return
