# Theo Park. Dialogue: game/story/theo.rpy.
# Converted from the HTML version (the converter, tools/to_renpy.js, is in git history). This file is the source now.
# Dialogue for these lives in game/story/*.rpy.

PERSON = {
    'id': 'theo',
    'name': 'Theo Park',
    'short': 'Theo',
    'title': 'The Neighbor in 4A',
    'color': '#3ef0c0',
    'bio': 'Lives across the hall. Works days at Spin Cycle Records. Hosts the Thursday open mic at The Lantern and has never once played it himself.',
    'birthday': '2029-11-02',
    'gateStat': 'courage',
    'gates': {'4': 2, '7': 3, '9': 4},
    'spots': [
        {
            'days': [0, 1, 2, 3],
            'slots': ['late'],
            'place': 'The building rooftop',
            'cost': 0,
            'gains': {'creativity': 1},
        },
        {
            'days': [4],
            'slots': ['evening'],
            'place': 'The Lantern (open mic)',
            'cost': 5,
            'gains': {'courage': 1},
        },
        {
            'days': [5],
            'slots': ['evening'],
            'place': 'Spin Cycle Records (listening night)',
            'cost': 0,
            'gains': {'creativity': 1},
        },
    ],
    'free': [{'days': [5, 6, 0], 'slots': ['evening', 'late']}],
    'meetTeaser': 'Someone is playing guitar on the roof. Badly, then suddenly very well.',
    'loves': ['openmic', 'records', 'karaoke', 'guitar', 'photowalk'],
    'likes': ['horror', 'documentary', 'newfood', 'thrift'],
    'hates': ['gym', 'budget', 'chores'],
    'inviteTexts': [
        '{act} {when}? I need someone to make me leave the apartment.',
        'ok hear me out: {act}. {when}. you and me.',
    ],
    'readyText': 'hey. you around soon? I wrote something and I need to show someone before I chicken out',
    'gatedText': 'I want to ask you something but it\'s kind of a big ask. Like stage-level brave. (Needs Courage {rank}.)',
    'stallText': 'the roof\'s been quiet. not that I\'m keeping track',
    'birthdayText': 'it\'s my birthday. I\'m 29. I\'m going to sit on the roof and be dramatic about it',
    'hangouts': [{'min': 1}, {'min': 1}, {'min': 1}, {'min': 4}, {'min': 4}, {'min': 7}, {'min': 7}],
    'scenes': {
        '1': {
            'title': 'The Roof',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '2': {
            'title': 'The Notebook',
            'choice': {'options': [{'score': 'great'}, {'score': 'bad'}, {'score': 'okay'}]},
        },
        '3': {
            'title': 'The Radio',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '4': {
            'title': 'Thursday',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '5': {
            'title': 'The Stairwell',
            'choice': {
                'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}, {'score': 'great', 'flirt': True}],
            },
        },
        '6': {
            'title': 'One Song',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '7': {
            'title': 'Harmony',
            'choice': {
                'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}, {'score': 'great', 'flirt': True}],
            },
        },
        '8': {
            'title': 'Jules Calls',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '9': {
            'title': 'The Headline',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '10': {'title': '4B', 'choice': {'options': [{'score': 'great'}, {'score': 'great'}, {'score': 'great'}]}},
    },
    'moments': [
        {
            'id': 'theo_set',
            'date': '2029-09-29',
            'slot': 'evening',
            'minRank': 5,
            'name': 'Theo\'s first real set',
            'place': 'The Lantern',
            'points': 10,
        },
    ],
    'romanceable': True,
    'interestedIn': ['woman', 'man', 'nonbinary'],
    'romance': {
        'busy': [],
        'confess': {'warm': True},
        'confessLater': True,
        'scene10': {'title': '4B', 'choice': {'options': [{'score': 'great'}, {'score': 'great'}, {'score': 'great'}]}},
        'ending': 'Theo plays his own songs now, in front of people, on purpose. The last one every night is still "4B," and he still looks at you when he sings it.',
        'dateLoves': ['records_booth', 'stargaze', 'lantern'],
        'dateHates': ['nightmarket'],
        'dateLoveLine': True,
        'dateHateLine': True,
        'dateLines': {'records_booth': True, 'stargaze': True, 'lantern': True},
        'dateGeneric': 2,
        'first': True,
        'kiss': True,
        'night': True,
        'jealous': True,
        'breakup': True,
        'dumped': True,
        'breakupText': 'I\'m going to keep my door shut for a bit. It\'s not you. It\'s mostly not you.',
        'missText': 'Haven\'t heard your door in days. I\'m not listening for it. I am listening for it.',
        'sweetTexts': [
            'Left something on your doormat. It\'s a song. On a napkin. Don\'t read it in front of me.',
            'Can\'t sleep. Thinking about you. That\'s it, that\'s the text.',
            'The roof door finally got fixed. I kind of miss it sticking.',
        ],
        'yesTexts': [
            '{spot}, {when}?? Yes. Okay. Yes. I\'m calm.',
            'A date. With you. {when}. I\'m going to change my shirt three times.',
        ],
        'stoodUpText': 'I waited. It\'s fine. I wrote a song about it. It\'s not a good song.',
        'cancelText': 'Oh. Okay. Totally fine. Next time.',
        'birthdayText': 'It\'s my birthday. I\'m not doing anything. Except, maybe, you? Doing something with you, I mean. Not. You know what I mean.',
        'secretDate': True,
    },
    'ending': 'Theo plays his own songs now, in front of people, on purpose.',
}
