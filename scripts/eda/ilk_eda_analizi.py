
import duckdb

# Veri tabanina baglan
baglanti = duckdb.connect(
    "data/processed/ptcg_analiz.duckdb",
    read_only=True
)

print("\nKARSILASMA SAYISI")
print("=" * 40)

sonuc = baglanti.execute("""
    SELECT COUNT(*)
    FROM karsilasma_ozetleri
""").fetchone()

print("Toplam karsilasma:", sonuc[0])


print("\nADIM SAYISI ISTATISTIKLERI")
print("=" * 40)

sonuc = baglanti.execute("""
    SELECT
        MIN(adim_sayisi),
        MAX(adim_sayisi),
        ROUND(AVG(adim_sayisi), 2),
        MEDIAN(adim_sayisi)
    FROM karsilasma_ozetleri
""").fetchone()

print("En kisa karsilasma:", sonuc[0])
print("En uzun karsilasma:", sonuc[1])
print("Ortalama adim sayisi:", sonuc[2])
print("Medyan adim sayisi:", sonuc[3])


print("\nADIM SAYISI DAGILIMI")
print("=" * 40)

sonuclar = baglanti.execute("""
    SELECT
        CASE
            WHEN adim_sayisi < 100 THEN '0-99'
            WHEN adim_sayisi < 300 THEN '100-299'
            WHEN adim_sayisi < 500 THEN '300-499'
            WHEN adim_sayisi < 700 THEN '500-699'
            ELSE '700+'
        END AS adim_araligi,
        COUNT(*) AS karsilasma_sayisi
    FROM karsilasma_ozetleri
    GROUP BY adim_araligi
    ORDER BY MIN(adim_sayisi)
""").fetchall()

for aralik, sayi in sonuclar:
    print(f"{aralik}: {sayi}")


baglanti.close()
