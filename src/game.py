
from suspects import (
    view_suspect,
    inspect_suspects,
    interview_suspects
)

from investigation import search_locations

from evidence import (
    view_evidence_board,
    create_investigation_report,
    discovered_list
)

from contradiction import view_contradiction

from timeline import timeline_menu

from storage import save_game, reset_game


# ================= ACCUSATION SYSTEM =================

def accuse_some():

    if len(discovered_list) < 3:

        print("\nInsufficient evidence!")
        print("Discover at least 3 pieces of evidence.")

        return

    from suspects import suspects

    print("\n========== ACCUSE A SUSPECT ==========")

    number = 1

    for suspect in suspects:

        print(f"{number}. {suspect.get('name')}")

        number += 1

    try:

        choice = int(input("\nSelect suspect: "))

        if choice < 1 or choice > len(suspects):

            print("Invalid suspect number!")
            return

        selected_suspect = suspects[choice - 1]

        print(f"\nYou selected {selected_suspect.get('name')}.")

        confirmation = input("Are you sure? (yes/no): ").lower()

        if confirmation == "yes":

            if selected_suspect.get("is_guilty") is True:

                print("\nCongratulations, Detective!")
                print("You identified the real murderer!")

            else:

                print("\nWrong accusation!")
                print("You accused an innocent person.")

        elif confirmation == "no":

            print("Accusation cancelled.")

        else:

            print("Invalid confirmation!")

    except ValueError:

        print("Please enter a valid number!")


# ================= MAIN MENU =================

def display_all_menu():

    print("\n========== THE LAST SUSPECT ==========")

    print("1. Start investigation")
    print("2. View suspects")
    print("3. Inspect suspect")
    print("4. Search for clues")
    print("5. Interview suspect")
    print("6. View evidence board")
    print("7. Investigation report")
    print("8. Accuse someone")
    print("9. View Contradiction Board")
    print("10. View Investigation Timeline")
    print("11. Save game")
    print("12. Reset investigation")
    print("13. Exit")


# ================= GAME LOOP =================

def run_game():

    while True:

        display_all_menu()

        try:

            choice = int(input("\nEnter your choice: "))

            match choice:

                case 1:
                    print("\nInvestigation started!")
                    print("Edward Blackwood's murder case is now open.")

                case 2:
                    view_suspect()

                case 3:
                    inspect_suspects()

                case 4:
                    search_locations()

                case 5:
                    interview_suspects()

                case 6:
                    view_evidence_board()

                case 7:
                    create_investigation_report()

                case 8:
                    accuse_some()

                case 9:
                    view_contradiction()

                case 10:
                    timeline_menu()

                case 11:
                    save_game()

                case 12:
                    reset_game()

                case 13:
                    save_game()
                    print("Thank you for playing THE LAST SUSPECT!")
                    break

                case _:
                    print("Invalid choice!")

        except ValueError:

            print("Please enter a valid number!")
