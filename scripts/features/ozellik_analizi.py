
import duckdb

parquet_yolu = "data/processed/oyun_ozellikleri.parquet"

baglanti = duckdb.connect(
    "data/processed/ptcg_analiz.duckdb"
)

print("\nOZELLIK ANALIZI")
print("=" * 60)

# Kazanma ve kaybetme durumlarina gore sayisal ozellik ortalamalari
print("\n1. HEDEFE GORE SAYISAL OZELLIK ORTALAMALARI")

sayisal_analiz = baglanti.execute(f"""
    SELECT
        hedef,
        COUNT(*) AS gozlem_sayisi,

        ROUND(AVG(kendi_el_sayisi), 2) AS kendi_el_ort,
        ROUND(AVG(rakip_el_sayisi), 2) AS rakip_el_ort,

        ROUND(AVG(kendi_deste_sayisi), 2) AS kendi_deste_ort,
        ROUND(AVG(rakip_deste_sayisi), 2) AS rakip_deste_ort,

        ROUND(AVG(kendi_aktif_sayisi), 2) AS kendi_aktif_ort,
        ROUND(AVG(rakip_aktif_sayisi), 2) AS rakip_aktif_ort,

        ROUND(AVG(kendi_yedek_sayisi), 2) AS kendi_yedek_ort,
        ROUND(AVG(rakip_yedek_sayisi), 2) AS rakip_yedek_ort

    FROM read_parquet('{parquet_yolu}')
    GROUP BY hedef
    ORDER BY hedef
""").fetchdf()

print(sayisal_analiz)

# Durum etkilerinin gozlem bazinda oranlari
print("\n2. HEDEFE GORE DURUM ORANLARI")

durum_analizi = baglanti.execute(f"""
    SELECT
        hedef,
        ROUND(AVG(kendi_zehirli::INTEGER) * 100, 2)
            AS kendi_zehirli_oran,
        ROUND(AVG(rakip_zehirli::INTEGER) * 100, 2)
            AS rakip_zehirli_oran,

        ROUND(AVG(kendi_yanik::INTEGER) * 100, 2)
            AS kendi_yanik_oran,
        ROUND(AVG(rakip_yanik::INTEGER) * 100, 2)
            AS rakip_yanik_oran,

        ROUND(AVG(kendi_uyuyor::INTEGER) * 100, 2)
            AS kendi_uyuyor_oran,
        ROUND(AVG(rakip_uyuyor::INTEGER) * 100, 2)
            AS rakip_uyuyor_oran

    FROM read_parquet('{parquet_yolu}')
    GROUP BY hedef
    ORDER BY hedef
""").fetchdf()

print(durum_analizi)

# Oyun asamalarinin dagilimi
print("\n3. ROUND DAGILIMI")

round_analizi = baglanti.execute(f"""
    SELECT
        round,
        COUNT(*) AS gozlem_sayisi,
        ROUND(AVG(hedef) * 100, 2) AS kazanma_orani
    FROM read_parquet('{parquet_yolu}')
    GROUP BY round
    ORDER BY round
""").fetchdf()

print(round_analizi)

# Aktif ve yedek Pokemon sayilarinin dagilimi
print("\n4. AKTIF POKEMON DAGILIMI")

aktif_analizi = baglanti.execute(f"""
    SELECT
        kendi_aktif_sayisi,
        COUNT(*) AS gozlem_sayisi,
        ROUND(AVG(hedef) * 100, 2) AS kazanma_orani
    FROM read_parquet('{parquet_yolu}')
    GROUP BY kendi_aktif_sayisi
    ORDER BY kendi_aktif_sayisi
""").fetchdf()

print(aktif_analizi)

baglanti.close()

print("\nOZELLIK ANALIZI TAMAMLANDI.")
