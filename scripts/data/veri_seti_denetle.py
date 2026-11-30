
import json
import zipfile
from pathlib import Path
from collections import Counter

ZIP_PATH = next(Path("data/raw").glob("*.zip"))

stats = {
    "episodes": 0,
    "valid_rewards": 0,
    "invalid_rewards": 0,
    "valid_statuses": 0,
    "active_records": 0,
    "active_with_current": 0,
    "inactive_with_current": 0,
    "missing_current": 0,
    "invalid_your_index": 0,
    "reward_win_matches": 0,
    "reward_win_mismatches": 0,
}

status_counts = Counter()
step_counts = Counter()
your_index_counts = Counter()
round_counts = Counter()
hand_visibility = Counter()
errors = []

with zipfile.ZipFile(ZIP_PATH) as archive:

    json_files = [
        name for name in archive.namelist()
        if name.endswith(".json")
    ]

    print("Total JSON files:", len(json_files))

    for file_number, filename in enumerate(json_files, 1):

        try:
            with archive.open(filename) as file:
                episode = json.load(file)

            stats["episodes"] += 1

            rewards = episode.get("rewards")
            statuses = episode.get("statuses")
            steps = episode.get("steps", [])

            if (
                isinstance(rewards, list)
                and len(rewards) == 2
                and all(isinstance(x, (int, float)) for x in rewards)
            ):
                stats["valid_rewards"] += 1
            else:
                stats["invalid_rewards"] += 1

            if isinstance(statuses, list) and len(statuses) == 2:
                stats["valid_statuses"] += 1

            step_counts[len(steps)] += 1

            # Kayıtları incele
            for step in steps:

                for record in step:

                    status = record.get("status")
                    status_counts[status] += 1

                    observation = record.get("observation") or {}
                    current = observation.get("current")

                    if status == "ACTIVE":
                        stats["active_records"] += 1

                    if not isinstance(current, dict):
                        stats["missing_current"] += 1
                        continue

                    if status == "ACTIVE":
                        stats["active_with_current"] += 1

                    if status == "INACTIVE":
                        stats["inactive_with_current"] += 1

                    your_index = current.get("yourIndex")

                    if your_index not in (0, 1):
                        stats["invalid_your_index"] += 1
                        continue

                    your_index_counts[your_index] += 1

                    if current.get("round") is not None:
                        round_counts[current["round"]] += 1

                    players = current.get("players", [])

                    if len(players) != 2:
                        continue

                    own_hand = players[your_index].get("hand")
                    opponent_hand = players[1 - your_index].get("hand")

                    hand_visibility[
                        (
                            "visible" if isinstance(own_hand, list) else "hidden",
                            "visible" if isinstance(opponent_hand, list) else "hidden"
                        )
                    ] += 1

            # Final reward / win tutarlılığı
            if (
                isinstance(rewards, list)
                and len(rewards) == 2
                and steps
                and len(steps[-1]) == 2
            ):
                final_records = steps[-1]

                for i, record in enumerate(final_records):

                    current = (
                        record.get("observation") or {}
                    ).get("current")

                    if not isinstance(current, dict):
                        continue

                    players = current.get("players", [])

                    if len(players) != 2:
                        continue

                    win = players[i].get("win")
                    expected_win = 1 if rewards[i] > 0 else 0

                    if win == expected_win:
                        stats["reward_win_matches"] += 1
                    else:
                        stats["reward_win_mismatches"] += 1

        except Exception as error:
            errors.append((filename, str(error)))

        if file_number % 100 == 0:
            print(f"Processed: {file_number}/{len(json_files)}")

print("\n" + "=" * 60)
print("DATASET AUDIT REPORT")
print("=" * 60)

print("\nGENERAL STATISTICS")
for key, value in stats.items():
    print(f"{key}: {value}")

print("\nSTATUS DISTRIBUTION")
print(status_counts)

print("\nSTEP COUNT DISTRIBUTION")
print(step_counts.most_common(15))

print("\nYOUR INDEX DISTRIBUTION")
print(your_index_counts)

print("\nROUND DISTRIBUTION")
print(round_counts.most_common(15))

print("\nHAND VISIBILITY")
print(hand_visibility)

print("\nERROR COUNT:", len(errors))

if errors:
    print("FIRST ERRORS:")
    for error in errors[:10]:
        print(error)

print("\nAUDIT COMPLETED")
