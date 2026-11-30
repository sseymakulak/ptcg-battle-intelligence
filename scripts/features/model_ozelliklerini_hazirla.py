
import duckdb

kaynak_yolu = "data/processed/oyun_ozellikleri.parquet"
cikti_yolu = "data/processed/model_ozellikleri.parquet"

baglanti = duckdb.connect(
    "data/processed/ptcg_analiz.duckdb"
)

print("\nMODEL OZELLIKLERI HAZIRLANIYOR")
print("=" * 60)

# Model icin kullanilacak ozellikleri sec
baglanti.execute(f"""
    COPY (
        SELECT
            karsilasma_id,

            round,
            turn,

            kendi_el_sayisi,
            rakip_el_sayisi,

            kendi_deste_sayisi,
            rakip_deste_sayisi,

            kendi_aktif_sayisi,
            rakip_aktif_sayisi,

            kendi_yedek_sayisi,
            rakip_yedek_sayisi,

            kendi_zehirli,
            rakip_zehirli,

            kendi_uyuyor,
            rakip_uyuyor,

            hedef

        FROM read_parquet('{kaynak_yolu}')
    )
    TO '{cikti_yolu}'
    (FORMAT PARQUET)
""")

# Olusturulan dosyayi kontrol et
sonuc = baglanti.execute(f"""
    SELECT
        COUNT(*) AS toplam_kayit,
        COUNT(DISTINCT karsilasma_id) AS karsilasma_sayisi,
        COUNT(DISTINCT hedef) AS hedef_sinifi
    FROM read_parquet('{cikti_yolu}')
""").fetchone()

print("Toplam kayit:", sonuc[0])
print("Benzersiz karsilasma:", sonuc[1])
print("Hedef sinifi sayisi:", sonuc[2])

# Sutunlari kontrol et
sutunlar = baglanti.execute(f"""
    DESCRIBE
    SELECT *
    FROM read_parquet('{cikti_yolu}')
""").fetchdf()

print("\nMODEL VERISI SUTUNLARI")
print(sutunlar[["column_name", "column_type"]])

baglanti.close()

print("\nMODEL OZELLIKLERI HAZIR.")
print("Kaydedilen dosya:", cikti_yolu)
