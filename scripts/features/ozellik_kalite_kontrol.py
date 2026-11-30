
import json
import zipfile
import pandas as pd

arsiv_yolu = (
    "data/raw/"
    "the-pokemon-company-ptcg-ai-battle-challenge-playground-episodes-2026-11-28.zip"
)

dosya_adi = "128188594.json"

# ZIP dosyasindan ornek karsilasmayi oku
with zipfile.ZipFile(arsiv_yolu, "r") as arsiv:
    with arsiv.open(dosya_adi) as dosya:
        veri = json.load(dosya)

# Oyuncu odullerini kontrol et
oduller = veri.get("rewards", [])

if len(oduller) != 2:
    raise ValueError("Karsilasmada iki oyuncuya ait odul bulunamadi.")

kayitlar = []

# Oyun adimlarini incele
for adim_indeksi, adim in enumerate(veri.get("steps", [])):

    for oyuncu_kaydi in adim:

        # Yalnizca aktif oyuncu kayitlarini al
        if oyuncu_kaydi.get("status") != "ACTIVE":
            continue

        gozlem = oyuncu_kaydi.get("observation") or {}
        mevcut = gozlem.get("current")

        # Mevcut oyun durumu yoksa kaydi atla
        if not isinstance(mevcut, dict):
            continue

        kendi_indeksi = mevcut.get("yourIndex")

        # Oyuncu indeksini kontrol et
        if kendi_indeksi not in (0, 1):
            continue

        oyuncular = mevcut.get("players") or []

        if len(oyuncular) != 2:
            continue

        kendi = oyuncular[kendi_indeksi]
        rakip = oyuncular[1 - kendi_indeksi]

        # Yalnizca kazanma veya kaybetme odulu olan kayitlari al
        if oduller[kendi_indeksi] not in (-1, 1):
            continue

        # Oyun durumundan ozellikleri cikar
        kayitlar.append({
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

            "hedef": 1 if oduller[kendi_indeksi] == 1 else 0
        })

# Kayitlari DataFrame'e donustur
tablo = pd.DataFrame(kayitlar)

if tablo.empty:
    raise ValueError("Ozellik cikarimi sonucunda hic kayit olusturulamadi.")

# Kalite kontrolu
print("\nOZELLIK KALITE KONTROLU")
print("=" * 50)

print("Toplam kayit:", len(tablo))
print("Toplam sutun:", len(tablo.columns))

print("\nEKSIK DEGER SAYILARI")
print(tablo.isnull().sum())

print("\nHEDEF DAGILIMI")
print(tablo["hedef"].value_counts().sort_index())

print("\nVERI TIPLERI")
print(tablo.dtypes)

print("\nAKTIF POKEMON DAGILIMI")
print(tablo["kendi_aktif_sayisi"].value_counts().sort_index())

print("\nKALITE KONTROLU TAMAMLANDI.")
