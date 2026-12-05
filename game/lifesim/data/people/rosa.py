# Rosa Delgado. Dialogue: game/story/rosa.rpy.
# Converted from the HTML version (the converter, tools/to_renpy.js, is in git history). This file is the source now.
# Dialogue for these lives in game/story/*.rpy.

PERSON = {
    'id': 'rosa',
    'name': 'Rosa Delgado',
    'short': 'Rosa',
    'title': 'The Café Owner',
    'color': '#ff8a3d',
    'bio': 'Runs Juniper Café, which her mother opened in 1989. Works too much. Has no patience for people who tell her what she wants to hear.',
    'birthday': '2029-08-14',
    'gateStat': 'discipline',
    'gates': {'4': 2, '7': 3, '9': 4},
    'spots': [
        {
            'days': [2, 3, 4, 5, 6],
            'slots': ['afternoon'],
            'place': 'Juniper Café',
            'cost': 5,
            'gains': {'charm': 1},
        },
        {
            'days': [1],
            'slots': ['evening'],
            'place': 'Rosa\'s kitchen (Monday supper)',
            'cost': 0,
            'gains': {'creativity': 1},
        },
        {
            'days': [0],
            'slots': ['morning'],
            'place': 'Larkspur Square (market)',
            'seasons': ['Spring', 'Summer', 'Fall'],
            'cost': 0,
            'gains': {'fitness': 1},
        },
    ],
    'free': [{'days': [0, 1], 'slots': ['afternoon', 'evening']}, {'days': [5], 'slots': ['evening']}],
    'meetTeaser': 'The café down the block. The woman behind the counter looks like she hasn\'t slept since 1989.',
    'loves': ['cook', 'farmers', 'pottery', 'mealprep'],
    'likes': ['thrift', 'museum', 'records', 'budget'],
    'hates': ['karaoke', 'horror', 'scroll'],
    'inviteTexts': [
        'Day off {when}. Want to come to {act} with me? Don\'t make it weird.',
        'I need to get out of the café. {act}, {when}?',
    ],
    'readyText': 'Hey. Can you come by the café soon? I want to talk about something.',
    'gatedText': 'I want to show you something, but you\'d have to be good with numbers. Like, actually good. (Needs Discipline {rank}.)',
    'stallText': 'Haven\'t seen you at the counter in a while. Your usual misses you. I don\'t. (I do.)',
    'birthdayText': 'It\'s my birthday. Nobody at the café knows. Keep it that way.',
    'hangouts': [{'min': 1}, {'min': 1}, {'min': 1}, {'min': 4}, {'min': 4}, {'min': 7}, {'min': 7}],
    'scenes': {
        '1': {
            'title': 'Juniper Café',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '2': {
            'title': 'The Lavender Problem',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '3': {
            'title': 'The Notebook',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '4': {
            'title': 'The Books',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '5': {
            'title': 'The Offer',
            'choice': {
                'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}, {'score': 'okay', 'flirt': True}],
            },
        },
        '6': {
            'title': 'Bad Day',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '7': {
            'title': 'The Plan',
            'choice': {
                'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}, {'score': 'great', 'flirt': True}],
            },
        },
        '8': {'title': 'Mateo', 'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]}},
        '9': {
            'title': 'The Phone Call',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '10': {
            'title': 'Juniper, Year One',
            'choice': {'options': [{'score': 'great'}, {'score': 'great'}, {'score': 'great'}]},
        },
    },
    'moments': [
        {
            'id': 'rosa_anniv',
            'date': '2029-06-09',
            'slot': 'evening',
            'minRank': 3,
            'name': 'Juniper Café anniversary party',
            'place': 'Juniper Café',
            'points': 8,
        },
    ],
    'romanceable': True,
    'interestedIn': ['man', 'nonbinary'],
    'romance': {
        'busy': [{'days': [2, 3, 4, 5, 6], 'slots': ['morning', 'afternoon']}],
        'confess': {'warm': True},
        'confessLater': True,
        'scene10': {
            'title': 'Juniper, Year One',
            'choice': {'options': [{'score': 'great'}, {'score': 'great'}, {'score': 'great'}]},
        },
        'ending': 'Rosa kept Juniper Café and made it her own, and the apartment upstairs has two names on the mailbox now.',
        'dateLoves': ['dinner_home', 'nightmarket', 'museum_night'],
        'dateHates': ['lantern'],
        'dateLoveLine': True,
        'dateHateLine': True,
        'dateLines': {'dinner_home': True, 'nightmarket': True, 'stargaze': True},
        'dateGeneric': 2,
        'first': True,
        'kiss': True,
        'night': True,
        'jealous': True,
        'breakup': True,
        'dumped': True,
        'breakupText': 'Your usual is still your usual. That\'s all I can do right now.',
        'missText': 'Haven\'t seen you in over a week. I\'m not mad. I\'m just counting. I count everything.',
        'sweetTexts': [
            'Saved you the corner table. Don\'t let it go to your head.',
            'Mateo asked who I keep smiling at my phone for. I said the supplier. He doesn\'t believe me.',
            'Burnt a whole tray thinking about you. Unacceptable. Come by.',
        ],
        'yesTexts': [
            '{spot}, {when}. Yes. Don\'t be late, I hate late.',
            'A date. {when}. I\'m putting it in the book in pen.',
        ],
        'stoodUpText': 'I closed early. For you. I don\'t close early for anybody.',
        'cancelText': 'Fine. Rain check. I hate rain checks.',
        'birthdayText': 'It\'s my birthday. You\'re the only one who knows. Keep it that way. (Come by tonight.)',
        'secretDate': True,
    },
    'ending': 'Rosa kept Juniper Café, and she made it her own.',
}
