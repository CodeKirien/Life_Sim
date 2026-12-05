# June Whitaker: The Gardener in 2B.
# Converted from the HTML version (the converter, tools/to_renpy.js, is in git history). This file is the source now.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Each label leaves the stage as it found it. Options call ls_resolve(...) the moment they're picked;
# the number is the option's position in the person's data file (game/lifesim/data/people/), so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: The Stairs
label june_rank1:
    "An older woman is halfway up the stairs with four grocery bags, breathing hard, absolutely refusing to stop."
    june neutral "Don't you dare offer to help. I've been carrying groceries since before your parents were born."
    "One of the bags is starting to tear."
    menu:
        "Wouldn't dream of it. I'll just walk next to you, very slowly, holding this one bag.":
            $ ls_resolve(0)
            june happy "...Cheeky. I like cheeky. June Whitaker, 2B. You can carry the bag with the eggs."
        "Let me get those for you.":
            $ ls_resolve(1)
            june neutral "Fine. Fine! Just the heavy ones. June. 2B."
        "Okay, good luck!":
            $ ls_resolve(2)
            "The bag tears on the next step. Oranges everywhere. She picks them up alone."
    return

# Rank 2: Tea in 2B
label june_rank2:
    "Apartment 2B is full of plants, pressed flowers in frames, and one very old armchair."
    june neutral "That chair was Walt's. My husband. Forty-one years. He's been gone six."
    june "I still make two cups of tea sometimes. Here, you can have his."
    menu:
        "Tell me about him.":
            $ ls_resolve(0)
            june happy "Oh, he was terrible at gardening. Wonderful at everything else."
            "She talks for an hour. You barely touch your tea."
        "I'm sorry for your loss.":
            $ ls_resolve(1)
            june neutral "Thank you, dear. It was a long time coming. Still came too soon."
        "Six years is a long time. Have you thought about dating?":
            $ ls_resolve(2)
            june sad "Hm. No. More tea?"
    return

# Rank 3: The Seed Story
label june_rank3:
    "June is explaining how she saved seeds from the same bean plant for thirty years."
    june neutral "...and in '94 the frost came early, so I wrapped every pod in newspaper, and... oh. Listen to me. I'm boring you."
    menu:
        "You're not. Keep going. What happened to the beans?":
            $ ls_resolve(0)
            june happy "They LIVED, dear. Every one. I still have their great-great-great-grandchildren in the freezer."
        "A little, but I like it.":
            $ ls_resolve(1)
            june neutral "Ha! Honest. Walt used to say the same thing."
        "Maybe a little. Anyway…":
            $ ls_resolve(2)
            june sad "Of course. Another time."
    return

# Rank 4: The Drawings
label june_rank4:
    "June pulls a wide, flat box from under the bed. Inside: hundreds of botanical illustrations, ink and watercolor."
    june neutral "I drew for field guides for twenty years. My hands aren't what they were."
    june "Would you... draw with me? It's nicer with two."
    menu:
        "I'd love to. Teach me how you do leaves.":
            $ ls_resolve(0)
            june happy "Leaves are easy. You just have to look at them longer than feels polite."
        "I'm not very good, but sure.":
            $ ls_resolve(1)
            june neutral "Good is overrated. Looking is everything."
        "These are amazing. You should sell them!":
            $ ls_resolve(2)
            june sad "Sell them? Oh, no. These are mine."
            "She closes the box a little sooner than you expected."
    return

# Rank 5: Again
label june_rank5:
    "June tells you about the fern she found in Oregon in 1983. Word for word, the same as two weeks ago."
    "She doesn't seem to know she's told you before. She's glowing, telling it."
    menu:
        "Listen to the whole story again, and ask about the part you liked.":
            $ ls_resolve(0)
            june happy "...Oh, you remember the moss? You've a good memory, dear."
            "You don't mention why."
        "Gently: \"I think you told me this one. I love it, though.\"":
            $ ls_resolve(1)
            june neutral "Did I? Oh. Well. It's a good one."
            "She laughs, but she's quiet for a while after."
        "\"You already told me this.\"":
            $ ls_resolve(2)
            june sad "...Did I."
            "She doesn't tell any more stories that afternoon."
    return

# Rank 6: The Name
label june_rank6:
    "You knock on 2B. June opens the door and looks at you for a long, careful moment."
    june neutral "Hello, dear, come in, come in, it's... oh."
    june "I know you. I know you. I just can't… your name isn't there."
    "Then it comes back to her, and she sits down hard in Walt's chair."
    june "That's the third time this month. With different things. Please don't pretend it isn't."
    menu:
        "It happened. I'm not going to pretend. Have you talked to a doctor?":
            $ ls_resolve(0)
            june happy "...No. I've been too frightened. Thank you for saying it plainly."
            june "Would you come with me? To the appointment?"
        "Everyone forgets names sometimes.":
            $ ls_resolve(1)
            june neutral "You're kind. But not like this, dear."
        "Don't worry about it, it was nothing.":
            $ ls_resolve(2)
            june sad "It wasn't nothing. I asked you not to pretend."
    return

# Rank 7: The Letter
label june_rank7:
    "A blank card on June's table. A pen she hasn't uncapped."
    june neutral "My son, Daniel. We haven't spoken in six years. We fought at Walt's funeral, about nothing, about everything."
    june "If my memory's going, I'd like to write to him while I still remember why I love him. Will you help me find the words?"
    menu:
        "Start with the beans. The ones you saved for thirty years. He'll remember them.":
            $ ls_resolve(0)
            june happy "...He planted the first ones with me. He was five. Oh, he'll remember."
            "She writes for an hour. You only help with the spelling."
        "Just tell him you miss him.":
            $ ls_resolve(1)
            june neutral "That's true. It's not enough, but it's true."
        "Six years is a long time. Maybe he's moved on.":
            $ ls_resolve(2)
            june sad "Maybe. I'd still like to try. I thought you'd understand."
    return

# Rank 8: The Diagnosis
label june_rank8:
    "The doctor's word is \"early.\" Early-stage. June repeats it on the bus home like she's trying to memorize it."
    june neutral "They said I should \"consider my living situation.\" They mean the stairs. And the garden. And the stove."
    june "I'm not ready to give up my plot. Is that foolish?"
    menu:
        "Not foolish. But you'll need help with it. Let me be the help.":
            $ ls_resolve(0)
            june happy "You'd do that? Every week?"
            "You would. She holds your hand the rest of the ride."
        "You should do whatever makes you happy.":
            $ ls_resolve(1)
            june neutral "That's a lovely thing to say and not a plan, dear."
        "Maybe it's time to let it go.":
            $ ls_resolve(2)
            june sad "Perhaps. Not today."
    return

# Rank 9: Daniel Writes Back
label june_rank9:
    "June meets you at her door, holding an envelope like it might fly away."
    june neutral "He wrote back. He's coming. Next month. With his daughter. I have a granddaughter, [player_name]. She's four."
    june "I want to give him something. A drawing of the garden, like I used to make. But my hands shake now. Will you draw it, and I'll tell you every leaf?"
    menu:
        "Yes. Tell me every leaf.":
            $ ls_resolve(0)
            "It takes three afternoons. She knows where every plant is with her eyes closed. You draw what she sees."
        "I'll try, but I'm not as good as you.":
            $ ls_resolve(1)
            june neutral "You don't have to be. You just have to look longer than feels polite."
        "Maybe a photo would be easier?":
            $ ls_resolve(2)
            june sad "A photo. Yes. That would be easier."
            "She sounds very tired."
    return

# Rank 10: The Plot
label june_rank10:
    "Daniel is taller than you expected and cries more than you expected. His daughter, Lily, immediately eats a tomato off the vine."
    "The drawing hangs in 2B, framed. Daniel stares at it for a long time."
    june neutral "Daniel's found a place near him with a garden and no stairs. I'll go in the fall. It's the right thing."
    june "Which means plot 14 needs a new gardener. I've already put your name on the waiting list. Well, I crossed off my name and wrote yours."
    "She presses her box of drawings into your hands."
    menu:
        "I'll take care of it. I promise.":
            $ ls_resolve(0)
            june happy "I know you will. You always looked longer than was polite."
        "I'm going to miss you so much.":
            $ ls_resolve(1)
            june happy "Then come visit. And bring me a Cherokee Purple. I'll pretend I don't cry."
        "I don't know if I'm ready.":
            $ ls_resolve(2)
            june happy "Nobody ever is, dear. The tomatoes don't care. They grow anyway."
    return

# Hangout, from Rank 1
label june_hangout1:
    june neutral "This is a tomato called Cherokee Purple. It looks like a bruise and tastes like summer. Like most good things."
    return

# Hangout, from Rank 1
label june_hangout2:
    "June pours tea and tells you about a fern she found in Oregon in 1983. She still has the pressed leaf."
    return

# Hangout, from Rank 1
label june_hangout3:
    june neutral "Walt, my husband, used to talk to the plants. I thought it was silly. Now I do it. Don't tell anyone."
    return

# Hangout, from Rank 4
label june_hangout4:
    "You draw side by side at her kitchen table. She corrects your leaves without looking at them."
    return

# Hangout, from Rank 4
label june_hangout5:
    june neutral "You're getting better, you know. Your lines have stopped apologizing."
    return

# Hangout, from Rank 7
label june_hangout6:
    june neutral "I wrote your name on the calendar, see? Thursday. So I won't forget. I'm allowed to need reminders."
    return

# Hangout, from Rank 7
label june_hangout7:
    "She shows you a new illustration: the garden, and a small figure in the corner who looks a lot like you."
    return

# Moment: Garden harvest festival (2029-09-15, morning)
label june_moment_june_harvest:
    "Long tables full of squash, peppers, and jars of jam with handwritten labels. June's plot wins \"Most Unusual Tomato.\""
    june neutral "Cherokee Purple. They said it looked \"diseased.\" It won anyway. Most good things do."
    return
