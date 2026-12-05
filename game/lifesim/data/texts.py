# Phone texts and short narration lines. {name} is the player.
# Converted from the HTML version by tools/to_renpy.js. This file is the source now: edit it directly.
# Dialogue for these lives in game/story/*.rpy.

TEXTS = {
    'contacts': {
        'mom': {'name': 'Mom'},
        'landlord': {'name': 'Mr. Okafor', 'role': 'Landlord'},
        'bank': {'name': 'Harbor Credit Union', 'role': 'Bank'},
        'jobs': {'name': 'Jobs', 'role': 'Work'},
    },
    'scheduled': [
        {
            'date': '2029-04-01',
            'from': 'landlord',
            'body': 'Welcome to 4B! Reminder: rent is due on the 1st. Yes, today counts. Happy Easter.',
        },
        {
            'date': '2029-04-01',
            'from': 'mom',
            'body': 'Did you make it okay?? Call me when you\'re settled. Eat something that isn\'t cereal ❤️',
        },
        {
            'date': '2029-04-02',
            'from': 'jobs',
            'body': 'Tip: open the JOBS tab to apply. Interviews take a Morning or Afternoon slot on a weekday.',
        },
        {
            'date': '2029-04-14',
            'from': 'mom',
            'body': 'Two weeks! Have you made any friends yet? Don\'t say "the barista."',
        },
        {
            'date': '2029-06-30',
            'from': 'mom',
            'body': 'Three months already. Your dad says hi. He also says to check your tire pressure. You don\'t have a car. I told him.',
        },
        {
            'date': '2029-09-30',
            'from': 'mom',
            'body': 'Half a year! I\'m proud of you, you know. Even if you never call.',
        },
        {
            'date': '2029-12-20',
            'from': 'mom',
            'body': 'Not coming home for Christmas is fine. It\'s FINE. Video call on the 25th, no excuses.',
        },
        {
            'date': '2030-03-30',
            'from': 'mom',
            'body': 'A year tomorrow. Remember how scared you were? Look at you.',
        },
    ],
    'rentReminder': {'daysBefore': 3, 'from': 'landlord', 'body': 'Friendly reminder: rent ({amount}) is due on the 1st.'},
    'rentPaid': {'from': 'bank', 'body': 'Rent payment of {amount} sent to Okafor Properties. Balance: {balance}.'},
    'rentLate': {
        'from': 'landlord',
        'body': 'Rent didn\'t come through. I\'ve added a {fee} late fee. Please sort it out before next month.',
    },
    'evictionWarning': {
        'from': 'landlord',
        'body': 'That\'s two months behind. If next month\'s rent doesn\'t come through, I have to start the eviction process. I\'m sorry.',
    },
    'billPaid': {'from': 'bank', 'body': '{bill}: {amount} paid. Balance: {balance}.'},
    'groceries': {'from': 'bank', 'body': 'Weekly groceries: {amount}. Balance: {balance}.'},
    'overdrawn': {'from': 'bank', 'body': 'Your account is overdrawn ({balance}). Fees may apply. Please deposit funds.'},
    'hired': {'from': 'jobs', 'body': 'You got the job: {job} at {employer}! Your first shift is on the schedule.'},
    'strike': {'from': 'jobs', 'body': '{boss}: You missed your shift today. That\'s strike {strikes} of {max}.'},
    'fired': {'from': 'jobs', 'body': '{boss}: I\'m sorry, we have to let you go. Too many missed shifts.'},
    'promoted': {
        'from': 'jobs',
        'body': '{boss}: You\'ve been great. You\'re now {title}, with a raise of {raise} a shift.',
    },
    'dayOffOk': {'from': 'jobs', 'body': '{boss}: Sure, take {date} off.'},
    'shiftOffer': {'from': 'jobs', 'body': '{who}: Hey, any chance you could cover a {slot} shift on {date}? Pays {pay}.'},
    # Your answer to a shift offer, then theirs (which comes in after the typing dots).
    'offerYesMe': {'from': 'jobs', 'body': 'Sure, I can take it.'},
    'offerYes': {'from': 'jobs', 'body': '{who}: Lifesaver. Thank you! It\'s on your schedule.'},
    'offerNoMe': {'from': 'jobs', 'body': 'Sorry, I can\'t that day.'},
    'offerNo': {'from': 'jobs', 'body': '{who}: No worries, I\'ll ask around.'},
    'crunch': {
        'from': 'jobs',
        'body': '{boss}: Holiday rush. Extra mandatory shifts are on the schedule. Check your planner.',
    },
    'mom': [
        'Saw a dog that looked like you as a baby. Don\'t ask.',
        'Are you sleeping enough?',
        'Your aunt asked what you do now. I said "lots of things." Was that right?',
        'Call me sometime this week. No reason. Just because.',
        'I made your favorite soup and then remembered you\'re not here. Froze some.',
        'Remember to stretch. Your back is your father\'s back.',
        'Did you pay your rent? Just checking. Love you.',
    ],
    'momChance': 0.08,
    'phoneTemptation': [
        'You picked up your phone "just to check the time." It is now much later.',
        'One notification. Then another. The slot is gone.',
        'You opened your phone to look something up. You did not look it up.',
    ],
    'shiftLines': [
        'The shift goes by in a blur of orders and small talk.',
        'A slow shift. You reorganize things that were already organized.',
        'A rush right at the start, then calm. You\'re getting good at this.',
        'A regular remembers your name. Small thing. Big thing.',
        'Your feet hurt. Your pocket is a little heavier.',
    ],
    'momentReminder': '{moment} is on {date}, {slot}. It would mean a lot if you came.',
    'interviewReady': 'Application sent to {employer}. Pick "Interview" in any weekday Morning or Afternoon slot.',
    'giftGiven': 'You give {person} the gift you picked out. Their face does something wonderful.',
}
