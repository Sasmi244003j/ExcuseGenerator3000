
from timeline import add_event, convert_time


# ================= SUSPECT DATABASE =================

james = {
    "name": "James",
    "age": 45,
    "occupation": "Butler",
    "motive": "Financial problems",
    "alibi": "Preparing dinner in the kitchen",
    "relationship": "Employee",
    "is_guilty": False,

    "timeline": {
        "start_time": "10:00 PM",
        "end_time": "10:45 PM",
        "location": "Kitchen",
        "description": "James claims he was preparing dinner."
    }
}


victoria = {
    "name": "Victoria",
    "age": 38,
    "occupation": "Businesswoman",
    "motive": "Property sharing problems",
    "alibi": "Reading a book in her bedroom",
    "relationship": "Wife",
    "is_guilty": False,

    "timeline": {
        "start_time": "10:00 PM",
        "end_time": "10:45 PM",
        "location": "Bedroom",
        "description": "Victoria claims she was reading a book."
    }
}


richard = {
    "name": "Richard",
    "age": 42,
    "occupation": "Business Partner",
    "motive": "Secretly stealing company money",
    "alibi": "Making a phone call in the library",
    "relationship": "Business partner",
    "is_guilty": True,

    "timeline": {
        "start_time": "10:20 PM",
        "end_time": "10:40 PM",
        "location": "Library",
        "description": "Richard claims he was making a phone call."
    }
}


henry = {
    "name": "Henry",
    "age": 56,
    "occupation": "Gardener",
    "motive": "Edward planned to sell his cottage",
    "alibi": "Working outside in the garden",
    "relationship": "Employee",
    "is_guilty": False,

    "timeline": {
        "start_time": "10:00 PM",
        "end_time": "10:45 PM",
        "location": "Garden",
        "description": "Henry claims he was working in the garden."
    }
}


emily = {
    "name": "Emily",
    "age": 27,
    "occupation": "Maid",
    "motive": "Edward threatened to dismiss her",
    "alibi": "Cleaning the upstairs hallway",
    "relationship": "Employee",
    "is_guilty": False,

    "timeline": {
        "start_time": "10:00 PM",
        "end_time": "10:45 PM",
        "location": "Upstairs hallway",
        "description": "Emily claims she was cleaning the hallway."
    }
}


suspects = [james, victoria, richard, henry, emily]


# ================= VIEW SUSPECTS =================

def display_suspects_name():

    number = 1

    for suspect in suspects:

        print(f"{number}. {suspect.get('name')}")

        number += 1


def view_suspect():

    print("\n========== SUSPECTS ==========")

    display_suspects_name()


def inspect_suspects():

    view_suspect()

    try:

        choice = int(input("Select a suspect: "))

        if choice < 1 or choice > len(suspects):
            print("Invalid suspect number!")
            return

        suspect = suspects[choice - 1]

        print("\n========== SUSPECT DETAILS ==========")

        print(f"Name: {suspect.get('name')}")
        print(f"Age: {suspect.get('age')}")
        print(f"Occupation: {suspect.get('occupation')}")
        print(f"Relationship: {suspect.get('relationship')}")
        print(f"Motive: {suspect.get('motive')}")
        print(f"Alibi: {suspect.get('alibi')}")

    except ValueError:
        print("Please enter a valid number!")


# ================= ADD ALIBI TO TIMELINE =================

def add_suspect_timeline(suspect):

    details = suspect.get("timeline")

    if details is None:
        return

    start = convert_time(details.get("start_time"))
    end = convert_time(details.get("end_time"))

    if start is None or end is None:
        print("Invalid alibi time information!")
        return

    event = {
        "source_id": f"alibi_{suspect.get('name').lower()}",
        "time": details.get("start_time"),
        "time_value": start,
        "start_time": start,
        "end_time": end,
        "person": suspect.get("name"),
        "location": details.get("location"),
        "description": details.get("description"),
        "source_type": "suspect_statement",
        "source": f"{suspect.get('name')}'s interview",
        "related_suspect": suspect.get("name"),
        "status": "unverified"
    }

    added = add_event(event)

    if added:
        print("Suspect's alibi added to timeline!")
    else:
        print("This alibi is already in the timeline.")


# ================= INTERVIEW QUESTIONS =================

def interview_suspects():

    view_suspect()

    try:

        choice = int(input("\nSelect suspect to interview: "))

        if choice < 1 or choice > len(suspects):
            print("Invalid suspect number!")
            return

        selected_suspect = suspects[choice - 1]

        while True:

            print(f"\n========== INTERVIEW: {selected_suspect.get('name')} ==========")

            print("1. Ask about relationship")
            print("2. Ask about alibi")
            print("3. Ask about motive")
            print("4. End interview")

            question = int(input("Select a question: "))

            match question:

                case 1:
                    print("Relationship:", selected_suspect.get("relationship"))

                case 2:
                    print("Alibi:", selected_suspect.get("alibi"))

                    add_suspect_timeline(selected_suspect)

                case 3:
                    print("Motive:", selected_suspect.get("motive"))

                case 4:
                    print("Interview ended.")
                    break

                case _:
                    print("Invalid question!")

    except ValueError:
        print("Please enter a valid number!")
