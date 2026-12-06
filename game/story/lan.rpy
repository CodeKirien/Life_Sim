# Lan Nguyen: The Sketchbook.
#
# How these labels are played: the game sets the scene (background, and this person at center) and then calls a label.
# Options call ls_resolve(...) the moment they're picked; the number is the option's position in
# game/lifesim/data/people/lan.py, so keep the order in step.
# "if ls_show(...)" hides 💗 options from players this person isn't into, and the confession unless it can happen.
# Text: [player_name] is the player, [p_name] whoever a date is with, [other_name] who you were caught with.

# Rank 1: The Sketch
label lan_rank1:
    "Juniper Café. The girl at the next table keeps glancing at you, then down. Glancing, then down. She has a pencil."
    "When she gets up to leave, she slides a page onto your table. It's you. Reading. Frowning at your phone. It's very, very good."
    lan neutral "Sorry. I do that. You can keep it. Sorry."
    menu:
        "Wait! Sign it. I want to know who drew me.":
            $ ls_resolve(0)
            lan surprised "Sign... nobody's ever asked me to sign one."
            lan happy "Lan. L-A-N. I'm going to sign it really small."
        "This is amazing. Do you do this a lot?":
            $ ls_resolve(1)
            lan neutral "Every day. Strangers are easier to draw. They don't look back."
        "That's kind of creepy, you know.":
            $ ls_resolve(2)
            lan sad "...Yeah. I know. Sorry. I'll stop."
            "She leaves before you can say anything else."
    return

# Rank 2: The Sketchbook
label lan_rank2:
    "Hollins Park. Lan hands you her sketchbook like it might explode."
    "Strangers. Hundreds of them. A man asleep on a bus. A kid crying over ice cream. An old woman feeding a single pigeon. Every face has a tiny date written next to it."
    lan neutral "I give the drawing to them, usually. These are the ones I couldn't. They left too fast."
    menu:
        "You see people. Like, actually see them.":
            $ ls_resolve(0)
            lan happy "...That's the nicest thing. That's what I'm trying to do. Nobody gets it."
        "You should sell these.":
            $ ls_resolve(1)
            lan neutral "Sell them? They're people's faces. I'd have to ask them all. ...Maybe."
        "Do you ever draw anything besides strangers?":
            $ ls_resolve(2)
            lan sad "Not really. Strangers don't ask for anything back."
    return

# Rank 3: Pre-Pharmacy
label lan_rank3:
    "Lan's phone buzzes. MOM. She answers in Vietnamese, says \"yes\" six times, and hangs up looking ten years older."
    lan neutral "She thinks I'm pre-pharmacy. I switched majors two years ago. I've been forging my transcript in my head."
    lan sad "Not the real transcript. I'm not a criminal. Just. In conversations."
    menu:
        "That sounds exhausting. You don't have to carry it alone.":
            $ ls_resolve(0)
            lan sad "...It is exhausting. I've never said that. It's really exhausting."
            lan neutral "Thanks. I'm not going to tell her yet. But thanks for knowing."
        "You have to tell her eventually.":
            $ ls_resolve(1)
            lan neutral "I know. Eventually is a big word. I'm working on it."
        "Honestly, pharmacy is way more stable.":
            $ ls_resolve(2)
            lan sad "Yeah. That's what she'd say. Exactly that."
    return

# Rank 4: The Table
label lan_rank4:
    "The Harbor Makers Market has an open table in December. Lan has the application filled out. She hasn't sent it in three weeks."
    lan neutral "If I get a table, people walk past. If they walk past, they don't like it. I can't watch people not like it."
    menu:
        "Send it. I'll stand next to you all day and buy the first one.":
            $ ls_resolve(0)
            lan surprised "You'd buy one? With money?"
            lan happy "...Okay. Okay. I'm hitting send. Don't watch. You're watching. Okay. Sent."
        "People walk past everything. It's not about you.":
            $ ls_resolve(1)
            lan neutral "That's true. That should help. It doesn't, but it should."
        "Maybe you're not ready yet.":
            $ ls_resolve(2)
            lan sad "Maybe. That's what I keep thinking. Thanks for agreeing with the bad part of my brain."
    return

# Rank 5: Asking First
label lan_rank5:
    "Lan wants to make prints of her stranger sketches for the market. She's decided she has to ask permission. Every single one."
    lan neutral "Forty people. I've found nine. The pigeon lady said yes and cried. The bus man said \"who are you.\""
    menu:
        "I'll help you find them. We can put up flyers with the sketches.":
            $ ls_resolve(0)
            "You spend a week taping faces to lampposts. \"Is this you? Call Lan.\" Twenty-two people call. One of them is the crying ice cream kid, now fifteen and mortified."
            lan happy "He said yes. He wants a copy for his mom."
        "Just use the ones who said yes.":
            $ ls_resolve(1)
            lan neutral "Nine prints. That's a small table. But it's an honest one."
        "They're your drawings. You don't need permission.":
            $ ls_resolve(2)
            lan angry "I don't need it. I want it. That's different. That's the whole point."
        "💗 You can draw me any time. You already have permission. Forever." if ls_show(3):
            $ ls_resolve(3)
            lan blush "Forever is a long permission. I'm going to use it. A lot. Probably too much."
            "The next morning, there's a drawing in your mailbox. It's you, asleep on the café table. She's drawn a tiny heart next to the date."
    return

# Rank 6: The Market
label lan_rank6:
    "December. Lan's table at the Makers Market: thirty-one prints of thirty-one strangers. Each has a little card: their name, and the date she saw them."
    "By two o'clock she's sold out. The pigeon lady comes and buys her own face. She hugs Lan for a whole minute."
    lan surprised "Sold out. SOLD out. I have to sit down. I'm sitting on the ground."
    menu:
        "Sit down next to her. \"I told you.\"":
            $ ls_resolve(0)
            lan happy "You told me. You did. I'm going to frame your receipt."
        "You should raise your prices.":
            $ ls_resolve(1)
            lan neutral "Raise... oh. Oh, I undercharged, didn't I. I did."
        "Did you make enough to cover the table fee?":
            $ ls_resolve(2)
            lan sad "Yes. Just. Can I be happy for a minute before the math?"
    return

# Rank 7: Mom Finds Out
label lan_rank7:
    "Someone posted Lan's market table online. It went around. Her mom's friend's daughter showed her mom."
    lan sad "She called. She knows. She said, \"so this is pharmacy?\" and hung up."
    lan neutral "She wants me home for dinner Sunday. To \"talk.\" Will you come? You can wait in the car. You don't have to come in."
    menu:
        "I'll come in. If you want me there.":
            $ ls_resolve(0)
            "Her mom is quiet and polite and angry. Lan shows her the sketchbook. Her mom turns every page. Very slowly."
            lan happy "She took the pigeon lady drawing. She put it on the fridge. She didn't say anything. But she put it on the fridge."
        "I'll wait in the car. Text me if you need me.":
            $ ls_resolve(1)
            "You wait two hours. She comes out with red eyes and a container of leftovers. \"It's okay,\" she says. \"It's going to be okay.\""
        "Maybe this is something you have to do alone.":
            $ ls_resolve(2)
            lan sad "Yeah. Maybe. Okay."
        "💗 I'm coming. I want to tell her how proud I am of you. Someone should." if ls_show(3):
            $ ls_resolve(3)
            lan blush "You can't say that to her. She'll ask who you are. ...I'll tell her who you are."
            "At dinner, Lan introduces you as \"the person I draw most.\" Her mom looks at you for a long time. Then she passes you the fish."
    return

# Rank 8: The Comic
label lan_rank8:
    "Lan's been drawing a comic. Twenty pages. It's about a girl who draws strangers, and a mother who wanted her to be safe."
    lan neutral "A publisher saw the market post. They want to see the whole thing. If I send it, my mom's in it. Forever."
    menu:
        "Ask her. Like you asked the strangers.":
            $ ls_resolve(0)
            lan surprised "...Ask my mom. For permission. To draw her."
            lan happy "She said yes. She said, \"make my nose smaller.\" I'm not going to. But she said yes."
        "It's your story. You get to tell it.":
            $ ls_resolve(1)
            lan neutral "It's our story, though. That's the hard part."
        "Change the mom so it's not her.":
            $ ls_resolve(2)
            lan sad "Then it's not true. Then why draw it."
    return

# Rank 9: The Last Page
label lan_rank9:
    "The publisher said yes. Lan has one page left to draw. The last page. She's been staring at it for a week."
    lan neutral "Every ending I draw is wrong. The girl leaves. The girl stays. The girl becomes a pharmacist. Everything's wrong."
    lan "What's the ending? You've seen the whole story. You've been in half of it."
    menu:
        "The girl draws her mom. That's the ending.":
            $ ls_resolve(0)
            lan surprised "...She draws her mom. Not a stranger. Someone she knows."
            lan happy "That's it. That's the whole thing. I have to go. I have to draw. Thank you. Bye."
        "The girl gets published. Happy ending.":
            $ ls_resolve(1)
            lan neutral "That's just what's happening to me, though. That's not an ending, that's a news story."
        "Maybe there doesn't need to be an ending.":
            $ ls_resolve(2)
            lan sad "There needs to be a last page. That's how books work."
        "💗 Lan, I don't know the ending. But I'd like the girl to draw me in it. As more than a stranger." if ls_show("confess"):
            $ ls_resolve("confess")
            lan surprised "As... more. Than a stranger. You mean..."
            lan blush "You were never a stranger. I drew you the first day and I knew. I didn't know what I knew. I know now."
            lan happy "Yes. That's the ending. The last page. It's you."
    return

# Rank 10: Strangers
label lan_rank10:
    "The comic comes out in the spring. Lan's mom buys the first copy at the launch. She asks Lan to sign it. Very small."
    "On the last page, the girl draws her mother. In the background of the panel, very small, someone is reading at a café table."
    lan happy "That's you. I put you in. You're the only person in the whole book I didn't ask."
    menu:
        "You have permission. You always have.":
            $ ls_resolve(0)
            lan happy "I know. Forever. You said. I wrote it down."
        "Sign mine too.":
            $ ls_resolve(1)
            lan happy "Small?" 
            "She signs it huge."
        "Your mom's crying.":
            $ ls_resolve(2)
            lan neutral "She's been crying since chapter two. She says it's allergies. It's April."
    return

# Hangout, from Rank 1
label lan_hangout1:
    lan neutral "Hold still. No. Stiller. ...Okay, you're blinking. Everyone blinks. It's fine. Hold still again."
    return

# Hangout, from Rank 1
label lan_hangout2:
    "Lan draws everyone in the café as a cat. You're a gray one with a frown. It's alarmingly accurate."
    return

# Hangout, from Rank 1
label lan_hangout3:
    lan neutral "I like drawing hands best. Faces lie. Hands just do what they're doing."
    return

# Hangout, from Rank 4
label lan_hangout4:
    lan happy "Someone at the park asked to buy my sketchbook. The whole thing. I said no. But somebody ASKED."
    return

# Hangout, from Rank 4
label lan_hangout5:
    "You go to the museum and she stands in front of one painting for forty minutes. You read the plaque eleven times. It's a nice plaque."
    return

# Hangout, from Rank 7
label lan_hangout6:
    lan neutral "My mom texted me a photo of a pigeon. No words. Just a pigeon. I think it means she's trying."
    return

# Hangout, from Rank 7
label lan_hangout7:
    lan blush "I used to only draw strangers because they couldn't look back. I draw you because you do."
    return

# Moment: Lan's first table at the Makers Market (2029-12-08, afternoon)
label lan_moment_lan_table:
    "Thirty-one prints, thirty-one strangers. You're the first customer. She makes you pay full price and then hugs you."
    lan happy "You came. You're here. Okay. Now it's real. Now it's a table."
    return


# ── Romance ─────────────────────────────────────────

# Rank 10, if you're dating: Strangers
label lan_rank10_romance:
    $ ls_cg('lan-rank10')
    "The comic comes out in the spring. Lan's mom buys the first copy at the launch and asks her to sign it. Very small."
    "On the last page, the girl draws her mother. And on the very back cover, there's one more drawing. It's you."
    "It's not a stranger sketch. There's no date. Just a caption: \"the person who looked back.\""
    menu:
        "I love you. I'll keep looking back.":
            $ ls_resolve(0)
            lan blush "I love you. I've drawn it four hundred times. Saying it is harder. I said it."
        "You put me on the cover.":
            $ ls_resolve(1)
            lan happy "The back cover. Where the good stuff is. Where you finish."
        "Your mom saw that, you know.":
            $ ls_resolve(2)
            lan neutral "She did. She said, \"good, finally, someone real.\" I'm choosing to take that as a blessing."
    return

# After the confession, if you flirted at least twice before
label lan_confess_warm:
    lan blush "You gave me permission forever. And you told my mom you were proud of me. I'm an artist. I notice details."
    return

# Confessing from the phone, after Rank 9
label lan_confess_phone:
    "Hollins Park. Lan's staring at a blank last page."
    lan neutral "You said you wanted to tell me something. Is it the ending? Please say it's the ending."
    mc "Lan, I don't know the ending. But I'd like the girl to draw me in it. As more than a stranger."
    lan surprised "As... more. Than a stranger. You mean..."
    lan blush "You were never a stranger. I drew you the first day and I knew. I didn't know what I knew. I know now."
    return

# Milestone: the first date
label lan_first:
    lan blush "That was our first date. I didn't draw once. I just looked. That's new."
    return

# Milestone: the first kiss
label lan_kiss:
    "The café, after close. She's sketching you by the light of the pastry case."
    lan blush "Your mouth is hard to draw. I keep looking at it. For research."
    $ ls_cg('lan-kiss')
    "You lean over the sketchbook. The drawing gets a smudge. She keeps it anyway."
    return

# Milestone: a night together (fades to black)
label lan_night:
    lan blush "My roommate's at her parents'. And I have a lot of drawings of you. Do you want to. See them. And stay."
    with Fade(0.8, 0.6, 0.8)
    $ ls_cg('lan-morning')
    "Morning. She's sitting cross-legged at the end of the bed, drawing you asleep. \"Don't move,\" she says. \"I'm almost done with your hair.\""
    return

# Caught: they found out about [other_name]
label lan_jealous:
    lan sad "I saw you with [other_name]. I wasn't looking. I'm always looking. That's sort of my whole thing."
    lan angry "I don't draw people who don't want to be drawn. I thought you wanted to be."
    return

# They end it
label lan_breakup:
    lan sad "I can't draw anything but you, and you're never in the room anymore. I think I need to start drawing strangers again."
    return

# You end it
label lan_dumped:
    lan sad "Oh. Okay."
    lan "Can I keep the drawings? I won't look at them. I just want to know they're there."
    return

# Before a secret date
label lan_secret:
    lan neutral "Aren't you with someone? I don't want to be a sketch somebody hides in a drawer."
    return

# A date spot Lan loves
label lan_date_love:
    lan happy "This is perfect. I want to draw all of it. I'm not going to. I'm going to just be here. With you."
    return

# A date spot Lan hates
label lan_date_hate:
    lan sad "It's so loud. I can't hear my pencil. Can we sit by the wall? I like walls."
    return

# Lan's lines on the museum_night date
label lan_date_museum_night:
    lan happy "Empty museum. No crowds. I can stand in front of anything for as long as I want. And you'll stand with me."
    return

# Lan's lines on the riverwalk date
label lan_date_riverwalk:
    lan neutral "The water reflects everything upside down. That's how I draw it first. Upside down. It helps you see it new."
    return

# Lan's lines on the records_booth date
label lan_date_records_booth:
    lan happy "I'm buying records for the covers. I don't own a record player. Don't tell anyone."
    return

# Lan's lines on any other date
label lan_date_generic1:
    lan blush "I brought my sketchbook. I'm not going to use it. Okay, maybe once. Just your hands."
    return

# Lan's lines on any other date
label lan_date_generic2:
    lan neutral "I wore the cat shirt. It's my best shirt. It's my date shirt now."
    return
