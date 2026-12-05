# Date scenes, shared by everyone. [p_name] is who you're with.
# Converted from the HTML version (the converter, tools/to_renpy.js, is in git history). This file is the source now.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Each label leaves the stage as it found it. Options call ls_resolve(...) the moment they're picked;
# the number is the option's position in the person's data file (game/lifesim/data/people/), so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Stargazing on the roof (rooftop)
label date_stargaze:
    "You carry up two blankets, a thermos, and the good flashlight. The roof door sticks, like always."
    "The city drowns out most of the stars. The few that are left feel like they're yours."
    call ls_date_person
    menu:
        "The thermos is empty. Neither of you wants to go in."
        "Point out a constellation. Make one up if you have to.":
            $ ls_resolve(0)
            "\"That one's The Landlord. See? He's holding a late fee.\" [p_name] laughs so hard the blanket slides off."
        "Lie back and just be quiet together.":
            $ ls_resolve(1)
            "It's nice. [p_name]'s shoulder is warm against yours. Somebody's radio is playing three buildings over."
        "Check your phone for the time.":
            $ ls_resolve(2)
            "The screen lights up both your faces. The moment goes back down the stairs without you."
    return

# Night market crawl (nightmarket)
label date_nightmarket:
    "Night Market Row is all steam and paper lanterns. Somebody is grilling something that smells like a good decision."
    "You and [p_name] split everything: skewers, a bao, something purple neither of you can name."
    call ls_date_person
    menu:
        "There's one dumpling left."
        "Split it exactly in half with surgical precision.":
            $ ls_resolve(0)
            "It goes everywhere. [p_name] eats their half off the napkin and declares it the best date food in the city."
        "Let [p_name] have it.":
            $ ls_resolve(1)
            "[p_name] takes it, then feeds you half anyway."
        "Eat it before they notice.":
            $ ls_resolve(2)
            "They noticed."
    return

# Walk along the river (river)
label date_riverwalk:
    "The river path is quiet tonight. Ferry lights, joggers, a guy fishing who is definitely not catching anything."
    "You walk until the path runs out, then sit on the wall with your legs over the water."
    call ls_date_person
    menu:
        "[p_name] asks what you were like as a kid."
        "Tell the truth, even the embarrassing part.":
            $ ls_resolve(0)
            "You tell the story about the school play and the goat. [p_name] laughs, then tells you one of theirs. It's worse. It's perfect."
        "Give them the short version.":
            $ ls_resolve(1)
            "[p_name] nods. \"Okay. I'll get the long version out of you eventually.\""
        "Turn it back on them.":
            $ ls_resolve(2)
            "[p_name] notices the dodge. They answer, but they keep a little something back too."
    return

# Drinks and music at The Lantern (lantern)
label date_lantern:
    "The Lantern is loud and gold and crowded. You grab the corner booth with the wobbly table."
    "The band on the little stage is either very good or very drunk. Possibly both."
    call ls_date_person
    menu:
        "The band starts a slow song."
        "Hold out your hand. Dance with them, badly.":
            $ ls_resolve(0)
            "Nobody else is dancing. You don't care. [p_name] steps on your foot twice and doesn't let go once."
        "Stay in the booth, closer than before.":
            $ ls_resolve(1)
            "You trade the wobbly table for [p_name]'s knee against yours. Not a bad trade."
        "Head to the bar for another round.":
            $ ls_resolve(2)
            "The line takes twenty minutes. When you get back, [p_name] is reading the menu like it's a novel."
    return

# Late night at the museum (museum)
label date_museum_night:
    "First Fridays, the museum stays open late. There's a cello player in the atrium and a lot of people pretending to understand sculpture."
    "You and [p_name] end up in the old maps room, where the harbor is still water."
    call ls_date_person
    menu:
        "You find your building on a map from 1890. It's a fish market."
        "Make up the whole history of the fish market, dramatically.":
            $ ls_resolve(0)
            "By the time you get to the fish market's tragic love triangle, [p_name] is crying with laughter and a guard is glaring at you both."
        "Read the little plaque out loud together.":
            $ ls_resolve(1)
            "You learn a lot about herring. [p_name] holds your hand through most of it."
        "Say it smells like fish in your hallway, actually.":
            $ ls_resolve(2)
            "[p_name] laughs, but it's the polite kind."
    return

# Ice skating at Hollins Park (park)
label date_skating:
    "The rink at Hollins Park has fairy lights strung over it and a speaker playing the same six songs on loop."
    "Neither of you can skate. This becomes obvious immediately."
    call ls_date_person
    menu:
        "You're both clinging to the wall."
        "Let go and take [p_name] with you. Whatever happens, happens.":
            $ ls_resolve(0)
            "What happens is you both fall. What also happens is [p_name] lies on the ice laughing, holding your hand, refusing to get up."
        "Hold hands and inch along the wall together.":
            $ ls_resolve(1)
            "Eleven minutes, one full lap. You both cheer like you won something."
        "Suggest hot chocolate instead.":
            $ ls_resolve(2)
            "The hot chocolate is fine. [p_name] keeps looking at the rink."
    return

# Bonfire at Gull Point (beach)
label date_bonfire:
    "Gull Point after dark: driftwood fires up and down the sand, somebody's speaker, the bay going on forever."
    "You and [p_name] claim a fire of your own and burn exactly four marshmallows."
    call ls_date_person
    menu:
        "The water is cold and very, very dark."
        "Dare them to run in with you.":
            $ ls_resolve(0)
            "You both scream the entire time. Back at the fire, shaking, wrapped in one towel, [p_name] says it's the best idea you've ever had."
        "Stay by the fire and talk until it burns down.":
            $ ls_resolve(1)
            "You talk about everything and nothing. The fire goes to embers. Neither of you notices for a while."
        "Say it's getting late.":
            $ ls_resolve(2)
            "[p_name] agrees a little too fast."
    return

# Dinner at your place (home)
label date_dinner_home:
    "You cleaned. You actually cleaned. There are candles, which are the candles that came with the apartment, but still."
    "The recipe said forty minutes. It is now ninety minutes. [p_name] is sitting on the counter, keeping you company."
    call ls_date_person
    menu:
        "The sauce is burning."
        "Laugh, open a window, and order pizza together.":
            $ ls_resolve(0)
            "The pizza comes in twenty minutes. You eat it by candlelight on the floor. [p_name] says it's the fanciest pizza of their life."
        "Serve it anyway. Confidently.":
            $ ls_resolve(1)
            "[p_name] eats every bite and compliments the \"smoky notes.\" You love them a little for lying."
        "Get stressed and apologize the whole night.":
            $ ls_resolve(2)
            "[p_name] spends most of dinner telling you it's fine. It would have been fine."
    return

# The listening booth at Spin Cycle (records)
label date_records_booth:
    "The listening booth at Spin Cycle Records fits two people if they're friendly. You're friendly."
    "You take turns picking records for each other without looking at the covers first."
    call ls_date_person
    menu:
        "[p_name] picks something you'd never pick. It's... a lot."
        "Ask what it means to them.":
            $ ls_resolve(0)
            "[p_name] tells you about the summer they first heard it. By the end of the song you understand it. By the end of the story you understand them a bit more, too."
        "Nod along gamely.":
            $ ls_resolve(1)
            "You nod. [p_name] can tell. They nod back, grinning."
        "Skip to the next track.":
            $ ls_resolve(2)
            "\"Oh. Okay.\" [p_name] picks safer songs after that."
    return

# Valentine's dinner (nightmarket)
label date_valentine:
    "The Golden Fold put red paper hearts on every table. It's tacky. It's great."
    "Across the table, [p_name] looks at you like you're the only person in the room, which, given the noise level, is an achievement."
    call ls_date_person
    menu:
        "The waiter asks if it's a special occasion."
        "\"It's our first Valentine's Day.\"":
            $ ls_resolve(0)
            "The waiter brings you a free dessert with one candle in it. [p_name] insists you blow it out together."
        "\"Just dinner.\"":
            $ ls_resolve(1)
            "[p_name] kicks you gently under the table. \"Just dinner,\" they repeat, smiling."
        "\"No, we're just friends.\"":
            $ ls_resolve(2)
            "It was a joke. [p_name] doesn't laugh."
    return

# Midnight on the roof (rooftop)
label date_nye:
    "From the roof you can see three different fireworks shows and a lot of other people on a lot of other roofs."
    "Cheap sparkling wine in two coffee mugs. [p_name] is counting down from fifty, way too early."
    call ls_date_person
    menu:
        "Ten. Nine. Eight."
        "Kiss them at midnight. Obviously.":
            $ ls_resolve(0)
            "The harbor goes gold and green and red. You don't see any of it."
        "Make a wish out loud.":
            $ ls_resolve(1)
            "You wish for another year like this one. [p_name] says that's cheating, wishes for the same thing."
        "Film the fireworks for later.":
            $ ls_resolve(2)
            "The video is great. [p_name] isn't in it."
    return
