
import json
import zipfile
from collections import Counter
from pathlib import Path

ZIP_PATH = Path(
    "data/raw/the-pokemon-company-ptcg-ai-battle-challenge-playground-episodes-2026-11-28.zip"
)

results = Counter()
examples = []

with zipfile.ZipFile(ZIP_PATH) as archive:
    files = [
        name for name in archive.namelist()
        if name.endswith(".json")
    ]

    for index, filename in enumerate(files, start=1):
        with archive.open(filename) as file:
            episode = json.load(file)

        rewards = episode.get("rewards", [])
        steps = episode.get("steps", [])

        if not steps:
            results["no_steps"] += 1
            continue

        final_records = steps[-1]

        for player_index, record in enumerate(final_records):
            reward = (
                rewards[player_index]
                if player_index < len(rewards)
                else None
            )

            observation = record.get("observation") or {}
            current = observation.get("current") or {}
            players = current.get("players") or []

            win = None
            if player_index < len(players):
                win = players[player_index].get("win")

            results["players_checked"] += 1

            if reward is None or win is None:
                results["missing_reward_or_win"] += 1
                continue

            if reward == win:
                results["reward_equals_win"] += 1
            else:
                results["reward_differs_from_win"] += 1

            if len(examples) < 10 and reward != win:
                examples.append({
                    "file": filename,
                    "player_index": player_index,
                    "reward": reward,
                    "win": win,
                    "status": record.get("status"),
                })

        if index % 200 == 0:
            print(f"Processed: {index}/{len(files)}")

print("\nREWARD / WIN CHECK")
for key, value in results.items():
    print(f"{key}: {value}")

print("\nMISMATCH EXAMPLES")
for example in examples:
    print(example)
