# Jordan Hale. Dialogue: game/story/jordan.rpy.
# Converted from the HTML version (the converter, tools/to_renpy.js, is in git history). This file is the source now.
# Dialogue for these lives in game/story/*.rpy.

PERSON = {
    'id': 'jordan',
    'name': 'Jordan Hale',
    'short': 'Jordan',
    'title': 'The Photographer',
    'color': '#5fd3ff',
    'bio': 'Shoots strangers on the street with a film camera older than they are. Has had nine gallery rejections this year and framed every one of them. Their mom still thinks it\'s a phase.',
    'birthday': '2029-10-05',
    'gateStat': 'creativity',
    'gates': {'4': 2, '7': 3, '9': 4},
    'spots': [
        {
            'days': [3, 6, 0],
            'slots': ['afternoon'],
            'place': 'Old Harbor District',
            'cost': 0,
            'gains': {'creativity': 1},
        },
        {'days': [5], 'slots': ['evening'], 'place': 'Night Market Row', 'cost': 6, 'gains': {'courage': 1}},
        {'days': [2], 'slots': ['morning'], 'place': 'Riverside Path', 'cost': 0, 'gains': {'fitness': 1}},
    ],
    'free': [{'days': [1, 2], 'slots': ['evening', 'late']}, {'days': [6, 0], 'slots': ['evening']}],
    'meetTeaser': 'Old Harbor, cobblestones and warehouse light. Someone is lying flat on the street with a camera, photographing a puddle.',
    'loves': ['photowalk', 'thrift', 'museum', 'sketch'],
    'likes': ['records', 'newfood', 'pottery', 'run'],
    'hates': ['scroll', 'gym', 'budget'],
    'inviteTexts': [
        'The light\'s going to be good {when}. {act}? Bring your eyes.',
        '{act}, {when}? I need someone to stand in my shots and look confused. You\'re a natural.',
    ],
    'readyText': 'Come find me in Old Harbor. I developed a roll. You\'re in it. You should see.',
    'gatedText': 'I want to show you something, but you\'d have to see it the way I do. (Needs Creativity {rank}.)',
    'stallText': 'I\'ve been shooting a lot of empty corners lately. They used to have you in them.',
    'birthdayText': 'Birthday. I\'m 28. My mom texted "maybe this is the year you get a real job." Come take my mind off it?',
    'hangouts': [{'min': 1}, {'min': 1}, {'min': 1}, {'min': 4}, {'min': 4}, {'min': 7}, {'min': 7}],
    'scenes': {
        '1': {
            'title': 'The Puddle',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '2': {
            'title': 'Permission',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '3': {
            'title': 'Thirty-Six Frames',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '4': {
            'title': 'Nine Rejections',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '5': {
            'title': 'Mom',
            'choice': {
                'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}, {'score': 'okay', 'flirt': True}],
            },
        },
        '6': {
            'title': 'Golden Hour',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '7': {
            'title': 'The Proposal',
            'choice': {
                'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}, {'score': 'great', 'flirt': True}],
            },
        },
        '8': {
            'title': 'The Walk',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '9': {
            'title': 'Hanging the Show',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '10': {
            'title': 'Harbor Light',
            'choice': {'options': [{'score': 'great'}, {'score': 'great'}, {'score': 'great'}]},
        },
    },
    'moments': [
        {
            'id': 'jordan_zine',
            'date': '2029-07-21',
            'slot': 'evening',
            'minRank': 4,
            'name': 'Jordan\'s zine launch',
            'place': 'Old Harbor District',
            'points': 9,
        },
    ],
    'romanceable': True,
    'interestedIn': ['woman', 'man', 'nonbinary'],
    'romance': {
        'busy': [{'days': [3, 6, 0], 'slots': ['afternoon']}],
        'confess': {'warm': True},
        'confessLater': True,
        'scene10': {
            'title': 'Harbor Light',
            'choice': {'options': [{'score': 'great'}, {'score': 'great'}, {'score': 'great'}]},
        },
        'ending': 'Jordan\'s photos hang in the Harbor City Museum now. The one on their fridge at home is better.',
        'dateLoves': ['museum_night', 'riverwalk', 'records_booth'],
        'dateHates': ['dinner_home'],
        'dateLoveLine': True,
        'dateHateLine': True,
        'dateLines': {'museum_night': True, 'riverwalk': True, 'records_booth': True},
        'dateGeneric': 2,
        'first': True,
        'kiss': True,
        'night': True,
        'jealous': True,
        'breakup': True,
        'dumped': True,
        'breakupText': 'I took down the photo of you from the wall. I didn\'t throw it out. I just can\'t look at it yet.',
        'missText': 'Haven\'t shot you in ten days. My roll\'s all strangers now. I miss my favorite subject.',
        'sweetTexts': [
            'Developed a roll. You\'re in eleven of them. That\'s a statistically worrying number.',
            'Saw a dog wearing boots and thought of you. Not because you\'re a dog. Because you\'d have loved it.',
            'The plant guy waved at me today. Six years. I almost cried. I wanted you to know first.',
        ],
        'yesTexts': [
            '{spot}, {when}. I\'ll be there. Camera or no camera. Probably camera.',
            'Date. {when}. Wearing the jacket without the paint on it. Okay, less paint.',
        ],
        'stoodUpText': 'I waited. Got some good shots of an empty chair. Not the series I wanted.',
        'cancelText': 'Okay. I\'ll go shoot the sunset alone. It\'s fine. It\'s a good sunset.',
        'birthdayText': 'Birthday. Mom sent a card. It said "proud of you." First time. Come see it.',
        'secretDate': True,
    },
    'ending': 'Jordan\'s photos hang in the Harbor City Museum now. Their mom tells everyone at church.',
}
