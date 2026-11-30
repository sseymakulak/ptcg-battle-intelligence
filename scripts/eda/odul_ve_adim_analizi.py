
import duckdb

# Veri tabanina baglan
baglanti = duckdb.connect(
    "data/processed/ptcg_analiz.duckdb",
    read_only=True
)

# 1. Kazanma, kaybetme ve ozel sonuc dagilimi
print("\nOYUNCU 0 - SONUC DAGILIMI")
print("=" * 50)

sonuclar = baglanti.execute("""
    SELECT
        odul_oyuncu_0,
        COUNT(*) AS karsilasma_sayisi,
        ROUND(AVG(adim_sayisi), 2) AS ortalama_adim,
        MIN(adim_sayisi) AS en_kisa,
        MAX(adim_sayisi) AS en_uzun
    FROM karsilasma_ozetleri
    GROUP BY odul_oyuncu_0
    ORDER BY odul_oyuncu_0 DESC
""").fetchall()

for sonuc in sonuclar:
    print(
        f"Odul: {sonuc[0]:>3} | "
        f"Karsilasma: {sonuc[1]:>4} | "
        f"Ortalama adim: {sonuc[2]:>7} | "
        f"Min: {sonuc[3]:>3} | "
        f"Max: {sonuc[4]:>3}"
    )


# 2. Adim araligina ve sonuca gore dagilim
print("\nADIM ARALIGI VE SONUC ILISKISI")
print("=" * 50)

sonuclar = baglanti.execute("""
    SELECT
        CASE
            WHEN adim_sayisi < 200 THEN '100-199'
            WHEN adim_sayisi < 300 THEN '200-299'
            WHEN adim_sayisi < 400 THEN '300-399'
            WHEN adim_sayisi < 500 THEN '400-499'
            WHEN adim_sayisi < 600 THEN '500-599'
            WHEN adim_sayisi < 700 THEN '600-699'
            ELSE '700+'
        END AS adim_araligi,

        COUNT(*) AS toplam,

        SUM(CASE WHEN odul_oyuncu_0 = 1 THEN 1 ELSE 0 END)
            AS kazanma,

        SUM(CASE WHEN odul_oyuncu_0 = -1 THEN 1 ELSE 0 END)
            AS kaybetme,

        SUM(CASE WHEN odul_oyuncu_0 = 0 THEN 1 ELSE 0 END)
            AS ozel_sonuc

    FROM karsilasma_ozetleri
    GROUP BY adim_araligi
    ORDER BY MIN(adim_sayisi)
""").fetchall()

for sonuc in sonuclar:
    print(
        f"{sonuc[0]:>7} | "
        f"Toplam: {sonuc[1]:>4} | "
        f"Kazanma: {sonuc[2]:>4} | "
        f"Kaybetme: {sonuc[3]:>4} | "
        f"Ozel: {sonuc[4]:>2}"
    )


# 3. Ozel sonucu olan karsilasmayi bul
print("\nOZEL SONUCLU KARSILASMA")
print("=" * 50)

sonuc = baglanti.execute("""
    SELECT
        karsilasma_dosyasi,
        karsilasma_id,
        adim_sayisi,
        odul_oyuncu_0,
        odul_oyuncu_1
    FROM karsilasma_ozetleri
    WHERE odul_oyuncu_0 = 0
""").fetchall()

for kayit in sonuc:
    print(kayit)

baglanti.close()
