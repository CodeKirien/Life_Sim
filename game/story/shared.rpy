# Story beats that aren't about one person.
# Converted from the HTML version (the converter, tools/to_renpy.js, is in git history). This file is the source now.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Each label leaves the stage as it found it. Options call ls_resolve(...) the moment they're picked;
# the number is the option's position in the person's data file (game/lifesim/data/people/), so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# opening
label story_opening:
    "Last night, a bus dropped you on a corner you'd only ever seen on a map."
    "Two suitcases. Four boxes. One month of rent in the bank, plus a little."
    "Apartment 4B is small, faces the river, and smells like someone else's candles."
    "You don't know anyone in this city. Nobody here knows you either."
    "That was sort of the point."
    "One year. Four slots a day. You can't do everything."
    "So, [player_name]: what kind of year is it going to be?"
    return

# evicted
label story_evicted:
    "The notice is taped to your door. Three months behind."
    "Mr. Okafor" "I'm sorry. I really am. I have a mortgage too."
    "You pack the same four boxes you came with."
    return

# finale
label story_finale:
    "Sunday, March 31. The last night of the year."
    "You stand at the window of 4B. The river looks exactly like it did on the first night."
    "You don't."
    return
