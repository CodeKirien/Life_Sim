# Minh Le: The Fix-It Kid.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Options call ls_resolve(...) the moment they're picked; the number is the option's position in
# game/lifesim/data/people/minh.py, so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: The Stall
label minh_rank1:
    "Night Market Row, almost midnight. A tiny stall between the dumplings and the phone cases: LE FAMILY REPAIR. A guy with green-tipped hair is fixing a screen with tweezers."
    minh neutral "Cracked? Water? Dropped it in a toilet? No judgment. Thirty percent of my customers dropped it in a toilet."
    menu:
        "Just looking. That's incredibly precise work.":
            $ ls_resolve(0)
            minh surprised "Oh. Nobody watches. Most people stare at their own phone while I fix their phone."
            minh happy "I'm Minh. Pull up a crate. You can hold the tiny screwdriver."
        "Do you have a charger I can borrow?":
            $ ls_resolve(1)
            minh neutral "Sure. Lightning, USB-C, or the weird one nobody uses anymore? I have all of them."
        "Isn't it a little late to be working?":
            $ ls_resolve(2)
            minh sad "Yeah. It's always a little late."
    return

# Rank 2: 3 A.M.
label minh_rank2:
    "Minh told you to tune in to the campus radio at 3 a.m. You set an alarm. You're not sure why."
    "\"This is Night Shift. It's 3 a.m. If you're listening, you're either studying, or sad, or both. Here's a song for both.\""
    "The next day, at the stall, he looks very tired and very hopeful."
    minh neutral "Did you... I mean, I know nobody listens. It's fine."
    menu:
        "I listened. The song for both was perfect.":
            $ ls_resolve(0)
            minh happy "You LISTENED? At three? Okay. Okay, that's... I'm going to play you another one tonight."
        "I fell asleep halfway, sorry.":
            $ ls_resolve(1)
            minh neutral "That's kind of the point. I'm a very expensive lullaby."
        "Why would anyone be up at 3 a.m.?":
            $ ls_resolve(2)
            minh sad "Lots of people. Me, mostly."
    return

# Rank 3: Skipping
label minh_rank3:
    "Harbor University, a lecture hall. Minh is asleep with his face on his laptop. The professor is calling his name."
    "After, in the hallway:"
    minh neutral "I'm failing Algorithms. I'm at the stall until two. Then the show. Then I sleep for three hours. Then I'm here, sleeping."
    minh "My dad's back is bad. If I'm not at the stall, nobody is. If nobody is, we lose the spot."
    menu:
        "That's too much for one person. What would help? Really.":
            $ ls_resolve(0)
            minh surprised "Help? I don't... nobody's asked that. Uh."
            minh neutral "Honestly? Someone to quiz me on Algorithms while I fix screens. Two things at once. I'm good at two things at once."
        "Can you drop the radio show?":
            $ ls_resolve(1)
            minh sad "That's the only part that's mine. I could. I don't want to."
        "Maybe you're just not cut out for CS.":
            $ ls_resolve(2)
            minh angry "I'm cut out for it. I'm just cut into too many pieces."
    return

# Rank 4: Study Shift
label minh_rank4:
    "The stall, Friday night. You've brought flashcards. Minh solders a charging port and answers out loud."
    minh neutral "Big O of quicksort, average case: n log n. Worst case: n squared. Worst case is also my life."
    menu:
        "Correct. Next one. You're getting faster.":
            $ ls_resolve(0)
            "Forty cards. He gets thirty-six. The customer waiting for her phone gets two right by accident."
            minh happy "I think I learned more tonight than all semester. Is it the flashcards or is it you? Don't answer."
        "Can we take a break? This is a lot.":
            $ ls_resolve(1)
            minh neutral "Sure. Yeah. I'll fix this, you eat a dumpling. Break."
        "You're getting most of these wrong.":
            $ ls_resolve(2)
            minh sad "I know. I know I am. That's why I asked you."
    return

# Rank 5: The Hackathon
label minh_rank5:
    "The campus hackathon. Twenty-four hours, teams of two. Minh's partner dropped out. He's alone at a table with three energy drinks."
    minh neutral "I want to build a booking app for the stall. So people can reserve repairs. So my dad doesn't have to stand there all night waiting."
    menu:
        "Be his partner. \"I can't code. I can test, and I can bring food.\"":
            $ ls_resolve(0)
            "You test everything. You break it eleven times. He fixes it twelve. At hour twenty, it works."
            minh happy "Third place. THIRD. We won a gift card. To the dining hall. I don't care. Third!"
        "Cheer him on from the side.":
            $ ls_resolve(1)
            "He finishes it alone, barely. It mostly works. He's too tired to be happy until the next day."
        "An app won't fix your dad's back.":
            $ ls_resolve(2)
            minh sad "No. But it might mean he sits down more. That's what I'm trying to fix."
        "💗 Be his partner. \"Twenty-four hours with you? I've had worse offers.\"" if ls_show(3):
            $ ls_resolve(3)
            minh blush "Is that... are you flirting at a hackathon? Nobody flirts at a hackathon. It's a lot of hoodies."
            "Around hour nineteen, he falls asleep on your shoulder. You let him. The app finishes compiling without him."
    return

# Rank 6: Dad
label minh_rank6:
    "Minh's dad is at the stall tonight. He's slower than Minh, gentler, and he calls every phone \"she.\""
    "When Minh's out getting parts, his dad leans over."
    "\"He sleeps in class. I know. He thinks I don't know. I'm his father. I know everything.\""
    menu:
        "He's trying to protect you. He loves this place.":
            $ ls_resolve(0)
            "His dad nods slowly. \"I want him to love something else more. Something for him.\" He looks at you for a long moment. \"Maybe he's starting.\""
        "You should talk to him about it.":
            $ ls_resolve(1)
            "\"Talk? We are not a talking family. We are a fixing family.\" He shrugs. \"But maybe.\""
        "Maybe you should close the stall.":
            $ ls_resolve(2)
            "His dad goes quiet. \"Twenty years. It's not a stall. It's a promise.\" He goes back to the phone."
    return

# Rank 7: The App
label minh_rank7:
    "Minh's booking app is live. Forty repairs booked the first week. His dad has started sitting down."
    minh neutral "A startup accelerator saw it at the hackathon. They want me for a summer program. In Seattle. Twelve weeks."
    minh sad "Twelve weeks away from the stall. From the show. From... everything."
    menu:
        "The app means the stall runs without you standing there. That was the point.":
            $ ls_resolve(0)
            minh surprised "...Oh. Huh. I built a thing so I could leave. And I didn't even notice."
            minh happy "I'm going to tell my dad. He's going to pretend not to understand. And then he's going to be proud."
        "Twelve weeks isn't that long.":
            $ ls_resolve(1)
            minh neutral "It's eighty-four three a.m.s. That's long."
        "You can't leave your dad.":
            $ ls_resolve(2)
            minh sad "Yeah. I know. That's what I keep telling myself."
        "💗 Go. I'll listen to the show every night. Even if someone else is hosting." if ls_show(3):
            $ ls_resolve(3)
            minh blush "You'd listen. At three. For twelve weeks. For me."
            minh happy "Okay. I'm going to record one for you before I go. Just for you. Don't share it. It's embarrassing. It's going to be so embarrassing."
    return

# Rank 8: The Talk
label minh_rank8:
    "Minh told his dad about Seattle. His dad said nothing. Then he stopped speaking to him for three days."
    minh sad "He's not mad. He's scared. He just... does scared like mad."
    minh neutral "I don't know how to talk to him. I can fix a motherboard blindfolded and I can't say \"I love you\" to my dad."
    menu:
        "Fix something together. You don't have to talk. Just sit next to him.":
            $ ls_resolve(0)
            "That night, Minh and his dad replace a screen together, side by side, not talking. At the end, his dad says, \"Seattle has bad weather. Take a jacket.\""
            minh happy "That's my dad saying yes. That's a whole speech. That's the biggest speech he's ever made."
        "Write him a letter.":
            $ ls_resolve(1)
            minh neutral "A letter. Okay. I'll try. My handwriting is terrible. He'll understand that, at least."
        "He'll get over it.":
            $ ls_resolve(2)
            minh sad "He's never gotten over anything. He just puts it in a drawer."
    return

# Rank 9: Last Show
label minh_rank9:
    "Minh's last Night Shift before Seattle. He's asked you to come to the studio. A tiny room with one microphone and a broken chair."
    minh neutral "Last song. I have to pick the last song. I've been thinking about it for a month."
    minh "Every song I play at 3 a.m. is for somebody. I need this one to be for the right person."
    menu:
        "Play the song for both. Studying and sad. Like the first one I heard.":
            $ ls_resolve(0)
            minh happy "...The first one. Full circle. You remembered."
        "Play something for your dad.":
            $ ls_resolve(1)
            minh neutral "He doesn't listen. ...He might, though. Okay."
        "Play something upbeat. It's not a funeral.":
            $ ls_resolve(2)
            minh sad "Kind of feels like one. A small one."
        "💗 Minh, play it for me. I want to be the right person. Not just at 3 a.m." if ls_show("confess"):
            $ ls_resolve("confess")
            minh surprised "For... you. As in. You."
            minh blush "I've been playing them for you since you said you listened. Every single one. I didn't know how to say it except on the radio."
            minh happy "\"This next one is for someone. They know who they are.\" ...Yes. To you. Yes."
    return

# Rank 10: Night Shift
label minh_rank10:
    "September. Minh's back from Seattle with a tan he says is from screens. The stall has a new sign and a booking QR code. His dad has a chair now."
    "At 3 a.m., the radio comes on. \"This is Night Shift. I'm back. This one is for the person who stayed up.\""
    "In the morning, there's a text: \"did you listen?\""
    menu:
        "Every single night.":
            $ ls_resolve(0)
            minh happy "Every night. Even when it was the substitute? He was SO boring. You're a hero."
        "Welcome back, Night Shift.":
            $ ls_resolve(1)
            minh happy "Good to be back. Weird to sleep in my own bed. I'm not going to sleep in it. I have a show."
        "Your dad's sitting down. In a chair. At the stall.":
            $ ls_resolve(2)
            minh happy "He says it's a throne. He's the king of phones. I'm the prince. It's unbearable. I love it."
    return

# Hangout, from Rank 1
label minh_hangout1:
    minh neutral "You can tell everything about a person from their phone case. Yours says \"responsible but chaotic.\" Close?"
    return

# Hangout, from Rank 1
label minh_hangout2:
    "Minh fixes your cracked screen for free. He refuses money. He accepts one dumpling."
    return

# Hangout, from Rank 1
label minh_hangout3:
    minh neutral "Horror movies are the only movies I don't fall asleep in. Adrenaline. Want to watch one? It's three hours long. I'll still be awake."
    return

# Hangout, from Rank 4
label minh_hangout4:
    minh happy "Got a B on the Algorithms midterm. A B! From a D! Your flashcards are basically a scholarship."
    return

# Hangout, from Rank 4
label minh_hangout5:
    "At Spin Cycle, Minh buys a broken record player for two dollars. By the time you leave, he's fixed it on the counter."
    return

# Hangout, from Rank 7
label minh_hangout6:
    minh neutral "Dad asked me how the app works. Then he asked me to show him again. Then again. I think he just wants to talk to me."
    return

# Hangout, from Rank 7
label minh_hangout7:
    minh blush "I sleep better now. Like, six hours. I don't know why. I mean, I know why. It's you. I'm saying it's you."
    return

# Moment: The campus hackathon (2029-11-17, afternoon)
label minh_moment_minh_hackathon:
    "The hackathon demo hall. Minh's booking app is on the big screen. He doesn't stutter once."
    minh happy "You came to the demo! Nobody comes to the demo. People come for the free pizza. You came for the demo."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: Night Shift
label minh_rank10_romance:
    $ ls_cg('minh-rank10')
    "September. Minh's back from Seattle. He comes straight from the airport to your door, with a suitcase and no sleep."
    "That night at 3 a.m. he takes you into the tiny studio and sits you in the broken chair."
    minh blush "\"This is Night Shift. I'm back. Tonight, for the first time, I'm not alone in here.\""
    minh blush "\"This one's for [player_name]. Who I love. On the radio. Where everyone can hear. Hi, Dad.\""
    menu:
        "Lean into the mic. \"I love you too. Hi, Mr. Le.\"":
            $ ls_resolve(0)
            minh happy "Oh no. He's going to call in. He's never called in. ...The phone's ringing. It's him."
        "You said it on air.":
            $ ls_resolve(1)
            minh happy "Twelve people heard it. Thirteen. My dad's probably recording it."
        "Kiss him. Dead air.":
            $ ls_resolve(2)
            "Four seconds of silence on the campus radio. It's the best part of the show."
    return

# After the confession, if you flirted at least twice before
label minh_confess_warm:
    minh blush "You fell asleep on my... no, I fell asleep on you. At the hackathon. And then you said you'd listen every night. I'm slow, but I'm not THAT slow."
    return

# Confessing from the phone, after Rank 9
label minh_confess_phone:
    "The tiny studio, 2:58 a.m. Minh is cueing up the last song."
    minh neutral "You said you wanted to tell me something. You have two minutes. Then I'm live."
    mc "Minh, play it for me. I want to be the right person. Not just at 3 a.m."
    minh surprised "For... you. As in. You."
    minh blush "I've been playing them for you since you said you listened. Every single one. I didn't know how to say it except on the radio."
    return

# Milestone: the first date
label minh_first:
    minh blush "First date. I didn't fall asleep. I didn't even yawn. That's how you know it's serious."
    return

# Milestone: the first kiss
label minh_kiss:
    "The stall, after close. He's showing you how to replace a battery, very carefully, with your hands under his."
    minh blush "Steady. Steady. You're shaking. I'm shaking. Okay, we're both shaking."
    $ ls_cg('minh-kiss')
    "The battery clicks in. Neither of you notices."
    return

# Milestone: a night together (fades to black)
label minh_night:
    minh blush "So, I don't have a show tonight. First night off in two years. And I don't want to sleep. I mean. I don't want to sleep alone. That came out right. I think."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('minh-morning')
    "Morning. Actual morning, with sun. Minh is asleep, deeply, for the first time you've ever seen. You let him sleep until noon."
    return

# Caught: they found out about [other_name]
label minh_jealous:
    minh sad "I saw you with [other_name]. At the market. Everyone comes to the market eventually."
    minh angry "I'm really good at finding what's broken. I didn't want to find this."
    return

# They end it
label minh_breakup:
    minh sad "I think I need to go back to being awake by myself. It was easier. It was worse, but it was easier."
    return

# You end it
label minh_dumped:
    minh sad "Oh. Okay. That's. Okay."
    minh "I'm going to play a sad song tonight. Don't listen to it. Or do. I don't know."
    return

# Before a secret date
label minh_secret:
    minh neutral "Aren't you seeing someone? I fix things. I don't want to be the thing someone has to fix."
    return

# A date spot Minh loves
label minh_date_love:
    minh happy "This is so good. Best date. Five stars. I'd leave a review. Can I leave a review? Where's the app."
    return

# A date spot Minh hates
label minh_date_hate:
    minh sad "I've fallen nine times. I've counted. I'm good at counting and very bad at ice."
    return

# Minh's lines on the nightmarket date
label minh_date_nightmarket:
    minh happy "On a date at my own stall's market! Wave at my dad. He's pretending not to look. He's looking."
    return

# Minh's lines on the records_booth date
label minh_date_records_booth:
    minh neutral "I fixed half the turntables in here. The owner gives me a discount. Today it's a date discount. I made that up."
    return

# Minh's lines on the stargaze date
label minh_date_stargaze:
    minh neutral "This is like the show but with no microphone. Just us and the dark. It's my favorite hour."
    return

# Minh's lines on any other date
label minh_date_generic1:
    minh neutral "I left my phone at home. Me. The phone guy. That's how much I want to pay attention."
    return

# Minh's lines on any other date
label minh_date_generic2:
    minh blush "I slept eight hours to be awake for this. Eight. I've never felt so powerful."
    return
