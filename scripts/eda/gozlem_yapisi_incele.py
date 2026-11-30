
import json
import zipfile

arsiv_yolu = (
    "data/raw/"
    "the-pokemon-company-ptcg-ai-battle-challenge-playground-episodes-2026-11-28.zip"
)

dosya_adi = "128188594.json"

with zipfile.ZipFile(arsiv_yolu, "r") as arsiv:
    with arsiv.open(dosya_adi) as dosya:
        veri = json.load(dosya)

# Current alani dolu ilk gozlemi bul
for adim_indeksi, adim in enumerate(veri.get("steps", [])):

    for oyuncu in adim:

        gozlem = oyuncu.get("observation") or {}
        mevcut = gozlem.get("current")

        if mevcut is None:
            continue

        print("\nOYUN DURUMU")
        print("=" * 50)

        print("Adim:", adim_indeksi + 1)
        print("Round:", mevcut.get("round"))
        print("Turn:", mevcut.get("turn"))
        print("yourIndex:", mevcut.get("yourIndex"))

        oyuncular = mevcut.get("players") or []

        for sira, oyuncu_verisi in enumerate(oyuncular):

            print(f"\nOYUNCU {sira}")
            print("=" * 50)

            for alan in [
                "active",
                "bench",
                "hand",
                "handCount",
                "deckCount",
                "discard",
                "prize",
                "asleep",
                "burned",
                "confused",
                "paralyzed",
                "poisoned"
            ]:

                deger = oyuncu_verisi.get(alan)

                print(f"\n{alan}:")
                print("Veri tipi:", type(deger).__name__)

                if isinstance(deger, (dict, list)):
                    print(json.dumps(
                        deger,
                        ensure_ascii=False,
                        indent=2
                    )[:1500])
                else:
                    print(deger)

        break

    else:
        continue

    break
