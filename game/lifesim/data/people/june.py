# June Whitaker. Dialogue: game/story/june.rpy.
# Converted from the HTML version (the converter, tools/to_renpy.js, is in git history). This file is the source now.
# Dialogue for these lives in game/story/*.rpy.

PERSON = {
    'id': 'june',
    'name': 'June Whitaker',
    'short': 'June',
    'title': 'The Gardener in 2B',
    'color': '#c59bff',
    'bio': 'Seventy-four. Retired botanist and illustrator. Keeps a plot at the community garden and a kettle on at all hours. Goes to bed by nine.',
    'birthday': '2029-10-03',
    'gateStat': 'creativity',
    'gates': {'4': 2, '7': 3, '9': 4},
    'spots': [
        {
            'days': [1, 3, 6],
            'slots': ['morning'],
            'place': 'Larkspur Community Garden',
            'seasons': ['Spring', 'Summer', 'Fall'],
            'cost': 0,
            'gains': {'discipline': 1},
        },
        {
            'days': [2, 4],
            'slots': ['afternoon'],
            'place': 'Tea in Apartment 2B',
            'cost': 0,
            'gains': {'creativity': 1},
        },
        {
            'days': [1, 3, 6],
            'slots': ['morning'],
            'place': 'Tea in Apartment 2B',
            'seasons': ['Winter'],
            'cost': 0,
            'gains': {'creativity': 1},
        },
    ],
    'free': [{'days': [0, 1, 2, 3, 4, 5, 6], 'slots': ['morning', 'afternoon']}],
    'meetTeaser': 'An older woman on the stairs with four grocery bags and a look that dares you to offer help.',
    'loves': ['garden', 'sketch', 'cook', 'museum', 'farmers'],
    'likes': ['library', 'pottery', 'read', 'volunteer'],
    'hates': ['karaoke', 'horror', 'climbing', 'scroll'],
    'inviteTexts': [
        'Dear, would you join me for {act} {when}? I\'ll bring a thermos.',
        '{act}, {when}? My knees say no but my heart says go. -June',
    ],
    'readyText': 'Could you come by for tea soon, dear? There\'s something I\'d like to tell you.',
    'gatedText': 'I\'d love to show you my old drawings, but I think you\'d want to have a pencil in your own hand first. (Needs Creativity {rank}.)',
    'stallText': 'The kettle\'s been lonely. So have I, a little. No pressure, dear. -June',
    'birthdayText': 'I\'m seventy-five today. I don\'t feel a day over seventy-four.',
    'hangouts': [{'min': 1}, {'min': 1}, {'min': 1}, {'min': 4}, {'min': 4}, {'min': 7}, {'min': 7}],
    'scenes': {
        '1': {
            'title': 'The Stairs',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '2': {
            'title': 'Tea in 2B',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '3': {
            'title': 'The Seed Story',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '4': {
            'title': 'The Drawings',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '5': {'title': 'Again', 'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]}},
        '6': {
            'title': 'The Name',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '7': {
            'title': 'The Letter',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '8': {
            'title': 'The Diagnosis',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '9': {
            'title': 'Daniel Writes Back',
            'choice': {'options': [{'score': 'great'}, {'score': 'okay'}, {'score': 'bad'}]},
        },
        '10': {
            'title': 'The Plot',
            'choice': {'options': [{'score': 'great'}, {'score': 'great'}, {'score': 'great'}]},
        },
    },
    'moments': [
        {
            'id': 'june_harvest',
            'date': '2029-09-15',
            'slot': 'morning',
            'minRank': 3,
            'name': 'Garden harvest festival',
            'place': 'Larkspur Community Garden',
            'points': 8,
        },
    ],
    'ending': 'June found her son again, and left her garden in your hands.',
}
