
import json
import zipfile

arsiv_yolu = (
    "data/raw/"
    "the-pokemon-company-ptcg-ai-battle-challenge-playground-episodes-2026-11-28.zip"
)

dosya_adi = "128351121.json"

with zipfile.ZipFile(arsiv_yolu, "r") as arsiv:
    with arsiv.open(dosya_adi) as dosya:
        veri = json.load(dosya)

print("\nKARSILASMA BILGILERI")
print("=" * 50)

print("ID:", veri.get("id"))
print("Baslik:", veri.get("title"))
print("Oduller:", veri.get("rewards"))

adimlar = veri.get("steps", [])

print("Toplam adim:", len(adimlar))

print("\nSON 5 ADIM")
print("=" * 50)

for sira, adim in enumerate(adimlar[-5:], start=len(adimlar) - 4):
    print(f"\nADIM: {sira}")

    for oyuncu_sirasi, oyuncu in enumerate(adim):
        print("Oyuncu kaydi:", oyuncu_sirasi)
        print("Durum:", oyuncu.get("status"))
        print("Odul:", oyuncu.get("reward"))

        gozlem = oyuncu.get("observation", {})
        mevcut = gozlem.get("current", {})

        print("Gozlem oyuncu indeksi:", mevcut.get("yourIndex"))
        print("Tur:", mevcut.get("turn"))
        print("Tur numarasi:", mevcut.get("round"))

        oyuncular = mevcut.get("players", [])

        for oyuncu_indeksi, oyuncu_verisi in enumerate(oyuncular):
            print(
                f"  Oyuncu {oyuncu_indeksi} win:",
                oyuncu_verisi.get("win")
            )
