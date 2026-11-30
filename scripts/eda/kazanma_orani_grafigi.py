
import duckdb
import matplotlib.pyplot as plt

# Veri tabanina baglan
baglanti = duckdb.connect(
    "data/processed/ptcg_analiz.duckdb",
    read_only=True
)

# Adim araligina gore kazanma ve kaybetme sayilari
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

        SUM(CASE WHEN odul_oyuncu_0 = 1 THEN 1 ELSE 0 END)
            AS kazanma,

        SUM(CASE WHEN odul_oyuncu_0 = -1 THEN 1 ELSE 0 END)
            AS kaybetme

    FROM karsilasma_ozetleri
    WHERE odul_oyuncu_0 IN (-1, 1)
    GROUP BY adim_araligi
    ORDER BY MIN(adim_sayisi)
""").fetchall()

baglanti.close()

# Verileri ayir
araliklar = [sonuc[0] for sonuc in sonuclar]
kazanma = [sonuc[1] for sonuc in sonuclar]
kaybetme = [sonuc[2] for sonuc in sonuclar]

# Kazanma oranlarini hesapla
kazanma_oranlari = [
    k / (k + kyt) * 100
    for k, kyt in zip(kazanma, kaybetme)
]

# Grafik olustur
plt.figure(figsize=(10, 6))

cubuklar = plt.bar(
    araliklar,
    kazanma_oranlari,
    edgecolor="black"
)

plt.axhline(
    y=50,
    linestyle="--",
    label="Referans: %50"
)

plt.title("Karsilasma Adim Araligina Gore Kazanma Orani")
plt.xlabel("Adim Araligi")
plt.ylabel("Kazanma Orani (%)")
plt.ylim(0, 100)
plt.legend()
plt.grid(axis="y", alpha=0.3)

# Cubuklarin uzerine oranlari yaz
for cubuk, oran in zip(cubuklar, kazanma_oranlari):
    plt.text(
        cubuk.get_x() + cubuk.get_width() / 2,
        cubuk.get_height() + 1,
        f"%{oran:.1f}",
        ha="center"
    )

plt.tight_layout()
plt.savefig(
    "reports/kazanma_oranlari.png",
    dpi=300
)

plt.show()
