
import duckdb

parquet_yolu = "data/processed/oyun_ozellikleri.parquet"

baglanti = duckdb.connect(
    "data/processed/ptcg_analiz.duckdb"
)

print("\nOZELLIK DEGISKENLIK KONTROLU")
print("=" * 60)

# Her ozelligin kac farkli deger aldigini kontrol et
degisim = baglanti.execute(f"""
    SELECT
        COUNT(DISTINCT round) AS round_farkli_deger,
        COUNT(DISTINCT turn) AS turn_farkli_deger,

        COUNT(DISTINCT kendi_el_sayisi) AS kendi_el_farkli,
        COUNT(DISTINCT rakip_el_sayisi) AS rakip_el_farkli,

        COUNT(DISTINCT kendi_deste_sayisi) AS kendi_deste_farkli,
        COUNT(DISTINCT rakip_deste_sayisi) AS rakip_deste_farkli,

        COUNT(DISTINCT kendi_aktif_sayisi) AS kendi_aktif_farkli,
        COUNT(DISTINCT rakip_aktif_sayisi) AS rakip_aktif_farkli,

        COUNT(DISTINCT kendi_yedek_sayisi) AS kendi_yedek_farkli,
        COUNT(DISTINCT rakip_yedek_sayisi) AS rakip_yedek_farkli,

        COUNT(DISTINCT kendi_zehirli) AS kendi_zehirli_farkli,
        COUNT(DISTINCT rakip_zehirli) AS rakip_zehirli_farkli,

        COUNT(DISTINCT kendi_yanik) AS kendi_yanik_farkli,
        COUNT(DISTINCT rakip_yanik) AS rakip_yanik_farkli,

        COUNT(DISTINCT kendi_uyuyor) AS kendi_uyuyor_farkli,
        COUNT(DISTINCT rakip_uyuyor) AS rakip_uyuyor_farkli

    FROM read_parquet('{parquet_yolu}')
""").fetchdf()

print("\nFARKLI DEGER SAYILARI")
print(degisim.T)

# Boolean ozelliklerin True sayilarini kontrol et
print("\nBOOLEAN OZELLIKLERDE TRUE SAYILARI")

durum = baglanti.execute(f"""
    SELECT
        COUNT(*) FILTER (WHERE kendi_zehirli) AS kendi_zehirli_true,
        COUNT(*) FILTER (WHERE rakip_zehirli) AS rakip_zehirli_true,

        COUNT(*) FILTER (WHERE kendi_yanik) AS kendi_yanik_true,
        COUNT(*) FILTER (WHERE rakip_yanik) AS rakip_yanik_true,

        COUNT(*) FILTER (WHERE kendi_uyuyor) AS kendi_uyuyor_true,
        COUNT(*) FILTER (WHERE rakip_uyuyor) AS rakip_uyuyor_true

    FROM read_parquet('{parquet_yolu}')
""").fetchdf()

print(durum)

# Sayisal ozelliklerin minimum ve maksimum degerleri
print("\nSAYISAL OZELLIK ARALIKLARI")

aralik = baglanti.execute(f"""
    SELECT
        MIN(round) AS round_min,
        MAX(round) AS round_max,

        MIN(turn) AS turn_min,
        MAX(turn) AS turn_max,

        MIN(kendi_el_sayisi) AS el_min,
        MAX(kendi_el_sayisi) AS el_max,

        MIN(kendi_deste_sayisi) AS deste_min,
        MAX(kendi_deste_sayisi) AS deste_max,

        MIN(kendi_aktif_sayisi) AS aktif_min,
        MAX(kendi_aktif_sayisi) AS aktif_max,

        MIN(kendi_yedek_sayisi) AS yedek_min,
        MAX(kendi_yedek_sayisi) AS yedek_max

    FROM read_parquet('{parquet_yolu}')
""").fetchdf()

print(aralik)

baglanti.close()

print("\nDEGISKENLIK KONTROLU TAMAMLANDI.")
