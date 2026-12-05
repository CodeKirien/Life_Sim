# Kai Moreno. Dialogue: game/story/kai.rpy.
# Converted from the HTML version (the converter, tools/to_renpy.js, is in git history). This file is the source now.
# Dialogue for these lives in game/story/*.rpy.

PERSON = {
    'id': 'kai',
    'name': 'Kai Moreno',
    'short': 'Kai',
    'title': 'The Bartender',
    'color': '#ff6fb5',
    'bio': 'Runs the bar at The Lantern like a magic act. Knows everyone\'s order and nobody\'s business. Never talks about Miami, or the kitchen he walked out of.',
    'birthday': '2029-07-02',
    'gateStat': 'charm',
    'gates': {'4': 2, '7': 3, '9': 4},
    'spots': [
        {'days': [2, 3, 0], 'slots': ['late'], 'place': 'The Lantern', 'cost': 8, 'gains': {'charm': 1}},
        {
            'days': [0],
            'slots': ['afternoon'],
            'place': 'Gull Point Beach',
            'seasons': ['Spring', 'Summer', 'Fall'],
            'cost': 0,
            'gains': {'fitness': 1},
        },
        {
            'days': [0],
            'slots': ['afternoon'],
            'place': 'Night Market Row',
            'seasons': ['Winter'],
            'cost': 6,
            'gains': {'courage': 1},
        },
    ],
    'free': [
        {'days': [1], 'slots': ['afternoon', 'evening', 'late']},
        {'days': [0], 'slots': ['afternoon', 'evening']},
    ],
    'meetTeaser': 'A slow weeknight at The Lantern. The bartender is flipping a bottle like it owes him money.',
    'loves': ['newfood', 'karaoke', 'cook', 'records'],
    'likes': ['openmic', 'thrift', 'photowalk', 'swim'],
    'hates': ['budget', 'library', 'chores'],
    'inviteTexts': [
        'Night off {when}. {act}? I\'ll bring the bad decisions, you bring the good ones.',
        '{act}, {when}. Say yes, I already told the bouncer you\'re my plus-one.',
    ],
    'readyText': 'Swing by the bar soon? Slow night. I\'ll make you something that isn\'t on the menu.',
    'gatedText': 'I\'d tell you more, but you\'d have to be able to keep up with me. Charm-wise. (Needs Charm {rank}.)',
    'stallText': 'Your stool\'s getting cold. Someone almost sat in it. I stopped them. Physically.',
    'birthdayText': 'Birthday. I don\'t do birthdays. I do, however, do free drinks for people who show up.',
    'hangouts': [{'min': 1}, {'min': 1}, {'min': 1}, {'min': 4}, {'min': 4}, {'min': 7}, {'min': 7}],
    'scenes': {
        '1': {
            'title': 'Last Call',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '2': {
            'title': 'The Regulars',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '3': {
            'title': 'Karaoke Rules',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '4': {
            'title': 'The Knife',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '5': {
            'title': 'Mari',
            'choice': {
                'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}, {'score': 'great', 'flirt': True}],
            },
        },
        '6': {
            'title': 'The Kitchen',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '7': {
            'title': 'The Toast',
            'choice': {
                'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}, {'score': 'great', 'flirt': True}],
            },
        },
        '8': {'title': 'Miami', 'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]}},
        '9': {
            'title': 'Mondays',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '10': {
            'title': 'Twelve Seats',
            'choice': {'options': [{'score': 'great'}, {'score': 'great'}, {'score': 'great'}]},
        },
    },
    'moments': [
        {
            'id': 'kai_test',
            'date': '2029-11-12',
            'slot': 'late',
            'minRank': 5,
            'name': 'Kai\'s secret after-hours tasting',
            'place': 'The Lantern',
            'points': 9,
        },
    ],
    'romanceable': True,
    'interestedIn': ['man', 'nonbinary'],
    'romance': {
        'busy': [{'days': [4, 5, 6], 'slots': ['evening', 'late']}],
        'confess': {'warm': True},
        'confessLater': True,
        'scene10': {
            'title': 'Twelve Seats',
            'choice': {'options': [{'score': 'great'}, {'score': 'great'}, {'score': 'great'}]},
        },
        'ending': 'Kai cooks on Mondays now, for twelve people and one regular. The regular always gets seat one.',
        'dateLoves': ['nightmarket', 'bonfire', 'dinner_home'],
        'dateHates': ['lantern'],
        'dateLoveLine': True,
        'dateHateLine': True,
        'dateLines': {'nightmarket': True, 'dinner_home': True, 'bonfire': True},
        'dateGeneric': 2,
        'first': True,
        'kiss': True,
        'night': True,
        'jealous': True,
        'breakup': True,
        'dumped': True,
        'breakupText': 'Stool\'s still yours if you want it. I\'ll just be at the other end of the bar for a while.',
        'missText': 'Ten days, no you. I\'ve been making your drink and drinking it myself. Not great for business.',
        'sweetTexts': [
            'Made a new drink. Named it after you. It\'s sweet with a kick. Accurate.',
            'Slow night. Thinking about you instead of wiping the bar. The bar\'s sticky. Your fault.',
            'Mari says hi. Mari says a lot of things about you. All good. Suspiciously good.',
        ],
        'yesTexts': [
            '{spot}, {when}? Taking the night off. I never take the night off.',
            'Date. {when}. I\'ll bring the charm. You bring the face.',
        ],
        'stoodUpText': 'Got stood up on my night off. Rookie move. Mine, for expecting you.',
        'cancelText': 'No worries. I\'ll pick up the shift. Somebody has to get the tips.',
        'birthdayText': 'My birthday. I made myself a cake. I\'d rather share it. Hint.',
        'secretDate': True,
    },
    'ending': 'Kai cooks on Mondays now, for twelve people. His father came in February and asked for the recipe.',
}
