
import json
import os

from evidence import discovered_list
from timeline import timeline
from contradiction import contradiction




BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SAVE_PATH = os.path.join(BASE_DIR, "data", "savegame.json")




def save_game():

    data = {
        "evidence": discovered_list,
        "timeline": timeline,
        "contradictions": contradiction
    }

    with open(SAVE_PATH, "w", encoding="utf-8") as file:

        json.dump(data, file, indent=4)

    print("Saved Game Successfully!")



def load_game():

    try:

        with open(SAVE_PATH, "r", encoding="utf-8") as file:

            loaded_data = json.load(file)

            if isinstance(loaded_data, dict):

                discovered_list[:] = loaded_data.get("evidence", [])
                timeline[:] = loaded_data.get("timeline", [])
                contradiction[:] = loaded_data.get("contradictions", [])

            else:
                # Support your previous save format
                discovered_list[:] = loaded_data
                timeline.clear()
                contradiction.clear()

            print("Game loaded successfully!")

    except FileNotFoundError:

        print("No saved game found. Starting a new investigation!")

    except json.JSONDecodeError:

        print("Save file is empty or corrupted!")




def reset_game():

    confirmation = input(
        "Are you sure you want to reset the investigation? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":

        discovered_list.clear()
        timeline.clear()
        contradiction.clear()

        save_game()

        print("Investigation reset successfully!")

    elif confirmation == "no":

        print("Reset cancelled!")

    else:

        print("Invalid choice!")
