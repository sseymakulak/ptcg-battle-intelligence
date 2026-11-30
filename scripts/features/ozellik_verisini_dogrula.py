
import duckdb

parquet_yolu = "data/processed/oyun_ozellikleri.parquet"

baglanti = duckdb.connect(
    "data/processed/ptcg_analiz.duckdb"
)

print("\nOZELLIK VERISI DOGRULAMA")
print("=" * 60)

# Parquet dosyasindaki toplam kayit sayisi
toplam = baglanti.execute(f"""
    SELECT COUNT(*)
    FROM read_parquet('{parquet_yolu}')
""").fetchone()[0]

print("Toplam gozlem:", toplam)

# Benzersiz karsilasma sayisi
karsilasma = baglanti.execute(f"""
    SELECT COUNT(DISTINCT karsilasma_id)
    FROM read_parquet('{parquet_yolu}')
""").fetchone()[0]

print("Benzersiz karsilasma:", karsilasma)

# Hedef dagilimi
print("\nHEDEF DAGILIMI")

hedef = baglanti.execute(f"""
    SELECT
        hedef,
        COUNT(*) AS kayit_sayisi,
        ROUND(
            COUNT(*) * 100.0 /
            SUM(COUNT(*)) OVER (),
            2
        ) AS oran
    FROM read_parquet('{parquet_yolu}')
    GROUP BY hedef
    ORDER BY hedef
""").fetchdf()

print(hedef)

# Eksik deger kontrolu
print("\nEKSIK DEGER KONTROLU")

eksik = baglanti.execute(f"""
    SELECT
        COUNT(*) - COUNT(round) AS round_eksik,
        COUNT(*) - COUNT(turn) AS turn_eksik,
        COUNT(*) - COUNT(kendi_el_sayisi) AS el_eksik,
        COUNT(*) - COUNT(rakip_el_sayisi) AS rakip_el_eksik,
        COUNT(*) - COUNT(kendi_deste_sayisi) AS deste_eksik,
        COUNT(*) - COUNT(rakip_deste_sayisi) AS rakip_deste_eksik
    FROM read_parquet('{parquet_yolu}')
""").fetchdf()

print(eksik)

# Karsilasma basina gozlem sayisi
print("\nKARSILASMA BASINA GOZLEM")

ozet = baglanti.execute(f"""
    SELECT
        ROUND(AVG(gozlem_sayisi), 2) AS ortalama,
        MIN(gozlem_sayisi) AS minimum,
        MAX(gozlem_sayisi) AS maksimum
    FROM (
        SELECT
            karsilasma_id,
            COUNT(*) AS gozlem_sayisi
        FROM read_parquet('{parquet_yolu}')
        GROUP BY karsilasma_id
    )
""").fetchdf()

print(ozet)

baglanti.close()

print("\nDOGRULAMA TAMAMLANDI.")
