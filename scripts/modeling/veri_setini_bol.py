
import duckdb
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit

kaynak_yolu = "data/processed/model_ozellikleri.parquet"
egitim_yolu = "data/processed/egitim_verisi.parquet"
test_yolu = "data/processed/test_verisi.parquet"

baglanti = duckdb.connect(
    "data/processed/ptcg_analiz.duckdb"
)

print("\nVERI SETI BOLME ISLEMI")
print("=" * 60)

# Benzersiz karsilasma kimliklerini DuckDB ile al
karsilasmalar = baglanti.execute(f"""
    SELECT DISTINCT karsilasma_id
    FROM read_parquet('{kaynak_yolu}')
    ORDER BY karsilasma_id
""").fetchdf()

print("Toplam karsilasma:", len(karsilasmalar))

# Karsilasma bazli egitim-test ayrimi
bolucu = GroupShuffleSplit(
    n_splits=1,
    test_size=0.20,
    random_state=42
)

egitim_indeksleri, test_indeksleri = next(
    bolucu.split(
        karsilasmalar,
        groups=karsilasmalar["karsilasma_id"]
    )
)

egitim_idleri = karsilasmalar.iloc[egitim_indeksleri].copy()
test_idleri = karsilasmalar.iloc[test_indeksleri].copy()

# Kimlik listelerini DuckDB'ye aktar
baglanti.register("egitim_idleri", egitim_idleri)
baglanti.register("test_idleri", test_idleri)

# Egitim verisini kaydet
baglanti.execute(f"""
    COPY (
        SELECT veri.*
        FROM read_parquet('{kaynak_yolu}') AS veri
        INNER JOIN egitim_idleri AS secim
            ON veri.karsilasma_id = secim.karsilasma_id
    )
    TO '{egitim_yolu}'
    (FORMAT PARQUET)
""")

# Test verisini kaydet
baglanti.execute(f"""
    COPY (
        SELECT veri.*
        FROM read_parquet('{kaynak_yolu}') AS veri
        INNER JOIN test_idleri AS secim
            ON veri.karsilasma_id = secim.karsilasma_id
    )
    TO '{test_yolu}'
    (FORMAT PARQUET)
""")

# Egitim ve test verilerini kontrol et
egitim_ozet = baglanti.execute(f"""
    SELECT
        COUNT(*) AS gozlem,
        COUNT(DISTINCT karsilasma_id) AS karsilasma,
        ROUND(AVG(hedef) * 100, 2) AS kazanma_orani
    FROM read_parquet('{egitim_yolu}')
""").fetchone()

test_ozet = baglanti.execute(f"""
    SELECT
        COUNT(*) AS gozlem,
        COUNT(DISTINCT karsilasma_id) AS karsilasma,
        ROUND(AVG(hedef) * 100, 2) AS kazanma_orani
    FROM read_parquet('{test_yolu}')
""").fetchone()

# Karsilasma cakismasi kontrolu
cakisma = baglanti.execute(f"""
    SELECT COUNT(*)
    FROM (
        SELECT DISTINCT karsilasma_id
        FROM read_parquet('{egitim_yolu}')

        INTERSECT

        SELECT DISTINCT karsilasma_id
        FROM read_parquet('{test_yolu}')
    )
""").fetchone()[0]

print("\nEGITIM VERISI")
print("Gozlem sayisi:", egitim_ozet[0])
print("Karsilasma sayisi:", egitim_ozet[1])
print("Kazanma orani (%):", egitim_ozet[2])

print("\nTEST VERISI")
print("Gozlem sayisi:", test_ozet[0])
print("Karsilasma sayisi:", test_ozet[1])
print("Kazanma orani (%):", test_ozet[2])

print("\nKARSILASMA CAKISMA KONTROLU")
print("Ortak karsilasma sayisi:", cakisma)

if cakisma != 0:
    raise ValueError("Egitim ve test verilerinde karsilasma cakismasi var!")

print("\nVERI SETI BASARIYLA BOLUNDU.")

baglanti.close()
