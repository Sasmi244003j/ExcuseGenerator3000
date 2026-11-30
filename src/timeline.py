

timeline = []




def convert_time(time):

    try:
        parts = time.strip().upper().split()

        clock = parts[0]
        period = parts[1]

        hour, minute = clock.split(":")

        hour = int(hour)
        minute = int(minute)

        if hour < 1 or hour > 12 or minute < 0 or minute > 59:
            return None

        if period not in ["AM", "PM"]:
            return None

        if period == "AM" and hour == 12:
            hour = 0

        elif period == "PM" and hour != 12:
            hour += 12

        return hour * 60 + minute

    except (ValueError, IndexError):
        return None




def check_duplicate_event(event):

    for item in timeline:

        if item.get("source_id") == event.get("source_id"):
            return True

    return False


def add_event(event):

    if check_duplicate_event(event):
        return False

    new_event = event.copy()

    timeline.append(new_event)

    return True




def sort_timeline():

    timeline.sort(
        key=lambda item: item.get("time_value", 0)
    )




def view_timeline():

    print("\n========== INVESTIGATION TIMELINE ==========")

    if len(timeline) == 0:
        print("No timeline events discovered yet!")
        return

    sort_timeline()

    for item in timeline:

        print("\n--------------------------------------")

        print(f"Time: {item.get('time')}")
        print(f"Person: {item.get('person')}")
        print(f"Location: {item.get('location')}")
        print(f"Description: {item.get('description')}")
        print(f"Source: {item.get('source')}")
        print(f"Type: {item.get('source_type')}")
        print(f"Status: {item.get('status')}")





def view_suspect_timeline():

    name = input("\nEnter suspect name: ").strip().lower()

    found = False

    sort_timeline()

    print(f"\n========== {name.upper()}'S TIMELINE ==========")

    for item in timeline:

        suspect = item.get("related_suspect")

        if suspect is not None and suspect.lower() == name:

            print(f"\nTime: {item.get('time')}")
            print(f"Location: {item.get('location')}")
            print(f"Description: {item.get('description')}")
            print(f"Source: {item.get('source')}")

            found = True

    if not found:
        print("No events found for this suspect.")




def view_location_timeline():

    name = input("\nEnter location name: ").strip().lower()

    found = False

    sort_timeline()

    print(f"\n========== {name.upper()} TIMELINE ==========")

    for item in timeline:

        location = item.get("location")

        if location is not None and location.lower() == name:

            print(f"\nTime: {item.get('time')}")
            print(f"Person: {item.get('person')}")
            print(f"Description: {item.get('description')}")
            print(f"Source: {item.get('source')}")

            found = True

    if not found:
        print("No events found at this location.")




def analyze_timeline():

    print("\n========== TIMELINE ANALYSIS ==========")

    if len(timeline) == 0:
        print("No timeline events available.")
        return

    unverified = 0
    evidence_count = 0
    confirmed = 0
    unresolved = 0

    for item in timeline:

        status = item.get("status")

        if status == "unverified":
            unverified += 1

        elif status == "evidence_recorded":
            evidence_count += 1

        elif status == "confirmed":
            confirmed += 1

        elif status == "unresolved":
            unresolved += 1

    print(f"Total events: {len(timeline)}")
    print(f"Unverified events: {unverified}")
    print(f"Evidence records: {evidence_count}")
    print(f"Confirmed events: {confirmed}")
    print(f"Unresolved events: {unresolved}")

    print("\nEvents requiring investigation:")

    found = False

    for item in timeline:

        if item.get("status") in ["unverified", "unresolved"]:

            print(f"\n{item.get('time')} - {item.get('person')}")
            print(item.get("description"))

            found = True

    if not found:
        print("No unresolved events.")

    print("=======================================")




def check_alibi_conflicts():

    print("\n========== TIMELINE CONFLICTS ==========")

    found = False

    for item in timeline:

        if item.get("conflict") is True:

            print(f"\nSuspect: {item.get('related_suspect')}")
            print(f"Evidence: {item.get('source')}")
            print(f"Reason: {item.get('conflict_reason')}")

            found = True

    if not found:
        print("No timeline conflicts recorded.")

    print("========================================")




def timeline_summary():

    print("\n========== TIMELINE SUMMARY ==========")

    suspect_statements = 0
    physical_evidence = 0
    confirmed_events = 0

    for item in timeline:

        source_type = item.get("source_type")

        if source_type == "suspect_statement":
            suspect_statements += 1

        elif source_type == "physical_evidence":
            physical_evidence += 1

        elif source_type == "confirmed_event":
            confirmed_events += 1

    print(f"Total events: {len(timeline)}")
    print(f"Suspect statements: {suspect_statements}")
    print(f"Physical evidence: {physical_evidence}")
    print(f"Confirmed events: {confirmed_events}")

    print("======================================")




def timeline_menu():

    while True:

        print("\n========== TIMELINE MENU ==========")

        print("1. View complete timeline")
        print("2. View suspect timeline")
        print("3. View location timeline")
        print("4. Analyze timeline")
        print("5. Check timeline conflicts")
        print("6. Timeline summary")
        print("7. Return to main menu")

        try:

            choice = int(input("Enter your choice: "))

            match choice:

                case 1:
                    view_timeline()

                case 2:
                    view_suspect_timeline()

                case 3:
                    view_location_timeline()

                case 4:
                    analyze_timeline()

                case 5:
                    check_alibi_conflicts()

                case 6:
                    timeline_summary()

                case 7:
                    break

                case _:
                    print("Invalid choice!")

        except ValueError:
            print("Please enter a valid number!")
