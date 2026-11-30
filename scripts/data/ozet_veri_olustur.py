
import json
import zipfile
from pathlib import Path

import duckdb

# Proje ana dizini
PROJE_DIZINI = Path(__file__).resolve().parents[2]

# Ham veri arşivi
ARSIV_YOLU = (
    PROJE_DIZINI
    / "data"
    / "raw"
    / "the-pokemon-company-ptcg-ai-battle-challenge-playground-episodes-2026-11-28.zip"
)

# İşlenmiş veri klasörü
CIKTI_KLASORU = PROJE_DIZINI / "data" / "processed"

# Oluşturulacak Parquet dosyası
PARQUET_YOLU = CIKTI_KLASORU / "karsilasma_ozetleri.parquet"

VERITABANI_YOLU = CIKTI_KLASORU / "ptcg_analiz.duckdb"

# Çıktı klasörünü oluştur
CIKTI_KLASORU.mkdir(parents=True, exist_ok=True)

print("Arşiv mevcut:", ARSIV_YOLU.exists())
print("DuckDB sürümü:", duckdb.__version__)
print("Çıktı yolu:", PARQUET_YOLU)


# ZIP içerisindeki JSON dosyalarını listele
with zipfile.ZipFile(ARSIV_YOLU, "r") as arsiv:
    json_dosyalari = [
        dosya_adi
        for dosya_adi in arsiv.namelist()
        if dosya_adi.endswith(".json")
    ]

    print("\nToplam JSON dosyası:", len(json_dosyalari))

    # İlk JSON dosyasını incele
    ilk_dosya = json_dosyalari[0]

    with arsiv.open(ilk_dosya) as dosya:
        ilk_karsilasma = json.load(dosya)

    print("\nİlk dosya:", ilk_dosya)
    print("Karşılaşma ID:", ilk_karsilasma.get("id"))
    print("Adım sayısı:", len(ilk_karsilasma.get("steps", [])))
    print("Ödüller:", ilk_karsilasma.get("rewards"))


# Her karşılaşma için özet bilgiler oluştur
karsilasma_kayitlari = []

with zipfile.ZipFile(ARSIV_YOLU, "r") as arsiv:
    json_dosyalari = [
        ad for ad in arsiv.namelist()
        if ad.endswith(".json")
    ]

    for sira, dosya_adi in enumerate(json_dosyalari, start=1):

        with arsiv.open(dosya_adi) as dosya:
            karsilasma = json.load(dosya)

        adimlar = karsilasma.get("steps", [])
        oduller = karsilasma.get("rewards", [])

        son_kayitlar = adimlar[-1] if adimlar else []

        # Son adımda iki oyuncunun kayıtlarını al
        oyuncu_0 = son_kayitlar[0] if len(son_kayitlar) > 0 else {}
        oyuncu_1 = son_kayitlar[1] if len(son_kayitlar) > 1 else {}

        # Final gözlemlerini al
        gozlem_0 = oyuncu_0.get("observation") or {}
        gozlem_1 = oyuncu_1.get("observation") or {}

        mevcut_0 = gozlem_0.get("current") or {}
        mevcut_1 = gozlem_1.get("current") or {}

        oyuncular_0 = mevcut_0.get("players") or []
        oyuncular_1 = mevcut_1.get("players") or []

        # Final win değerlerini gözlemdeki yourIndex üzerinden al
        sira_0 = mevcut_0.get("yourIndex")
        sira_1 = mevcut_1.get("yourIndex")

        kazanma_0 = (
            oyuncular_0[sira_0].get("win")
            if isinstance(sira_0, int) and 0 <= sira_0 < len(oyuncular_0)
            else None
        )

        kazanma_1 = (
            oyuncular_1[sira_1].get("win")
            if isinstance(sira_1, int) and 0 <= sira_1 < len(oyuncular_1)
            else None
        )

        kayit = {
            "karsilasma_dosyasi": dosya_adi,
            "karsilasma_id": karsilasma.get("id"),
            "adim_sayisi": len(adimlar),
            "odul_oyuncu_0": oduller[0] if len(oduller) > 0 else None,
            "odul_oyuncu_1": oduller[1] if len(oduller) > 1 else None,
            "durum_oyuncu_0": oyuncu_0.get("status"),
            "durum_oyuncu_1": oyuncu_1.get("status"),
            "son_kazanma_degeri_0": kazanma_0,
            "son_kazanma_degeri_1": kazanma_1,
        }

        karsilasma_kayitlari.append(kayit)

        if sira % 200 == 0:
            print(f"İşlenen karşılaşma: {sira}/{len(json_dosyalari)}")

print("\nToplam oluşturulan kayıt:", len(karsilasma_kayitlari))
print("\nİlk kayıt:")
print(karsilasma_kayitlari[0])


# DuckDB veri tabanına bağlantı kur
baglanti = duckdb.connect(str(VERITABANI_YOLU))

try:
    # Karşılaşma özetleri tablosunu oluştur
    baglanti.execute("""
        CREATE OR REPLACE TABLE karsilasma_ozetleri (
            karsilasma_dosyasi VARCHAR,
            karsilasma_id VARCHAR,
            adim_sayisi INTEGER,
            odul_oyuncu_0 INTEGER,
            odul_oyuncu_1 INTEGER,
            durum_oyuncu_0 VARCHAR,
            durum_oyuncu_1 VARCHAR,
            son_kazanma_degeri_0 INTEGER,
            son_kazanma_degeri_1 INTEGER
        )
    """)

    # Python kayıtlarını SQL tablosuna aktar
    ekleme_sorgusu = """
        INSERT INTO karsilasma_ozetleri VALUES (
            ?, ?, ?, ?, ?, ?, ?, ?, ?
        )
    """

    eklenecek_veriler = [
        (
            kayit["karsilasma_dosyasi"],
            kayit["karsilasma_id"],
            kayit["adim_sayisi"],
            kayit["odul_oyuncu_0"],
            kayit["odul_oyuncu_1"],
            kayit["durum_oyuncu_0"],
            kayit["durum_oyuncu_1"],
            kayit["son_kazanma_degeri_0"],
            kayit["son_kazanma_degeri_1"],
        )
        for kayit in karsilasma_kayitlari
    ]

    baglanti.executemany(ekleme_sorgusu, eklenecek_veriler)

    # Tabloyu Parquet formatında dışarı aktar
    parquet_sql_yolu = str(PARQUET_YOLU).replace("\\", "/")

    baglanti.execute(
        f"COPY karsilasma_ozetleri TO '{parquet_sql_yolu}' "
        "(FORMAT PARQUET)"
    )

    # Kayıt sayısını kontrol et
    toplam_kayit = baglanti.execute("""
        SELECT COUNT(*)
        FROM karsilasma_ozetleri
    """).fetchone()[0]

    print("\nDUCKDB AKTARIM SONUCU")
    print("Tablo adı: karsilasma_ozetleri")
    print("Aktarılan kayıt:", toplam_kayit)
    print("Veri tabanı:", VERITABANI_YOLU)
    print("Parquet dosyası:", PARQUET_YOLU)

finally:
    baglanti.close()
