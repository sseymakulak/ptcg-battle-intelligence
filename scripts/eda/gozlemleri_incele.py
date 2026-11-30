
import json
import zipfile
from pathlib import Path

ZIP_PATH = next(Path("data/raw").glob("*.zip"))
EPISODE_FILE = "128286278.json"

with zipfile.ZipFile(ZIP_PATH) as archive:
    with archive.open(EPISODE_FILE) as file:
        episode = json.load(file)

steps = episode["steps"]

print("=" * 65)
print("OBSERVATION & FEATURE ANALYSIS")
print("=" * 65)

print("\n1. EPISODE TARGET")
print("Rewards:", episode["rewards"])
print("Statuses:", episode["statuses"])

# Başlangıç, orta ve son adımları incele
sample_indices = sorted(set([
    0,
    len(steps) // 4,
    len(steps) // 2,
    3 * len(steps) // 4,
    len(steps) - 1
]))

for step_index in sample_indices:

    print("\n" + "=" * 65)
    print(f"STEP: {step_index}")
    print("=" * 65)

    for record_index, record in enumerate(steps[step_index]):

        observation = record.get("observation") or {}
        current = observation.get("current")

        print(f"\nRECORD {record_index}")
        print("Status:", record.get("status"))
        print("Reward:", record.get("reward"))
        print("Action type:", type(record.get("action")).__name__)
        print("Action:", str(record.get("action"))[:100])

        if not isinstance(current, dict):
            print("Current state: None")
            continue

        print("Observation step:", observation.get("step"))
        print("Your index:", current.get("yourIndex"))
        print("Round:", current.get("round"))
        print("Turn:", current.get("turn"))
        print("First player:", current.get("firstPlayer"))
        print("Result:", current.get("result"))

        players = current.get("players", [])

        for player_index, player in enumerate(players):

            hand = player.get("hand")

            print(f"\nGame player {player_index}")
            print("Active count:", len(player.get("active", [])))
            print("Bench count:", len(player.get("bench", [])))
            print("Hand count:", player.get("handCount"))
            print(
                "Hand data type:",
                type(hand).__name__
            )
            print(
                "Hand length:",
                len(hand) if isinstance(hand, list) else "N/A"
            )
            print("Deck count:", player.get("deckCount"))
            print("Prize count:", len(player.get("prize", [])))
            print("Discard count:", len(player.get("discard", [])))
            print("Win field:", player.get("win"))

print("\n" + "=" * 65)
print("OBSERVATION ANALYSIS COMPLETED")
