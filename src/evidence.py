
from timeline import add_event, convert_time

discovered_list = []




def check_duplicate(clue):

    for i in discovered_list:

        if isinstance(i, dict):

            if clue.get("name") == i.get("name"):
                return True

    return False




def check_evidence(clue):

    if clue.get("is_evidence") is True:
        return True

    return False



def collect_clue(clue, location):

    print("\n========== DEBUGGING ==========")

    print("Clue name:", clue.get("name"))
    print("Contradiction data:", clue.get("contradiction"))
    print("Timeline data:", clue.get("timeline_event"))

    if check_duplicate(clue):
        print("Already Exist!")
        return

    if check_evidence(clue):

        evidence = {
            "name": clue.get("name"),
            "description": clue.get("description"),
            "location": location,
            "related_suspect": clue.get("related_suspect"),
            "contradiction": clue.get("contradiction")
        }

        discovered_list.append(evidence)

        print("\nCalling contradiction function...")

        from contradiction import discover_contradiction

        discover_contradiction(evidence)

        print("\nCalling timeline function...")

        timeline_details = clue.get("timeline_event")

        if timeline_details is not None:

            time = timeline_details.get("time")

            event = {
                "source_id": timeline_details.get("source_id"),
                "time": time,
                "time_value": convert_time(time),
                "person": timeline_details.get("person"),
                "location": location,
                "description": timeline_details.get("description"),
                "source_type": "physical_evidence",
                "source": clue.get("name"),
                "related_suspect": timeline_details.get("related_suspect"),
                "status": "evidence_recorded",
                "conflict": timeline_details.get("conflict", False),
                "conflict_reason": timeline_details.get("conflict_reason")
            }

            print("Event being added:", event)

            added = add_event(event)

            print("Was event added?", added)
            print("Current timeline length:", len(__import__("timeline").timeline))

            if added:
                print("Timeline event added!")

        else:
            print("ERROR: No timeline_event found!")

        print("New Evidence Added!")

    else:
        print("It is not evidence!")






def view_evidence_board():

    print("\n========== EVIDENCE BOARD ==========")

    number = 1

    for i in discovered_list:

        if not isinstance(i, dict):
            continue

        print(f"\nEvidence {number}")
        print(f"Name        : {i.get('name')}")
        print(f"Description : {i.get('description')}")
        print(f"Location    : {i.get('location')}")

        number += 1

    if number == 1:
        print("No evidence discovered yet!")






def create_investigation_report():

    print("\n========== INVESTIGATION REPORT ==========")

    print("Total number of evidences:", len(discovered_list))

    print("\nNames of evidences:")

    num = 1

    for i in discovered_list:

        if not isinstance(i, dict):
            continue

        print(f"{num}. {i.get('name')} ------> {i.get('location')}")

        num += 1

    
