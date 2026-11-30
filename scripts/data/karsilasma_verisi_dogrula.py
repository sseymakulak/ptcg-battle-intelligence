
import json
import zipfile
from pathlib import Path
from collections import Counter

ZIP_PATH = next(Path("data/raw").glob("*.zip"))
EPISODE_FILE = "128286278.json"

with zipfile.ZipFile(ZIP_PATH) as archive:
    with archive.open(EPISODE_FILE) as file:
        episode = json.load(file)

steps = episode["steps"]

status_counts = Counter()
observation_counts = Counter()
your_indices = Counter()
hand_visibility = Counter()
result_values = Counter()
round_values = Counter()

valid_records = 0
stale_records = 0
missing_current = 0

for step_index, step in enumerate(steps):

    for record_index, record in enumerate(step):

        status = record.get("status")
        status_counts[status] += 1

        observation = record.get("observation") or {}
        current = observation.get("current")

        if not isinstance(current, dict):
            missing_current += 1
            continue

        valid_records += 1

        observation_step = observation.get("step")

        observation_counts[str(observation_step)] += 1

        your_index = current.get("yourIndex")
        your_indices[str(your_index)] += 1

        if observation_step != step_index:
            stale_records += 1

        result_values[str(current.get("result"))] += 1
        round_values[str(current.get("round"))] += 1

        players = current.get("players", [])

        if your_index is not None and len(players) > your_index:

            own_hand = players[your_index].get("hand")
            opponent_index = 1 - your_index
            opponent_hand = players[opponent_index].get("hand")

            hand_visibility[
                f"own={'visible' if isinstance(own_hand, list) else 'hidden'}"
                f", opponent={'visible' if isinstance(opponent_hand, list) else 'hidden'}"
            ] += 1

print("=" * 60)
print("EPISODE DATA QUALITY REPORT")
print("=" * 60)

print("\n1. RECORD STATISTICS")
print("Total outer steps:", len(steps))
print("Total player records:", sum(len(s) for s in steps))
print("Records with current state:", valid_records)
print("Records without current state:", missing_current)
print("Observation step != outer step:", stale_records)

print("\n2. STATUS DISTRIBUTION")
print(status_counts)

print("\n3. OBSERVATION STEP DISTRIBUTION")
print(observation_counts.most_common(15))

print("\n4. YOUR INDEX DISTRIBUTION")
print(your_indices)

print("\n5. HAND VISIBILITY")
print(hand_visibility)

print("\n6. CURRENT RESULT VALUES")
print(result_values)

print("\n7. ROUND DISTRIBUTION")
print(round_values)

print("\n8. FINAL TARGET CONSISTENCY")
print("Episode rewards:", episode.get("rewards"))

for i, player in enumerate(episode.get("steps", [])[-1]):
    current = (player.get("observation") or {}).get("current") or {}
    players = current.get("players", [])

    if len(players) > i:
        print(
            f"Record {i}:",
            "reward =", player.get("reward"),
            "win =", players[i].get("win")
        )

print("\nVALIDATION COMPLETED")
