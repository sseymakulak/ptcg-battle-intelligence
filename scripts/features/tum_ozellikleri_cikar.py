
import json
import zipfile
import pandas as pd
import duckdb

arsiv_yolu = (
    "data/raw/"
    "the-pokemon-company-ptcg-ai-battle-challenge-playground-episodes-2026-11-28.zip"
)

kayitlar = []

istatistikler = {
    "toplam_karsilasma": 0,
    "basarili_karsilasma": 0,
    "ozel_karsilasma": 0,
    "gecersiz_odul": 0,
    "toplam_adim": 0,
    "aktif_kayit": 0,
    "gecersiz_gozlem": 0
}

print("VERI SETINDEN OZELLIKLER CIKARILIYOR")
print("=" * 60)

with zipfile.ZipFile(arsiv_yolu, "r") as arsiv:

    json_dosyalari = [
        ad for ad in arsiv.namelist()
        if ad.endswith(".json")
    ]

    for dosya_indeksi, dosya_adi in enumerate(json_dosyalari, start=1):

        with arsiv.open(dosya_adi) as dosya:
            veri = json.load(dosya)

        istatistikler["toplam_karsilasma"] += 1
        istatistikler["toplam_adim"] += len(veri.get("steps", []))

        oduller = veri.get("rewards", [])

        if len(oduller) != 2:
            istatistikler["gecersiz_odul"] += 1
            continue

        if oduller == [0, 0]:
            istatistikler["ozel_karsilasma"] += 1
            continue

        if any(odul not in (-1, 1) for odul in oduller):
            istatistikler["gecersiz_odul"] += 1
            continue

        istatistikler["basarili_karsilasma"] += 1

        for adim_indeksi, adim in enumerate(veri.get("steps", [])):

            for oyuncu_kaydi in adim:

                if oyuncu_kaydi.get("status") != "ACTIVE":
                    continue

                gozlem = oyuncu_kaydi.get("observation") or {}
                mevcut = gozlem.get("current")

                if not isinstance(mevcut, dict):
                    continue

                kendi_indeksi = mevcut.get("yourIndex")

                if kendi_indeksi not in (0, 1):
                    continue

                oyuncular = mevcut.get("players") or []

                if len(oyuncular) != 2:
                    continue

                kendi = oyuncular[kendi_indeksi]
                rakip = oyuncular[1 - kendi_indeksi]

                gerekli_alanlar = [
                    kendi.get("handCount"),
                    rakip.get("handCount"),
                    kendi.get("deckCount"),
                    rakip.get("deckCount"),
                    kendi.get("poisoned"),
                    rakip.get("poisoned"),
                    kendi.get("burned"),
                    rakip.get("burned"),
                    kendi.get("asleep"),
                    rakip.get("asleep")
                ]

                if any(deger is None for deger in gerekli_alanlar):
                    istatistikler["gecersiz_gozlem"] += 1
                    continue

                if not isinstance(kendi.get("active"), list):
                    istatistikler["gecersiz_gozlem"] += 1
                    continue

                if not isinstance(rakip.get("active"), list):
                    istatistikler["gecersiz_gozlem"] += 1
                    continue

                if not isinstance(kendi.get("bench"), list):
                    istatistikler["gecersiz_gozlem"] += 1
                    continue

                if not isinstance(rakip.get("bench"), list):
                    istatistikler["gecersiz_gozlem"] += 1
                    continue

                kayitlar.append({
                    "karsilasma_id": veri.get("id"),
                    "adim": adim_indeksi + 1,
                    "round": mevcut.get("round"),
                    "turn": mevcut.get("turn"),

                    "kendi_el_sayisi": kendi.get("handCount"),
                    "rakip_el_sayisi": rakip.get("handCount"),

                    "kendi_deste_sayisi": kendi.get("deckCount"),
                    "rakip_deste_sayisi": rakip.get("deckCount"),

                    "kendi_aktif_sayisi": len(kendi.get("active")),
                    "rakip_aktif_sayisi": len(rakip.get("active")),

                    "kendi_yedek_sayisi": len(kendi.get("bench")),
                    "rakip_yedek_sayisi": len(rakip.get("bench")),

                    "kendi_zehirli": kendi.get("poisoned"),
                    "rakip_zehirli": rakip.get("poisoned"),

                    "kendi_yanik": kendi.get("burned"),
                    "rakip_yanik": rakip.get("burned"),

                    "kendi_uyuyor": kendi.get("asleep"),
                    "rakip_uyuyor": rakip.get("asleep"),

                    "hedef": 1 if oduller[kendi_indeksi] == 1 else 0
                })

        if dosya_indeksi % 100 == 0:
            print(
                f"Islenen karsilasma: "
                f"{dosya_indeksi}/{len(json_dosyalari)}"
            )

# DataFrame olustur
tablo = pd.DataFrame(kayitlar)

if tablo.empty:
    raise ValueError("Ozellik cikarimi sonucunda kayit olusmadi.")

# Sonuclari DuckDB kullanarak Parquet olarak kaydet
cikti_yolu = "data/processed/oyun_ozellikleri.parquet"

with duckdb.connect(database=":memory:") as baglanti:
    baglanti.register("ozellik_tablo", tablo)

    baglanti.execute(
        f"COPY ozellik_tablo TO '{cikti_yolu}' (FORMAT PARQUET)"
    )

print("\nParquet dosyasi DuckDB ile kaydedildi.")

# Islem sonuclarini yazdir
print("\nISLEM TAMAMLANDI")
print("=" * 60)

for anahtar, deger in istatistikler.items():
    print(f"{anahtar}: {deger}")

print("\nOZELLIK TABLOSU")
print("Toplam gozlem:", len(tablo))
print("Toplam sutun:", len(tablo.columns))
print("Benzersiz karsilasma:", tablo["karsilasma_id"].nunique())

print("\nHEDEF DAGILIMI")
print(tablo["hedef"].value_counts().sort_index())

print("\nEKSIK DEGER KONTROLU")
print(tablo.isnull().sum())

print("\nKAYDEDILEN DOSYA:")
print(cikti_yolu)
