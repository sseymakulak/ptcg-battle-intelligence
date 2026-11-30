
import duckdb
from scipy.stats import binomtest, chi2_contingency

# Veri tabanina baglan
baglanti = duckdb.connect(
    "data/processed/ptcg_analiz.duckdb",
    read_only=True
)

# Ozel sonuc olan karsilasmayi disarida tut
sonuc = baglanti.execute("""
    SELECT
        odul_oyuncu_0,
        CASE
            WHEN adim_sayisi < 200 THEN '100-199'
            WHEN adim_sayisi < 300 THEN '200-299'
            WHEN adim_sayisi < 400 THEN '300-399'
            WHEN adim_sayisi < 500 THEN '400-499'
            WHEN adim_sayisi < 600 THEN '500-599'
            WHEN adim_sayisi < 700 THEN '600-699'
            ELSE '700+'
        END AS adim_araligi
    FROM karsilasma_ozetleri
    WHERE odul_oyuncu_0 IN (-1, 1)
""").fetchall()

baglanti.close()

# Kazanma ve kaybetme sayilari
kazanma = sum(1 for kayit in sonuc if kayit[0] == 1)
kaybetme = sum(1 for kayit in sonuc if kayit[0] == -1)

print("\n1. BINOM TESTI")
print("=" * 45)

test_sonucu = binomtest(
    kazanma,
    kazanma + kaybetme,
    p=0.5,
    alternative="two-sided"
)

print("Kazanma:", kazanma)
print("Kaybetme:", kaybetme)
print("Kazanma orani:", round(kazanma / (kazanma + kaybetme) * 100, 2))
print("P-degeri:", test_sonucu.pvalue)

if test_sonucu.pvalue < 0.05:
    print("Sonuc: %50 oranindan istatistiksel olarak anlamli fark var.")
else:
    print("Sonuc: %50 oranindan anlamli fark tespit edilemedi.")


print("\n2. KI-KARE BAGIMSIZLIK TESTI")
print("=" * 45)

araliklar = [
    "100-199",
    "200-299",
    "300-399",
    "400-499",
    "500-599",
    "600-699",
    "700+"
]

# Satirlar adim araliklarini,
# sutunlar kazanma ve kaybetme sayilarini temsil eder.
tablo = []

for aralik in araliklar:
    aralik_kazanma = sum(
        1 for kayit in sonuc
        if kayit[1] == aralik and kayit[0] == 1
    )

    aralik_kaybetme = sum(
        1 for kayit in sonuc
        if kayit[1] == aralik and kayit[0] == -1
    )

    tablo.append([aralik_kazanma, aralik_kaybetme])

ki_kare, p_degeri, serbestlik_derecesi, beklenen = (
    chi2_contingency(tablo)
)

print("Ki-kare degeri:", round(ki_kare, 4))
print("Serbestlik derecesi:", serbestlik_derecesi)
print("P-degeri:", round(p_degeri, 6))

if p_degeri < 0.05:
    print("Sonuc: Adim araligi ve sonuc arasinda anlamli iliski var.")
else:
    print("Sonuc: Anlamli bir iliski tespit edilemedi.")

# Ki-kare testinin varsayimini kontrol et
dusuk_beklenen = (beklenen < 5).sum()

print("Beklenen frekansi 5'ten kucuk hucre sayisi:", dusuk_beklenen)
