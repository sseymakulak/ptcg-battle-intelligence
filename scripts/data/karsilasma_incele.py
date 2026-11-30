
import json
import zipfile
from pathlib import Path

ZIP_PATH = next(Path("data/raw").glob("*.zip"))

with zipfile.ZipFile(ZIP_PATH) as archive:

    # Önceki analizde kullandığımız episode
    filename = "128286278.json"

    with archive.open(filename) as file:
        episode = json.load(file)

print("=" * 65)
print("PTCG - DEEP EPISODE ANALYSIS")
print("=" * 65)

# 1. Genel bilgiler
print("\n1. EPISODE INFORMATION")
print("ID:", episode.get("id"))
print("Rewards:", episode.get("rewards"))
print("Statuses:", episode.get("statuses"))
print("Total steps:", len(episode.get("steps", [])))

# 2. Ajan bilgileri
print("\n2. AGENTS")

for i, agent in enumerate(episode["info"]["Agents"]):
    print(f"Agent {i}: {agent}")

# 3. İlk ve son step
steps = episode["steps"]

for step_index in [0, len(steps) // 2, len(steps) - 1]:

    step = steps[step_index]

    print("\n" + "=" * 65)
    print(f"STEP {step_index}")
    print("Number of player records:", len(step))

    for player_index, player_data in enumerate(step):

        print(f"\nPLAYER RECORD {player_index}")
        print("Keys:", list(player_data.keys()))

        print("Action:", str(player_data.get("action"))[:300])
        print("Reward:", player_data.get("reward"))
        print("Status:", player_data.get("status"))

        observation = player_data.get("observation", {})

        print("\nObservation keys:")
        print(list(observation.keys()))

        current = observation.get("current")

        if isinstance(current, dict):

            print("\nCurrent state keys:")
            print(list(current.keys()))

            players = current.get("players", [])

            print("Players in current state:", len(players))

            for p_index, p in enumerate(players):

                print(f"\nGame player {p_index}")
                print("Keys:", list(p.keys()))
                print("Active count:", len(p.get("active", [])))
                print("Bench count:", len(p.get("bench", [])))
                print("Active:", p.get("active"))
                print("Bench:", p.get("bench"))

        else:
            print("Current state:", current)

        visualize = player_data.get("visualize", [])

        print("\nVisualize length:", len(visualize))

        if visualize:
            print("Visualize first item keys:",
                  list(visualize[0].keys())
                  if isinstance(visualize[0], dict)
                  else type(visualize[0]).__name__)

print("\n" + "=" * 65)
print("DEEP ANALYSIS COMPLETED")
