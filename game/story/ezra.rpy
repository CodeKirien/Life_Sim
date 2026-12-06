# Ezra Vance: The Ghostwriter.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Options call ls_resolve(...) the moment they're picked; the number is the option's position in
# game/lifesim/data/people/ezra.py, so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: Margins
label ezra_rank1:
    "Eastside Public Library. A man in a long black coat is reading the city's bestselling horror novel, \"The Hollow Tide.\" He's correcting it in pencil."
    "You lean over. He's crossed out a whole paragraph and written, in tiny neat letters: \"too much. trust the reader.\""
    ezra neutral "You're reading over my shoulder. That's either rude or the start of a ghost story."
    menu:
        "Is it a ghost story? Who's the ghost?":
            $ ls_resolve(0)
            ezra happy "...Good question. The best question. Most people ask how it ends."
            ezra neutral "Ezra. I'm the ghost. Professionally."
        "Isn't that a library book? You're writing in it.":
            $ ls_resolve(1)
            ezra neutral "In pencil. I'll erase it. Probably. The book deserves better, though."
        "Who are you to edit a bestseller?":
            $ ls_resolve(2)
            ezra neutral "Nobody. Exactly nobody."
            "He closes the book, and his face, and goes back to reading."
    return

# Rank 2: The Ghost
label ezra_rank2:
    "Ezra takes you up to his apartment above the closed bookshop in Old Harbor. It's all books and one typewriter."
    "On a shelf: six copies of \"The Hollow Tide\" and its sequels. All by Marlowe Graves, the famous horror author."
    ezra neutral "I wrote them. All six. He signs the contracts and does the tours. I get paid, and I don't exist."
    menu:
        "That's incredible. And incredibly lonely.":
            $ ls_resolve(0)
            ezra surprised "Lonely. ...Yes. Nobody's ever said lonely. They say \"wow\" and then \"is that legal.\""
            ezra neutral "It's legal. It's just quiet."
        "Is that even legal?":
            $ ls_resolve(1)
            ezra neutral "Very legal. Very common. Very well paid. Very... well. It's legal."
        "So he's the real author, then.":
            $ ls_resolve(2)
            ezra sad "That's what it says on the cover. So yes. I suppose that makes it true."
    return

# Rank 3: The Museum
label ezra_rank3:
    "Harbor City Museum, the maritime wing. Ezra stands in front of a ship's figurehead, a wooden woman with no face, for a long time."
    ezra neutral "This is where the first book came from. She washed up in 1891. Nobody knows what ship she came from. I gave her one."
    ezra "Marlowe calls her \"his muse\" in interviews. He's never been to this museum."
    menu:
        "Tell me the story you gave her. Your version.":
            $ ls_resolve(0)
            "He tells it quietly. It's not the one in the book. It's sadder, and kinder. There's a whole chapter he says got cut."
            ezra happy "You're the first person who's heard that version. I like that it's you."
        "She's beautiful. And very creepy.":
            $ ls_resolve(1)
            ezra neutral "That's the whole trick. Beautiful, and something's wrong with it."
        "Kind of morbid to hang out with a figurehead.":
            $ ls_resolve(2)
            ezra neutral "Kind of morbid to write horror. It's all morbid. That's where the light shows up best."
    return

# Rank 4: His Own
label ezra_rank4:
    "Ezra hands you a stack of typed pages. No title. No name."
    ezra neutral "It's not for Marlowe. It's mine. Not horror. I don't know what it is. It's about a lighthouse keeper who stops being afraid of the dark."
    ezra "I've never shown anyone something with my name on it. Well. It doesn't have my name. That's the point. Read it, please."
    menu:
        "Read it all, right there. Then: \"Put your name on it.\"":
            $ ls_resolve(0)
            ezra surprised "My... name. On it."
            ezra blush "You read all of it. In one go. In front of me. Nobody does that. I had to look out the window."
        "It's good. It's different from the others.":
            $ ls_resolve(1)
            ezra neutral "Different good or different bad? ...Don't answer. I'll decide on my own."
        "It's nice, but your horror stuff is better.":
            $ ls_resolve(2)
            ezra sad "That's what he'd say. That's what I'm afraid of."
    return

# Rank 5: The Deadline
label ezra_rank5:
    "Marlowe wants book seven by March. Ezra's been staring at the typewriter for three weeks. No pages."
    ezra neutral "I can't write him another nightmare. Every time I start, I write the lighthouse instead."
    ezra sad "If I miss the deadline, he finds another ghost. I lose the only work I've ever had."
    menu:
        "Write the lighthouse. Finish it. Then decide.":
            $ ls_resolve(0)
            ezra surprised "Finish my own book... first. Before his."
            "He writes forty pages that week. He reads you every one of them over the phone, late, in that low voice."
        "Can you write both at the same time?":
            $ ls_resolve(1)
            ezra neutral "Maybe. Night for him, day for me. I'll stop sleeping. I'm good at not sleeping."
        "Just write the horror. It pays the bills.":
            $ ls_resolve(2)
            ezra sad "It does. You're right. It does pay them."
        "💗 Write the lighthouse. Read it to me. I could listen to you all night." if ls_show(3):
            $ ls_resolve(3)
            ezra blush "All night. Careful. I'm a writer. I'll take that literally."
            "He does. You fall asleep on the phone at four, listening. He keeps reading anyway."
    return

# Rank 6: The Reading
label ezra_rank6:
    "The library is hosting a local writers' night. Ezra's signed up to read. Under his own name. Fifteen people in folding chairs."
    "He reads the first chapter of the lighthouse. His voice shakes for one page, then it doesn't."
    ezra neutral "Fifteen people. Fifteen. Marlowe reads to fifteen hundred. These are the first fifteen who know my name."
    menu:
        "Fifteen people who'll remember your name. That's better.":
            $ ls_resolve(0)
            ezra happy "...Better. Yes. I believe you. I'm surprised that I believe you."
        "You read beautifully. Do audiobooks.":
            $ ls_resolve(1)
            ezra neutral "Audiobooks. Hm. That's a thought. You're full of thoughts."
        "Only fifteen? That's kind of sad.":
            $ ls_resolve(2)
            ezra sad "It is, I suppose. I didn't think so until right now."
    return

# Rank 7: Marlowe
label ezra_rank7:
    "Marlowe Graves is in town. He wants to meet Ezra for lunch to \"discuss book seven.\" Ezra has never met him in person."
    ezra neutral "Six books. Seven years. And I've never been in a room with him. I don't know what to say."
    ezra "Would you come? You can sit at the bar. I just want to look up and see someone who knows I'm real."
    menu:
        "I'll be at the bar. And if he's awful, I'll spill a drink on him.":
            $ ls_resolve(0)
            "Marlowe is charming and vague and calls the books \"ours.\" Ezra looks over at you once. Then he tells Marlowe he's done. After book seven, he's done."
            ezra happy "I said it. I said it out loud. You didn't even have to spill anything."
        "I'll come. Just be honest with him.":
            $ ls_resolve(1)
            "You watch from the bar. Ezra says almost nothing. On the way out he says, \"next time.\" He means it, you think."
        "I don't think I should be there.":
            $ ls_resolve(2)
            ezra sad "No. Of course. It's my business. I'll manage."
        "💗 I'll be there. I want to see the man who gets credit for your work. Then I want to take you somewhere he can't follow." if ls_show(3):
            $ ls_resolve(3)
            ezra blush "Somewhere he can't follow. You're very dramatic. I like it. I'm a horror writer, I'm allowed to like it."
            "After the lunch, you walk him to the riverwalk. He's quiet for a long time. Then he takes your hand, like it's a decision."
    return

# Rank 8: Book Seven
label ezra_rank8:
    "Ezra finished book seven for Marlowe. It's the best one. He knows it. He also put something in it."
    ezra neutral "Chapter twelve. The first letter of every paragraph. It spells EZRA VANCE WROTE THIS."
    ezra "It's petty. It's childish. It's in the final draft. Do I leave it in?"
    menu:
        "Take it out. Then put your name on the cover of your own book instead.":
            $ ls_resolve(0)
            ezra neutral "...Take it out. Win properly. Not in a hidden acrostic."
            ezra happy "You're right. He gets his ghost. Then I get my name. Clean. Okay."
        "Leave it. Someone will find it someday.":
            $ ls_resolve(1)
            ezra neutral "Someday. I'll be dead. It'll be a great anecdote at my funeral."
        "That could get you sued.":
            $ ls_resolve(2)
            ezra neutral "Yes. I'm aware of the law. Thank you."
    return

# Rank 9: The Lighthouse
label ezra_rank9:
    "A small publisher wants the lighthouse book. Ezra's name on the cover. A small advance. Very small."
    ezra neutral "It's a tenth of what Marlowe pays. And nobody knows who I am. It might sell four hundred copies."
    ezra "I've written a dedication. I haven't shown it to anyone. I don't know if I'm allowed to use it."
    menu:
        "Use it. Whatever it says. It's yours.":
            $ ls_resolve(0)
            ezra happy "Mine. Yes. Everything with my name on it is mine now. That's new. It's terrifying. It's good."
        "Four hundred copies is a start.":
            $ ls_resolve(1)
            ezra neutral "It's a start. I'll buy forty myself. I'll leave them in bus stations like a madman."
        "Are you sure you can afford it?":
            $ ls_resolve(2)
            ezra sad "No. I'm not sure at all. Thank you for reminding me."
        "💗 Ezra, whatever the dedication says, I hope it's to someone who loves you. I'd like to be that someone." if ls_show("confess"):
            $ ls_resolve("confess")
            ezra surprised "You... I'm. Words are my job. I don't have any."
            ezra blush "The dedication says \"for the first person who read over my shoulder.\" It's been you since the first page."
            ezra happy "Yes. Obviously yes. In every language I know."
    return

# Rank 10: The Name
label ezra_rank10:
    "The lighthouse book comes out on a Tuesday. Ezra's name is on the cover. The bookshop below his apartment opens its doors for one night, just for the launch."
    "Forty people come. Fifteen of them are the folding-chair fifteen. One of them is a librarian who cries."
    ezra happy "My name. On a spine. In a shop. I keep touching it to make sure it's real."
    menu:
        "It's real. You're real.":
            $ ls_resolve(0)
            ezra happy "I'm real. Seven ghosts and one real book. That's a good ratio, finally."
        "Sign mine?":
            $ ls_resolve(1)
            ezra happy "You're the first. You're always the first, aren't you."
        "Marlowe sent flowers.":
            $ ls_resolve(2)
            ezra neutral "He did. Black lilies. \"Congratulations, ghost.\" Honestly? It's the nicest thing he's ever done."
    return

# Hangout, from Rank 1
label ezra_hangout1:
    ezra neutral "The best horror is when nothing happens. A door that should be closed is open. That's the whole story. Your brain does the rest."
    return

# Hangout, from Rank 1
label ezra_hangout2:
    "Ezra reads you the worst first lines in literary history. He does voices. He's alarmingly good at voices."
    return

# Hangout, from Rank 1
label ezra_hangout3:
    ezra neutral "I wear black because I own seven of the same coat. Decision fatigue. Also it looks very good. Both."
    return

# Hangout, from Rank 4
label ezra_hangout4:
    ezra happy "I wrote a whole chapter today and nobody died in it. I'm out of practice. It felt wonderful."
    return

# Hangout, from Rank 4
label ezra_hangout5:
    "You walk through Old Harbor at night and he tells you which buildings are haunted. All of them, apparently. He's very sure."
    return

# Hangout, from Rank 7
label ezra_hangout6:
    ezra neutral "I've started signing my emails with my real name. It took me twenty minutes to send the first one."
    return

# Hangout, from Rank 7
label ezra_hangout7:
    ezra blush "I used to write in the dark because nobody could see me. I write by the window now. In case you walk by."
    return

# Moment: Ezra's first reading (2030-02-05, evening)
label ezra_moment_ezra_reading:
    "The library's back room. Folding chairs. Ezra's name on a handwritten sign. He reads a chapter without looking up once."
    ezra happy "You came. I could hear you breathing in the third row. Not in a horror way. In a good way."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: The Name
label ezra_rank10_romance:
    $ ls_cg('ezra-rank10')
    "The lighthouse book comes out on a Tuesday. Ezra's name is on the cover. The bookshop opens for one night, just for the launch."
    "He reads the dedication aloud to the room. \"For [player_name], who read over my shoulder, and stayed.\""
    ezra blush "I'm told people don't usually read the dedication at the launch. I wanted everyone to hear it."
    menu:
        "I love you. In every language you know.":
            $ ls_resolve(0)
            ezra blush "I love you. That's English. I'll do the other six later. Privately."
        "You read it out loud. To forty people.":
            $ ls_resolve(1)
            ezra happy "Forty-one. You count. You count the most."
        "Sign mine. Write something embarrassing.":
            $ ls_resolve(2)
            "He writes for a full minute. You're not allowed to read it until you get home. You read it in the shop. He watches you blush."
    return

# After the confession, if you flirted at least twice before
label ezra_confess_warm:
    ezra blush "You fell asleep listening to me read. And you walked me to the river after Marlowe. I'm a writer. I notice when the plot turns."
    return

# Confessing from the phone, after Rank 9
label ezra_confess_phone:
    "The bookshop, closed, the lights low. Ezra's at the typewriter."
    ezra neutral "You said you wanted to say something in person. I'm braced. I'm always braced. Go on."
    mc "Ezra, whatever the dedication says, I hope it's to someone who loves you. I'd like to be that someone."
    ezra surprised "You... I'm. Words are my job. I don't have any."
    ezra blush "The dedication says \"for the first person who read over my shoulder.\" It's been you since the first page."
    return

# Milestone: the first date
label ezra_first:
    ezra blush "That was our first date. I'm going to write it down. Then I'm going to cross out every adjective. It doesn't need them."
    return

# Milestone: the first kiss
label ezra_kiss:
    "The bookshop, after close. He's showing you the first edition he keeps under the counter. His hands are careful. His voice is very low."
    ezra blush "In a horror novel, this is the part where something goes wrong."
    $ ls_cg('ezra-kiss')
    "Nothing goes wrong."
    return

# Milestone: a night together (fades to black)
label ezra_night:
    ezra blush "It's late. It's raining. In my line of work, that's when people stay. I'd like you to stay."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('ezra-morning')
    "Morning. He's at the typewriter in a gray sweater, the first non-black thing you've seen him in. He's writing very fast, and smiling."
    return

# Caught: they found out about [other_name]
label ezra_jealous:
    ezra neutral "I saw you with [other_name]. I'm used to being the person nobody sees. I didn't think I'd be that with you."
    ezra angry "I've been a ghost long enough. I won't be one here."
    return

# They end it
label ezra_breakup:
    ezra sad "I think I need to go back to being a ghost for a while. I know how to do it. It doesn't hurt. Not like this."
    return

# You end it
label ezra_dumped:
    ezra sad "Ah."
    ezra "That's... a quiet ending. I always liked quiet endings in other people's books."
    return

# Before a secret date
label ezra_secret:
    ezra neutral "Aren't you with someone? I've spent seven years being a secret. I'm not doing it again."
    return

# A date spot Ezra loves
label ezra_date_love:
    ezra happy "This is perfect. I'd put it in a book. I won't. It's ours."
    return

# A date spot Ezra hates
label ezra_date_hate:
    ezra sad "It's loud and bright and someone stepped on my coat. I'm smiling. This is my smile. I know it doesn't look like it."
    return

# Ezra's lines on the museum_night date
label ezra_date_museum_night:
    ezra happy "The figurehead's lit up at night. Come say hello. She's an old friend. She'll like you."
    return

# Ezra's lines on the riverwalk date
label ezra_date_riverwalk:
    ezra neutral "The river at night. Fog off the water. If I wrote this, I'd add a ghost. I don't need to. I have you."
    return

# Ezra's lines on the stargaze date
label ezra_date_stargaze:
    ezra neutral "I've written a hundred skies. None of them had you under them. Revising all of them, effective immediately."
    return

# Ezra's lines on any other date
label ezra_date_generic1:
    ezra neutral "I brought a book. Not to read. Just in case the conversation runs out. It won't. But in case."
    return

# Ezra's lines on any other date
label ezra_date_generic2:
    ezra blush "I wore the other black coat. It's very slightly blacker. This is a special occasion."
    return
