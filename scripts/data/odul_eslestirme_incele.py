
import json
import zipfile
from pathlib import Path
from collections import Counter

ZIP_PATH = Path(
    "data/raw/the-pokemon-company-ptcg-ai-battle-challenge-playground-episodes-2026-11-28.zip"
)

EPISODE_ID = "128188616.json"

with zipfile.ZipFile(ZIP_PATH) as archive:
    with archive.open(EPISODE_ID) as file:
        episode = json.load(file)

print("EPISODE:", EPISODE_ID)
print("REWARDS:", episode.get("rewards"))

steps = episode.get("steps", [])
print("TOTAL STEPS:", len(steps))

final_records = steps[-1]

print("\nFINAL PLAYER RECORDS")
print("-" * 60)

for record_position, record in enumerate(final_records):
    observation = record.get("observation") or {}
    current = observation.get("current") or {}
    players = current.get("players") or []

    your_index = current.get("yourIndex")

    print(f"\nRecord position: {record_position}")
    print("Status:", record.get("status"))
    print("Reward by record position:",
          episode["rewards"][record_position]
          if record_position < len(episode["rewards"])
          else None)
    print("yourIndex:", your_index)
    print("Players win values:",
          [player.get("win") for player in players])

    if isinstance(your_index, int) and your_index < len(players):
        print("Win for yourIndex:",
              players[your_index].get("win"))
    else:
        print("Win for yourIndex: unavailable")

print("\nREWARD DISTRIBUTION")
print(Counter(episode.get("rewards", [])))

