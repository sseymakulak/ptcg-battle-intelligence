
import duckdb


# --------------------------------------------------
# 1. DOSYA YOLLARI
# --------------------------------------------------

girdi_yolu = "data/processed/model_ozellikleri.parquet"
cikti_yolu = "data/processed/yeni_model_ozellikleri.parquet"

print("\nYENI OZELLIKLER OLUSTURMA")
print("=" * 60)


# --------------------------------------------------
# 2. DUCKDB BAGLANTISI
# --------------------------------------------------

baglanti = duckdb.connect()


# --------------------------------------------------
# 3. YENI OZELLIKLERI OLUSTUR
# --------------------------------------------------

sorgu = f"""
COPY (
    SELECT
        *,

        -- Oyuncular arasindaki el ve deste farklari
        kendi_el_sayisi - rakip_el_sayisi
            AS el_farki,

        kendi_deste_sayisi - rakip_deste_sayisi
            AS deste_farki,

        -- Yedek ve aktif Pokemon farklari
        kendi_yedek_sayisi - rakip_yedek_sayisi
            AS yedek_farki,

        kendi_aktif_sayisi - rakip_aktif_sayisi
            AS aktif_farki,

        -- Toplam kart kaynaklari
        kendi_el_sayisi + kendi_deste_sayisi
            AS kendi_toplam_kart,

        rakip_el_sayisi + rakip_deste_sayisi
            AS rakip_toplam_kart,

        (
            kendi_el_sayisi + kendi_deste_sayisi
        ) - (
            rakip_el_sayisi + rakip_deste_sayisi
        ) AS toplam_kart_farki,

        -- Oyun alanindaki toplam Pokemon sayisi farki
        (
            kendi_aktif_sayisi + kendi_yedek_sayisi
        ) - (
            rakip_aktif_sayisi + rakip_yedek_sayisi
        ) AS tahta_farki,

        -- Zehir durumu farki
        CAST(kendi_zehirli AS INTEGER)
        - CAST(rakip_zehirli AS INTEGER)
            AS zehir_farki

    FROM '{girdi_yolu}'
) TO '{cikti_yolu}' (FORMAT PARQUET);
"""

baglanti.execute(sorgu)

print("Yeni ozellikler olusturuldu.")


# --------------------------------------------------
# 4. VERI SETINI KONTROL ET
# --------------------------------------------------

sonuc = baglanti.execute(f"""
    SELECT
        COUNT(*) AS toplam_gozlem,
        COUNT(DISTINCT karsilasma_id) AS karsilasma_sayisi,
        COUNT(DISTINCT hedef) AS hedef_sinif_sayisi
    FROM '{cikti_yolu}'
""").fetchone()

print("\nVERI SETI BILGILERI")
print("=" * 60)
print(f"Toplam gozlem: {sonuc[0]}")
print(f"Karsilasma sayisi: {sonuc[1]}")
print(f"Hedef sinif sayisi: {sonuc[2]}")


# --------------------------------------------------
# 5. YENI OZELLIKLERIN DAGILIMINI KONTROL ET
# --------------------------------------------------

ozellik_sorgusu = f"""
SELECT
    MIN(el_farki),
    MAX(el_farki),
    MIN(deste_farki),
    MAX(deste_farki),
    MIN(yedek_farki),
    MAX(yedek_farki),
    MIN(tahta_farki),
    MAX(tahta_farki)
FROM '{cikti_yolu}'
"""

dagilim = baglanti.execute(ozellik_sorgusu).fetchone()

print("\nYENI OZELLIK DEGER ARALIKLARI")
print("=" * 60)
print(f"El farki: {dagilim[0]} ile {dagilim[1]}")
print(f"Deste farki: {dagilim[2]} ile {dagilim[3]}")
print(f"Yedek farki: {dagilim[4]} ile {dagilim[5]}")
print(f"Tahta farki: {dagilim[6]} ile {dagilim[7]}")


# --------------------------------------------------
# 6. NULL KONTROLU
# --------------------------------------------------

null_sayisi = baglanti.execute(f"""
    SELECT
        COUNT(*) FILTER (WHERE el_farki IS NULL)
        + COUNT(*) FILTER (WHERE deste_farki IS NULL)
        + COUNT(*) FILTER (WHERE yedek_farki IS NULL)
        + COUNT(*) FILTER (WHERE aktif_farki IS NULL)
        + COUNT(*) FILTER (WHERE toplam_kart_farki IS NULL)
        + COUNT(*) FILTER (WHERE tahta_farki IS NULL)
        + COUNT(*) FILTER (WHERE zehir_farki IS NULL)
    FROM '{cikti_yolu}'
""").fetchone()[0]

print(f"\nYeni ozelliklerde toplam NULL degeri: {null_sayisi}")

baglanti.close()

print(f"\nDosya kaydedildi: {cikti_yolu}")
print("\nYENI OZELLIK OLUSTURMA TAMAMLANDI.")
