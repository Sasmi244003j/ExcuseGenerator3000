

contradiction = []



def discover_contradiction(evidence):

    details = evidence.get("contradiction")

    if details is None:
        return

    result = {
        "source_id": f"contradiction_{evidence.get('name')}",
        "suspect": details.get("suspect"),
        "evidence": evidence.get("name"),
        "statement": details.get("statement"),
        "reason": details.get("reason")
    }

    for item in contradiction:

        if item.get("source_id") == result.get("source_id"):
            return

    contradiction.append(result)

    print("\nCONTRADICTION DISCOVERED!")




def view_contradiction():

    print("\n========== CONTRADICTION BOARD ==========")

    if len(contradiction) == 0:

        print("No contradictions discovered yet!")

    else:

        for item in contradiction:

            print(f"\nSuspect: {item.get('suspect')}")
            print(f"Evidence: {item.get('evidence')}")
            print(f"Statement: {item.get('statement')}")
            print(f"Reason: {item.get('reason')}")

    
