
import duckdb


# --------------------------------------------------
# 1. DOSYA YOLLARI
# --------------------------------------------------

yeni_veri_yolu = "data/processed/yeni_model_ozellikleri.parquet"

eski_egitim_yolu = "data/processed/egitim_verisi.parquet"
eski_test_yolu = "data/processed/test_verisi.parquet"

yeni_egitim_yolu = "data/processed/yeni_egitim_verisi.parquet"
yeni_test_yolu = "data/processed/yeni_test_verisi.parquet"

print("\nYENI VERI SETINI EGITIM VE TEST OLARAK AYIRMA")
print("=" * 60)


# --------------------------------------------------
# 2. DUCKDB BAGLANTISI
# --------------------------------------------------

baglanti = duckdb.connect()


# --------------------------------------------------
# 3. ESKI EGITIM KARSILASMALARINI KORU
# --------------------------------------------------

baglanti.execute(f"""
COPY (
    SELECT yeni.*
    FROM read_parquet('{yeni_veri_yolu}') AS yeni
    INNER JOIN (
        SELECT DISTINCT karsilasma_id
        FROM read_parquet('{eski_egitim_yolu}')
    ) AS eski
    USING (karsilasma_id)
) TO '{yeni_egitim_yolu}' (FORMAT PARQUET);
""")

print("Yeni egitim verisi olusturuldu.")


# --------------------------------------------------
# 4. ESKI TEST KARSILASMALARINI KORU
# --------------------------------------------------

baglanti.execute(f"""
COPY (
    SELECT yeni.*
    FROM read_parquet('{yeni_veri_yolu}') AS yeni
    INNER JOIN (
        SELECT DISTINCT karsilasma_id
        FROM read_parquet('{eski_test_yolu}')
    ) AS eski
    USING (karsilasma_id)
) TO '{yeni_test_yolu}' (FORMAT PARQUET);
""")

print("Yeni test verisi olusturuldu.")


# --------------------------------------------------
# 5. VERI SETLERINI KONTROL ET
# --------------------------------------------------

egitim_bilgisi = baglanti.execute(f"""
SELECT
    COUNT(*) AS gozlem_sayisi,
    COUNT(DISTINCT karsilasma_id) AS karsilasma_sayisi,
    COUNT(DISTINCT hedef) AS hedef_sinif_sayisi
FROM read_parquet('{yeni_egitim_yolu}')
""").fetchone()

test_bilgisi = baglanti.execute(f"""
SELECT
    COUNT(*) AS gozlem_sayisi,
    COUNT(DISTINCT karsilasma_id) AS karsilasma_sayisi,
    COUNT(DISTINCT hedef) AS hedef_sinif_sayisi
FROM read_parquet('{yeni_test_yolu}')
""").fetchone()

print("\nEGITIM VERISI")
print("=" * 60)
print(f"Gozlem sayisi: {egitim_bilgisi[0]}")
print(f"Karsilasma sayisi: {egitim_bilgisi[1]}")
print(f"Hedef sinif sayisi: {egitim_bilgisi[2]}")

print("\nTEST VERISI")
print("=" * 60)
print(f"Gozlem sayisi: {test_bilgisi[0]}")
print(f"Karsilasma sayisi: {test_bilgisi[1]}")
print(f"Hedef sinif sayisi: {test_bilgisi[2]}")


# --------------------------------------------------
# 6. KARSILASMA KESISIMINI KONTROL ET
# --------------------------------------------------

ortak_karsilasma = baglanti.execute(f"""
SELECT COUNT(*)
FROM (
    SELECT DISTINCT karsilasma_id
    FROM read_parquet('{yeni_egitim_yolu}')

    INTERSECT

    SELECT DISTINCT karsilasma_id
    FROM read_parquet('{yeni_test_yolu}')
)
""").fetchone()[0]

print(f"\nEgitim-test ortak karsilasma sayisi: {ortak_karsilasma}")


# --------------------------------------------------
# 7. OZELLIK SAYISINI KONTROL ET
# --------------------------------------------------

sutun_sayisi = len(
    baglanti.execute(f"""
        DESCRIBE SELECT *
        FROM read_parquet('{yeni_egitim_yolu}')
    """).fetchall()
)

print(f"Toplam sutun sayisi: {sutun_sayisi}")

baglanti.close()

print("\nYENI VERI SETI AYIRMA TAMAMLANDI.")
