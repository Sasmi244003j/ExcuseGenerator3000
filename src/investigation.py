
from evidence import collect_clue




study = {
    "name": "Study",
    "description": "The room where Edward Blackwood was found dead.",

    "clues": [

        {
            "name": "Torn financial ledger",
            "description": "A torn page showing company money transferred into an account controlled by Richard.",
            "is_evidence": True,
            "related_suspects": ["Richard"]
        },

        {
            "name": "Broken wristwatch",
            "description": "Edward's wristwatch stopped at 10:30 PM.",
            "is_evidence": True,
            "related_suspects": [],

            "timeline_event": {
                "source_id": "clue_broken_wristwatch",
                "time": "10:30 PM",
                "person": "Edward",
                "related_suspect": None,
                "location": "Study",
                "description": "Edward's wristwatch stopped at 10:30 PM."
            }
        },

        {
            "name": "Missing document",
            "description": "A page from Edward's company financial records is missing.",
            "is_evidence": True,
            "related_suspects": ["Richard"]
        }
    ]
}


library = {
    "name": "Library",
    "description": "A quiet room containing Edward's business records and telephone.",

    "clues": [

        {
            "name": "Telephone record",
            "description": "No outgoing call was recorded between 10:20 PM and 10:40 PM.",
            "is_evidence": True,
            "related_suspects": ["Richard"],

            "contradiction": {
                "suspect": "Richard",
                "statement": "alibi",
                "reason": "No outgoing call was recorded during the time Richard claimed he was making one."
            },

            "timeline_event": {
                "source_id": "clue_telephone_record",
                "time": "10:20 PM",
                "person": "Richard",
                "related_suspect": "Richard",
                "location": "Library",
                "description": "Telephone records show no outgoing call between 10:20 PM and 10:40 PM.",
                "conflict": True,
                "conflict_reason": "Richard claimed he was making a phone call, but the telephone record shows no outgoing call."
            }
        },

        {
            "name": "Richard's notebook",
            "description": "Handwritten calculations matching suspicious financial transfers.",
            "is_evidence": True,
            "related_suspects": ["Richard"]
        }
    ]
}


kitchen = {
    "name": "Kitchen",
    "description": "The mansion kitchen where James prepared dinner.",

    "clues": [

        {
            "name": "Dinner preparation list",
            "description": "A list showing James was assigned to prepare dinner that evening.",
            "is_evidence": True,
            "related_suspects": ["James"]
        },

        {
            "name": "Kitchen clock",
            "description": "The kitchen clock was ten minutes ahead of the actual time.",
            "is_evidence": False,
            "related_suspects": ["James"]
        }
    ]
}


garden = {
    "name": "Garden",
    "description": "The garden maintained by Henry.",

    "clues": [

        {
            "name": "Garden tools",
            "description": "Henry's gardening tools were left outside.",
            "is_evidence": False,
            "related_suspects": ["Henry"]
        },

        {
            "name": "Cottage sale notice",
            "description": "Edward intended to sell Henry's cottage.",
            "is_evidence": True,
            "related_suspects": ["Henry"]
        }
    ]
}


hallway = {
    "name": "Upstairs hallway",
    "description": "The hallway outside the bedrooms.",

    "clues": [

        {
            "name": "Cleaning schedule",
            "description": "Emily was assigned to clean the hallway that evening.",
            "is_evidence": True,
            "related_suspects": ["Emily"]
        },

        {
            "name": "Dismissal letter",
            "description": "Edward threatened to dismiss Emily.",
            "is_evidence": True,
            "related_suspects": ["Emily"]
        }
    ]
}


bedroom = {
    "name": "Bedroom",
    "description": "Victoria's bedroom.",

    "clues": [

        {
            "name": "Revised will",
            "description": "Edward planned to change the property distribution.",
            "is_evidence": True,
            "related_suspects": ["Victoria"]
        },

        {
            "name": "Open book",
            "description": "A book was left open beside Victoria's reading chair.",
            "is_evidence": False,
            "related_suspects": ["Victoria"]
        }
    ]
}


locations = [
    study,
    library,
    kitchen,
    garden,
    hallway,
    bedroom
]




def display_locations():

    number = 1

    for location in locations:

        print(f"{number}. {location.get('name')}")

        number += 1




def search_locations():

    print("\n========== SEARCH LOCATIONS ==========")

    display_locations()

    try:

        choice = int(input("\nSelect location: "))

        if choice < 1 or choice > len(locations):

            print("Invalid location!")
            return

        selected_location = locations[choice - 1]

        print(f"\nLocation: {selected_location.get('name')}")
        print(selected_location.get("description"))

        clues = selected_location.get("clues")

        number = 1

        for clue in clues:

            print(f"{number}. {clue.get('name')}")

            number += 1

        clue_choice = int(input("\nSelect clue to inspect: "))

        if clue_choice < 1 or clue_choice > len(clues):

            print("Invalid clue!")
            return

        selected_clue = clues[clue_choice - 1]

        print(f"\nClue: {selected_clue.get('name')}")
        print(selected_clue.get("description"))

        collect_clue(
            selected_clue,
            selected_location.get("name")
        )

    except ValueError:

        print("Please enter a valid number!")
