# Nora Bell: The Florist.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Options call ls_resolve(...) the moment they're picked; the number is the option's position in
# game/lifesim/data/people/nora.py, so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: The Tomatoes
label nora_rank1:
    "Larkspur Community Garden, early. A woman in an oversized cream sweater is kneeling in a plot, whispering to tomato plants."
    nora neutral "...You're doing so well. Look at you. So red."
    "She turns, sees you, and goes pink to the ears."
    nora surprised "Oh no. You heard that. I'm not. I don't. They grow better. There's a study."
    menu:
        "Kneel down. \"What's the study? Do they like compliments specifically?\"":
            $ ls_resolve(0)
            nora happy "...They like voices. Vibrations. But compliments feel nicer. For me, I mean. Not the tomatoes."
            nora neutral "I'm Nora. These are... Brandywines. That's their name. Not mine. I'm Nora."
        "They look great. Keep talking to them.":
            $ ls_resolve(1)
            nora neutral "Thank you. I will. I mean. Not right now. Later. When you're gone."
        "That's a little weird, isn't it?":
            $ ls_resolve(2)
            nora sad "Yes. Sorry. I'll... be quiet."
            "She goes back to weeding with her head down."
    return

# Rank 2: Bell & Bloom
label nora_rank2:
    "Bell & Bloom, a narrow flower shop on Larkspur Street. It smells like eucalyptus. Nora's behind the counter. A customer walks in. Nora hides behind a bucket of lilies."
    "The customer leaves without buying anything. Nora comes out."
    nora sad "I do that. I don't know why. I can arrange anything. I just can't say \"hello, can I help you.\""
    menu:
        "Next customer, I'll stand next to you. You just smile. I'll say hello.":
            $ ls_resolve(0)
            "The next customer wants roses. You say hello. Nora says, very quietly, \"for an anniversary?\" It is. She makes something extraordinary. The customer comes back to say thank you."
            nora happy "She came back. Nobody comes back."
        "Maybe put up a sign? \"Ring bell for help.\"":
            $ ls_resolve(1)
            nora neutral "A bell. That's... actually good. Then they ask first. Then I just answer."
        "That's bad for business, Nora.":
            $ ls_resolve(2)
            nora sad "I know. I really, really know."
    return

# Rank 3: Grandma
label nora_rank3:
    "Nora shows you a photo pinned behind the register. An old woman laughing, covered in pollen."
    nora neutral "My grandmother. She ran the shop for forty years. She talked to every customer. She knew everyone's anniversary. She died last spring."
    nora sad "She left it to me. I think she thought I'd grow into it. I haven't."
    menu:
        "You've kept it open a whole year. That's growing.":
            $ ls_resolve(0)
            nora surprised "...A year. I hadn't counted. I just kept opening the door every morning."
            nora happy "That's something, isn't it. That's a little something."
        "She sounds amazing. You must miss her.":
            $ ls_resolve(1)
            nora sad "Every day. The shop still smells like her. That's why I can't leave."
        "Maybe the shop isn't your thing.":
            $ ls_resolve(2)
            nora sad "It's the only thing I have left of her. So it has to be."
    return

# Rank 4: The Rent
label nora_rank4:
    "A letter on the counter. The landlord's raising the rent in June. Thirty percent."
    nora neutral "I've done the math four times. I can't make it. Not with how many people walk past."
    nora sad "I'm going to lose it. The last thing she gave me."
    menu:
        "Then we get more people to walk in. Let's make a plan.":
            $ ls_resolve(0)
            nora surprised "A plan. With... with you?"
            "You make a list on the back of the letter. Classes. Weddings. A window display. Nora adds one thing at the bottom: \"talk to people.\" She underlines it twice."
        "Maybe ask the landlord to negotiate?":
            $ ls_resolve(1)
            nora neutral "I could. I'd have to talk to him. On the phone. ...I'll write a letter."
        "Could you move somewhere cheaper?":
            $ ls_resolve(2)
            nora sad "It wouldn't be her shop anymore. It'd just be a shop."
    return

# Rank 5: The Window
label nora_rank5:
    "Step one: a window display. Nora's been in the shop all night. She shows you at 7 a.m., shaking with nerves."
    "It's a whole tiny garden behind the glass. Moss, ferns, a winding path of pebbles, and a little sign: \"come in, I'd love to meet you.\""
    nora neutral "Is it too much? Is the sign too much? I can take the sign out."
    menu:
        "Leave the sign. It's perfect. It's exactly you.":
            $ ls_resolve(0)
            nora happy "Exactly me. ...Okay. Okay, the sign stays."
            "By noon, four people have come in just to say they love the window. She says hello to all four."
        "It's lovely. Maybe make the sign bigger?":
            $ ls_resolve(1)
            nora neutral "Bigger. Okay. I'll make it bigger. In a little while. When I'm braver."
        "The sign's a little desperate.":
            $ ls_resolve(2)
            nora sad "...Oh. Okay. I'll take it out."
        "💗 \"I'd love to meet you\"? I already did. Best morning of my year." if ls_show(3):
            $ ls_resolve(3)
            nora blush "You can't... you can't say that in front of my moss."
            "She doesn't take the sign out. Later that week, you notice she's added a second, smaller sign in the corner. It just has a little heart on it."
    return

# Rank 6: The Wedding
label nora_rank6:
    "Nora's first wedding order. A huge one. She took the call herself. She's proud. She's also terrified, and you find out why."
    nora sad "The wedding's at the same chapel. Where I was supposed to get married. Two years ago. He didn't come."
    nora neutral "I said yes to the order before I saw the address. I can't back out. I don't want to back out. I just don't know if I can walk in there."
    menu:
        "I'll go with you. We'll set it up together, and leave before anyone arrives.":
            $ ls_resolve(0)
            "You carry buckets. She arranges for three hours without stopping. When it's done, the chapel looks like a forest at dawn."
            nora happy "It doesn't look like my day anymore. It looks like hers. That's... that's a gift. To me, I mean."
        "You can do this. You're stronger than you think.":
            $ ls_resolve(1)
            nora neutral "Maybe. I hope so. Everybody keeps telling me that."
        "Why did you take the order then?":
            $ ls_resolve(2)
            nora sad "I told you. I didn't see the address. I'm sorry I'm like this."
    return

# Rank 7: Class
label nora_rank7:
    "Step two on the list: a Saturday class. \"Keeping Houseplants Alive.\" Twelve people signed up. Nora has to teach it. Out loud."
    nora neutral "I wrote everything on index cards. Forty cards. I can read them. Will you sit in the front row?"
    menu:
        "I'll be right there. And if you lose your place, look at me.":
            $ ls_resolve(0)
            "She loses her place on card six. She looks at you. Then she puts the cards down and just talks about her grandmother's fern, which is ninety years old. The class adores her."
            nora happy "I didn't use the cards. I didn't use the CARDS."
        "I'll be there. Just read slow.":
            $ ls_resolve(1)
            "She reads every card. Slowly. It's a little stiff. Everyone leaves with a healthy pothos and a smile."
        "Twelve people's not that many.":
            $ ls_resolve(2)
            nora sad "It's eleven more than I'm good at."
        "💗 I'll be in the front row. I'd watch you talk about plants all day." if ls_show(3):
            $ ls_resolve(3)
            nora blush "All day? That's a lot of plants. I know a lot about plants. You'd be there forever."
            "\"Good,\" you say. She has to start the class with her face in her hands."
    return

# Rank 8: He's Back
label nora_rank8:
    "A man walks into Bell & Bloom while you're there. Nora freezes. She drops a whole bucket of tulips."
    "It's him. The man from the chapel. He wants flowers for his new fiancée. He doesn't seem to realize whose shop it is."
    menu:
        "Step in. \"I'll handle this one.\" Let Nora go in the back.":
            $ ls_resolve(0)
            "Nora goes into the back. Then she comes back out. She takes the order herself, quietly, professionally. He recognizes her halfway through and goes white."
            nora neutral "That'll be sixty dollars. Congratulations. I hope she's very happy."
            nora happy "...I did that. I said that. To him. And I meant it. Mostly."
        "Stay close to her. Don't say anything.":
            $ ls_resolve(1)
            "She takes the order with shaking hands. He doesn't notice. After he leaves, she sits down on the floor among the tulips for a long time."
        "Should I tell him to leave?":
            $ ls_resolve(2)
            nora sad "No. No, it's... it's a shop. He's a customer. I'll do it."
    return

# Rank 9: The Plot
label nora_rank9:
    "The shop's going to make it. Classes, weddings, the window. Nora's done the math five times, and every time it works."
    "She's at the community garden, holding a little wooden sign she's painted herself. It's for an empty plot next to hers."
    nora neutral "I want to plant something here. For someone. I don't know if I'm allowed. It's a big thing to plant for someone."
    menu:
        "Plant it. Whoever it's for is lucky.":
            $ ls_resolve(0)
            nora happy "Lucky. ...Yes. I'll plant it. I'll tell you what it is when it comes up."
        "What are you planting?":
            $ ls_resolve(1)
            nora neutral "Something slow. Something that comes back every year. That's all I'll say."
        "Is it for your grandma?":
            $ ls_resolve(2)
            nora sad "No. She has her own. This one's... never mind."
        "💗 Nora, if it's for me, I'll come every day to see it grow. With you." if ls_show("confess"):
            $ ls_resolve("confess")
            nora surprised "You... you know it's for you? How do you know it's for you?"
            nora blush "It's peonies. They take three years to bloom properly. It's a very long plan. I wanted you to be in it."
            nora happy "Yes. You and me. Every day. I'll even let you talk to them."
    return

# Rank 10: Spring
label nora_rank10:
    "The spring opening at Larkspur Community Garden. The whole neighborhood is here. Nora's giving the welcome speech."
    "She doesn't use cards. She talks about her grandmother, and the shop, and the tomatoes. Everyone laughs in the right places."
    "Afterwards, she leads you to the plot with the little wooden sign. The first green shoots are up."
    nora happy "They came back. Things come back, if you wait. If somebody waits with you."
    menu:
        "You gave the whole speech without cards.":
            $ ls_resolve(0)
            nora happy "I did. I just talked. Like I talk to you. Like I talk to the tomatoes."
        "What did you plant?":
            $ ls_resolve(1)
            nora neutral "Peonies. For the shop. They take three years. I'm staying long enough to see them."
        "Your grandmother would be so proud.":
            $ ls_resolve(2)
            nora happy "She would. She'd be loud about it. I'm going to be loud about it for her."
    return

# Hangout, from Rank 1
label nora_hangout1:
    nora neutral "Basil hates being cold. Mint grows anywhere. Roses are dramatic. Plants are just people who can't run away."
    return

# Hangout, from Rank 1
label nora_hangout2:
    "Nora shows you how to tie a bouquet with twine. Yours falls apart. She ties it again, slower, with her hands over yours."
    return

# Hangout, from Rank 1
label nora_hangout3:
    nora neutral "I bake on Sundays. Lemon cake, mostly. I don't eat it. I give it to the garden people. They think I'm very generous. I'm just shy."
    return

# Hangout, from Rank 4
label nora_hangout4:
    nora happy "A customer asked my name today. I told her. She said \"Nora, this is the best shop in the city.\" I'm going to remember that until I'm ninety."
    return

# Hangout, from Rank 4
label nora_hangout5:
    "You walk along the river at dusk. Nora names every weed growing between the stones. Every one of them is, she says, \"secretly beautiful.\""
    return

# Hangout, from Rank 7
label nora_hangout6:
    nora neutral "I talked to the landlord. On the phone. For eleven minutes. He's giving me a year at the old rate. I threw up afterwards. Worth it."
    return

# Hangout, from Rank 7
label nora_hangout7:
    nora blush "I used to only talk to plants because they couldn't leave. I talk to you because you don't."
    return

# Moment: The spring garden opening (2030-03-28, morning)
label nora_moment_nora_garden:
    "Larkspur Community Garden, decorated with ribbons. Nora's at the gate, handing every visitor a seedling."
    nora happy "You came! Here. This one's yours. It's a sunflower. It'll follow you around. Like me. I mean. Like the sun. Never mind."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: Spring
label nora_rank10_romance:
    $ ls_cg('nora-rank10')
    "The spring opening. Nora gives the welcome speech without cards. Everyone laughs in the right places."
    "Afterwards she takes you to the plot. The little wooden sign has your name on it, painted in her neat letters."
    nora blush "Peonies. They take three years to bloom properly. I planted them for you. I want to be here when they do. With you."
    menu:
        "I love you. I'll be here for every spring.":
            $ ls_resolve(0)
            nora blush "I love you. I've told every plant in the shop. You're the last one to know. You're the most important one."
        "Three years is a long plan.":
            $ ls_resolve(1)
            nora happy "It's a very long plan. I've never made a long plan. I'm making one now."
        "You painted my name.":
            $ ls_resolve(2)
            nora blush "I practiced it forty times. On paper. Then on wood. Then on my hand, by accident."
    return

# After the confession, if you flirted at least twice before
label nora_confess_warm:
    nora blush "You said meeting me was the best morning of your year. And you said you'd watch me talk about plants forever. I'm shy. I'm not blind."
    return

# Confessing from the phone, after Rank 9
label nora_confess_phone:
    "The community garden at dusk. Nora's standing by the empty plot with a little wooden sign."
    nora neutral "You said you wanted to talk. Here. In the garden. I'm... I'm listening. I'm very nervous, but I'm listening."
    mc "Nora, if it's for me, I'll come every day to see it grow. With you."
    nora surprised "You... you know it's for you? How do you know it's for you?"
    nora blush "It's peonies. They take three years to bloom properly. It's a very long plan. I wanted you to be in it."
    return

# Milestone: the first date
label nora_first:
    nora blush "That was our first date. I didn't hide behind anything. Not once. Not even a lily."
    return

# Milestone: the first kiss
label nora_kiss:
    "Bell & Bloom, after closing. She's tucking a flower behind your ear and taking a very long time to do it."
    nora blush "It's a sweet pea. It means... I'll tell you after. I'll tell you after this."
    $ ls_cg('nora-kiss')
    "She tells you after. It means \"thank you for a lovely time.\" She was very sure you'd have one."
    return

# Milestone: a night together (fades to black)
label nora_night:
    nora blush "It's late. And it's raining. And I have tea. And I'd really like you to stay. That's. That's all the reasons."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('nora-morning')
    "Morning. There's lemon cake on the table and a single tulip in a glass next to your side of the bed. Nora's humming in the kitchen. You've never heard her hum before."
    return

# Caught: they found out about [other_name]
label nora_jealous:
    nora sad "I saw you with [other_name]. I wasn't going to say anything. That's what I do. I don't say anything."
    nora angry "I'm saying something. I've been left before. I won't wait at a chapel again."
    return

# They end it
label nora_breakup:
    nora sad "I think I need to be by myself for a while. With the plants. They're easier. They don't make me wonder."
    return

# You end it
label nora_dumped:
    nora sad "Oh."
    nora "Okay. That's okay. I'm going to go water things. I always water things when I don't know what to do."
    return

# Before a secret date
label nora_secret:
    nora neutral "Aren't you with someone? I know what it's like to be the one left waiting. I don't want to make someone else feel that."
    return

# A date spot Nora loves
label nora_date_love:
    nora happy "This is lovely. This is the loveliest. I want to remember every minute. I'm going to press a leaf from tonight in a book."
    return

# A date spot Nora hates
label nora_date_hate:
    nora sad "It's very loud. Everyone's looking at the stage. I'm looking at the exit. I'm sorry. Can we sit in the corner?"
    return

# Nora's lines on the riverwalk date
label nora_date_riverwalk:
    nora neutral "Look, river mint. And forget-me-nots, in the cracks. They grow wherever they're not supposed to. I like them best."
    return

# Nora's lines on the stargaze date
label nora_date_stargaze:
    nora neutral "Moonflowers only open at night. I brought one. Watch. ...See? It's opening. Just for us."
    return

# Nora's lines on the dinner_home date
label nora_date_dinner_home:
    nora blush "I brought basil from the garden. And a lemon cake. And myself. That's the whole contribution."
    return

# Nora's lines on any other date
label nora_date_generic1:
    nora neutral "I made you a buttonhole. A tiny flower. For your jacket. You don't have to wear it. You're wearing it. Okay."
    return

# Nora's lines on any other date
label nora_date_generic2:
    nora blush "I wore the sweater without dirt on it. I checked three times. There's a little on the sleeve. Don't look."
    return
