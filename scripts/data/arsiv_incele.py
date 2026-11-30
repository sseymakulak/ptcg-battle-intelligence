
import zipfile
import json
import glob
import csv
from collections import Counter

ZIP_PATH = glob.glob("data/raw/*.zip")[0]

print("=" * 60)
print("PTCG DATASET - ARCHIVE INSPECTION")
print("=" * 60)

with zipfile.ZipFile(ZIP_PATH, "r") as archive:

    files = archive.infolist()

    # 1. Dosya türleri
    print("\n1. FILE TYPES")

    extensions = Counter(
        f.filename.rsplit(".", 1)[-1].lower()
        for f in files
    )

    print(extensions)

    # 2. CSV dosyasını bul
    print("\n2. CSV FILE")

    csv_files = [
        f for f in files
        if f.filename.lower().endswith(".csv")
    ]

    for file in csv_files:
        print("Name:", file.filename)
        print("Size:", round(file.file_size / 1024, 2), "KB")

        with archive.open(file) as csv_file:
            reader = csv.reader(
                (line.decode("utf-8-sig") for line in csv_file)
            )

            print("CSV HEADER:", next(reader))

            for i, row in enumerate(reader):
                if i == 2:
                    break
                print("SAMPLE ROW:", row)

    # 3. En büyük 10 JSON dosyası
    print("\n3. LARGEST JSON FILES")

    json_files = [
        f for f in files
        if f.filename.endswith(".json")
    ]

    largest = sorted(
        json_files,
        key=lambda x: x.file_size,
        reverse=True
    )[:10]

    for file in largest:
        print(
            file.filename,
            round(file.file_size / 1024, 2),
            "KB"
        )

    # 4. İlk JSON dosyasını incele
    print("\n4. JSON STRUCTURE")

    sample_file = json_files[0]

    with archive.open(sample_file) as json_file:
        data = json.load(json_file)

    print("Sample file:", sample_file.filename)
    print("Root type:", type(data).__name__)

    if isinstance(data, dict):

        print("\nROOT KEYS:")

        for key, value in data.items():

            print(
                key,
                "->",
                type(value).__name__
            )

            if isinstance(value, dict):
                print("   Nested keys:", list(value.keys())[:15])

            elif isinstance(value, list):
                print("   List length:", len(value))

                if value:
                    print(
                        "   First item type:",
                        type(value[0]).__name__
                    )

                    if isinstance(value[0], dict):
                        print(
                            "   First item keys:",
                            list(value[0].keys())[:15]
                        )

    print("\nINSPECTION COMPLETED")
