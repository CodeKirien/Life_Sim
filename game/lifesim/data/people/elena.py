# Elena Voss. Dialogue: game/story/elena.rpy.
# Converted from the HTML version (the converter, tools/to_renpy.js, is in git history). This file is the source now.
# Dialogue for these lives in game/story/*.rpy.

PERSON = {
    'id': 'elena',
    'name': 'Elena Voss',
    'short': 'Elena',
    'title': 'The Night Nurse',
    'color': '#8fe36b',
    'bio': 'Eleven years in the Harbor General ER, mostly nights. Lives on diner coffee and gallows humor. Her brother Danny is eight months sober, and she counts every one.',
    'birthday': '2030-01-27',
    'gateStat': 'courage',
    'gates': {'4': 2, '7': 3, '9': 4},
    'spots': [
        {'days': [4, 5, 6], 'slots': ['late'], 'place': 'Starlite Diner', 'cost': 7, 'gains': {'courage': 1}},
        {'days': [0], 'slots': ['afternoon'], 'place': 'Hollins Park', 'cost': 0, 'gains': {'fitness': 1}},
        {'days': [4], 'slots': ['morning'], 'place': 'Riverside Path', 'cost': 0, 'gains': {'fitness': 1}},
    ],
    'free': [{'days': [4, 5, 6], 'slots': ['evening', 'late']}, {'days': [0], 'slots': ['afternoon', 'evening']}],
    'meetTeaser': 'The all-night diner on the east side. A woman in scrubs is eating pie like it\'s a competitive sport.',
    'loves': ['horror', 'run', 'climbing', 'volunteer'],
    'likes': ['swim', 'documentary', 'newfood', 'karaoke'],
    'hates': ['yoga', 'journal', 'scroll'],
    'inviteTexts': [
        'Night off {when}. My body thinks it\'s noon. {act}?',
        'I need to do something that isn\'t sleeping or charting. {act}, {when}?',
    ],
    'readyText': 'At the Starlite tonight if you\'re up. I could use someone who doesn\'t need an IV.',
    'gatedText': 'There\'s something I\'d want you there for, but it takes nerve. Real nerve. (Needs Courage {rank}.)',
    'stallText': 'You\'re missing some excellent 3am pie. And me. Mostly the pie.',
    'birthdayText': 'Birthday. Working a double. If you come by the diner at 4am, I\'ll let you watch me eat a slice with a candle in it.',
    'hangouts': [{'min': 1}, {'min': 1}, {'min': 1}, {'min': 4}, {'min': 4}, {'min': 7}, {'min': 7}],
    'scenes': {
        '1': {
            'title': 'The Starlite',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '2': {
            'title': 'Pie Theory',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '3': {
            'title': 'Horror Night',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '4': {
            'title': 'Code Blue',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '5': {
            'title': 'Danny',
            'choice': {
                'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}, {'score': 'great', 'flirt': True}],
            },
        },
        '6': {
            'title': 'The Teaching Job',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '7': {
            'title': 'The Wall',
            'choice': {
                'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}, {'score': 'great', 'flirt': True}],
            },
        },
        '8': {
            'title': 'Sunrise',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '9': {
            'title': 'First Day',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '10': {
            'title': 'Pinning',
            'choice': {'options': [{'score': 'great'}, {'score': 'great'}, {'score': 'great'}]},
        },
    },
    'moments': [
        {
            'id': 'elena_thousand',
            'date': '2029-10-26',
            'slot': 'late',
            'minRank': 5,
            'name': 'Elena\'s 1,000th night shift',
            'place': 'Starlite Diner',
            'points': 9,
        },
    ],
    'romanceable': True,
    'interestedIn': ['woman', 'nonbinary'],
    'romance': {
        'busy': [{'days': [1, 2, 3], 'slots': ['evening', 'late']}, {'days': [2, 3, 4], 'slots': ['morning']}],
        'confess': {'warm': True},
        'confessLater': True,
        'scene10': {
            'title': 'Pinning',
            'choice': {'options': [{'score': 'great'}, {'score': 'great'}, {'score': 'great'}]},
        },
        'ending': 'Elena teaches now, and sees the sun, and sleeps at night next to someone who brings her two coffees in the morning.',
        'dateLoves': ['bonfire', 'riverwalk', 'nightmarket'],
        'dateHates': ['museum_night'],
        'dateLoveLine': True,
        'dateHateLine': True,
        'dateLines': {'bonfire': True, 'riverwalk': True, 'stargaze': True},
        'dateGeneric': 2,
        'first': True,
        'kiss': True,
        'night': True,
        'jealous': True,
        'breakup': True,
        'dumped': True,
        'breakupText': 'I\'m going to switch diners for a while. Nothing personal. Everything personal.',
        'missText': 'Haven\'t seen you in ten days. Classic symptom of something. Come in for a checkup.',
        'sweetTexts': [
            'Patient asked if I had someone. I said yes. First time I didn\'t have to think about it.',
            'Biscuit stole my sandwich. He says hi. That\'s what the barking meant.',
            'Long night. Saw the sunrise. Thought about you. Gross, I know.',
        ],
        'yesTexts': [
            '{spot}, {when}. Booked. Nobody\'s getting my shift.',
            'A date, {when}. I\'ll be awake. Probably. Set an alarm for me too.',
        ],
        'stoodUpText': 'I sat there through two coffees. I usually only drink two coffees for patients.',
        'cancelText': 'Rain check. I\'ll pick up a shift. Someone\'s always looking.',
        'birthdayText': 'Birthday. I swapped my shift for the first time in eleven years. That\'s how much I want to see you.',
        'secretDate': True,
    },
    'ending': 'Elena teaches now, and sees the sun. Her students still call her when it\'s 4am and they\'re scared, and she still picks up.',
}
