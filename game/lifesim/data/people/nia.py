# Nia Okafor. Dialogue: game/story/nia.rpy.
# Converted from the HTML version (the converter, tools/to_renpy.js, is in git history). This file is the source now.
# Dialogue for these lives in game/story/*.rpy.

PERSON = {
    'id': 'nia',
    'name': 'Nia Okafor',
    'short': 'Nia',
    'title': 'The Scholar',
    'color': '#ffd84a',
    'bio': 'PhD candidate in urban ecology, studying why some streets are ten degrees hotter than others. The landlord\'s daughter. Sharp, dry, and running on fumes.',
    'birthday': '2030-01-09',
    'gateStat': 'knowledge',
    'gates': {'4': 2, '7': 3, '9': 4},
    'spots': [
        {
            'days': [1, 2, 3, 4, 5],
            'slots': ['afternoon'],
            'place': 'Eastside Public Library',
            'cost': 0,
            'gains': {'knowledge': 1},
            'closed': 'federal',
        },
        {
            'days': [3],
            'slots': ['evening'],
            'place': 'Golden Fold Dumpling House',
            'cost': 9,
            'gains': {'knowledge': 1},
        },
        {
            'days': [0],
            'slots': ['evening'],
            'place': 'Suds & Spins Laundromat',
            'cost': 4,
            'gains': {'discipline': 1},
        },
    ],
    'free': [{'days': [1, 2, 3, 4, 5], 'slots': ['evening']}, {'days': [6], 'slots': ['afternoon']}],
    'meetTeaser': 'The library\'s best table, by the window. Someone has claimed it with an alarming number of books.',
    'loves': ['library', 'museum', 'documentary', 'run', 'nightclass'],
    'likes': ['newfood', 'records', 'cook', 'garden'],
    'hates': ['karaoke', 'scroll', 'thrift'],
    'inviteTexts': [
        'I need to not be at my desk. {act}, {when}. Say yes before I change my mind.',
        '{act} {when}? I\'ll bring the snacks. You bring the conversation.',
    ],
    'readyText': 'Are you free soon? I need to think out loud at someone who won\'t just nod.',
    'gatedText': 'I\'d ask you to read my chapter, but you\'d need to actually follow it. No offense. (Needs Knowledge {rank}.)',
    'stallText': 'The window table has been suspiciously available. Just noting it.',
    'birthdayText': 'Turning 30 today. My dad got me a stethoscope "as a joke." It was not a joke.',
    'hangouts': [{'min': 1}, {'min': 1}, {'min': 1}, {'min': 4}, {'min': 4}, {'min': 7}, {'min': 7}],
    'scenes': {
        '1': {
            'title': 'The Window Table',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '2': {'title': 'Okafor', 'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]}},
        '3': {
            'title': 'Heat Islands',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '4': {'title': 'Fine', 'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]}},
        '5': {
            'title': 'The Other Version',
            'choice': {
                'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}, {'score': 'okay', 'flirt': True}],
            },
        },
        '6': {
            'title': 'Red Ink',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '7': {
            'title': 'Chapter Three',
            'choice': {
                'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}, {'score': 'great', 'flirt': True}],
            },
        },
        '8': {
            'title': 'The Sensors',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '9': {
            'title': 'The Mock Defense',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '10': {
            'title': 'Dr. Okafor',
            'choice': {'options': [{'score': 'great'}, {'score': 'great'}, {'score': 'great'}]},
        },
    },
    'moments': [
        {
            'id': 'nia_talk',
            'date': '2029-10-18',
            'slot': 'afternoon',
            'minRank': 5,
            'name': 'Nia\'s conference talk',
            'place': 'Harbor University, Hall B',
            'points': 9,
        },
    ],
    'romanceable': True,
    'interestedIn': ['woman', 'nonbinary'],
    'romance': {
        'busy': [{'days': [1, 2, 3, 4, 5], 'slots': ['morning']}],
        'confess': {'warm': True},
        'confessLater': True,
        'scene10': {
            'title': 'Dr. Okafor',
            'choice': {'options': [{'score': 'great'}, {'score': 'great'}, {'score': 'great'}]},
        },
        'ending': 'Nia became Dr. Okafor, and then went out and planted the trees. One of them, on the corner of your street, has a little plaque with both your names.',
        'dateLoves': ['museum_night', 'riverwalk', 'nightmarket'],
        'dateHates': ['skating'],
        'dateLoveLine': True,
        'dateHateLine': True,
        'dateLines': {'museum_night': True, 'riverwalk': True, 'nightmarket': True},
        'dateGeneric': 2,
        'first': True,
        'kiss': True,
        'night': True,
        'jealous': True,
        'breakup': True,
        'dumped': True,
        'breakupText': 'Please don\'t come by the library for a while. I need to be able to concentrate there.',
        'missText': 'You\'ve been gone ten days. I counted. I\'m a scientist. I count things.',
        'sweetTexts': [
            'Wrote 1,200 words today. 40 of them were your name in the margin. Deleting those.',
            'There\'s a tree on 4th Street I think you\'d like. That\'s not a metaphor. It\'s a really good tree.',
            'Golden Fold on Wednesday? I\'ll let you have the last dumpling. Probably.',
        ],
        'yesTexts': [
            '{spot}, {when}. Accepted with minor revisions: you\'re paying.',
            'A date. {when}. Calendar invite sent. I\'m joking. I did send one.',
        ],
        'stoodUpText': 'I sat there for an hour and graded papers. Very romantic. Thank you.',
        'cancelText': 'Fine. More time for chapter four. (I\'m disappointed, that was a statement of fact.)',
        'birthdayText': 'Birthday. Don\'t get me anything. Unless it\'s you, showing up. That I\'d accept.',
        'secretDate': True,
    },
    'ending': 'Nia became Dr. Okafor, and then went out and planted the trees.',
}
