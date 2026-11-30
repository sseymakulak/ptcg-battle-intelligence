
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

oduller = veri.get("rewards", [])

# Yalnizca ikili sonucu olan karsilasmalar
if len(oduller) != 2 or 0 in oduller:
    raise ValueError("Karsilasmanin odul bilgisi uygun degil.")

print("\nORNEK MAKINE OGRENMESI KAYITLARI")
print("=" * 60)

kayit_sayisi = 0

for adim_indeksi, adim in enumerate(veri.get("steps", [])):

    for oyuncu_kaydi in adim:

        # Yalnizca aktif oyuncu gozlemlerini kullan
        if oyuncu_kaydi.get("status") != "ACTIVE":
            continue

        gozlem = oyuncu_kaydi.get("observation") or {}
        mevcut = gozlem.get("current")

        if not isinstance(mevcut, dict):
            continue

        oyuncular = mevcut.get("players") or []
        kendi_indeksi = mevcut.get("yourIndex")

        if kendi_indeksi not in (0, 1) or len(oyuncular) != 2:
            continue

        rakip_indeksi = 1 - kendi_indeksi

        kendi = oyuncular[kendi_indeksi]
        rakip = oyuncular[rakip_indeksi]

        # O anki gozlem sahibinin odulune gore hedef
        kendi_odulu = oduller[kendi_indeksi]

        if kendi_odulu not in (-1, 1):
            continue

        ozellikler = {
            "karsilasma_id": veri.get("id"),
            "adim": adim_indeksi + 1,
            "round": mevcut.get("round"),
            "turn": mevcut.get("turn"),

            "kendi_el_sayisi": kendi.get("handCount"),
            "rakip_el_sayisi": rakip.get("handCount"),

            "kendi_deste_sayisi": kendi.get("deckCount"),
            "rakip_deste_sayisi": rakip.get("deckCount"),

            "kendi_aktif_sayisi": len(kendi.get("active") or []),
            "rakip_aktif_sayisi": len(rakip.get("active") or []),

            "kendi_yedek_sayisi": len(kendi.get("bench") or []),
            "rakip_yedek_sayisi": len(rakip.get("bench") or []),

            "kendi_zehirli": kendi.get("poisoned"),
            "rakip_zehirli": rakip.get("poisoned"),

            "kendi_yanik": kendi.get("burned"),
            "rakip_yanik": rakip.get("burned"),

            "kendi_uyuyor": kendi.get("asleep"),
            "rakip_uyuyor": rakip.get("asleep"),

            "hedef": 1 if kendi_odulu == 1 else 0
        }

        print(ozellikler)

        kayit_sayisi += 1

        if kayit_sayisi == 5:
            break

    if kayit_sayisi == 5:
        break

print("\nIncelenen ornek kayit sayisi:", kayit_sayisi)
