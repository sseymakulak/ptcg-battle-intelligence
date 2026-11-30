
import duckdb

baglanti = duckdb.connect(
    "data/processed/ptcg_analiz.duckdb",
    read_only=True
)

print("\nODUL CIFTI KONTROLU")
print("=" * 50)

sonuclar = baglanti.execute("""
    SELECT
        odul_oyuncu_0,
        odul_oyuncu_1,
        COUNT(*) AS sayi
    FROM karsilasma_ozetleri
    GROUP BY odul_oyuncu_0, odul_oyuncu_1
    ORDER BY sayi DESC
""").fetchall()

for sonuc in sonuclar:
    print(sonuc)


print("\nODULLERIN TOPLAMI")
print("=" * 50)

sonuclar = baglanti.execute("""
    SELECT
        odul_oyuncu_0 + odul_oyuncu_1 AS odul_toplami,
        COUNT(*) AS sayi
    FROM karsilasma_ozetleri
    GROUP BY odul_toplami
    ORDER BY odul_toplami
""").fetchall()

for sonuc in sonuclar:
    print(sonuc)


print("\nHEDEF DEGISKEN ICIN KAYIT SAYILARI")
print("=" * 50)

sonuc = baglanti.execute("""
    SELECT
        COUNT(*) AS toplam,
        COUNT(*) FILTER (WHERE odul_oyuncu_0 = 1) AS kazanma,
        COUNT(*) FILTER (WHERE odul_oyuncu_0 = -1) AS kaybetme,
        COUNT(*) FILTER (WHERE odul_oyuncu_0 = 0) AS ozel
    FROM karsilasma_ozetleri
""").fetchone()

print("Dönen sütun sayısı:", len(sonuc))
print("Toplam:", sonuc[0])
print("Kazanma:", sonuc[1])
print("Kaybetme:", sonuc[2])
print("Ozel:", sonuc[3])

baglanti.close()
