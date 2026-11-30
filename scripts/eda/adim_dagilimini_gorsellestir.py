
import duckdb
import matplotlib.pyplot as plt

# Veri tabanina baglan
baglanti = duckdb.connect(
    "data/processed/ptcg_analiz.duckdb",
    read_only=True
)

# Adim sayilarini getir
sonuclar = baglanti.execute("""
    SELECT adim_sayisi
    FROM karsilasma_ozetleri
    ORDER BY adim_sayisi
""").fetchall()

adim_sayilari = [kayit[0] for kayit in sonuclar]

baglanti.close()

# Histogram grafigi
plt.figure(figsize=(10, 6))

plt.hist(
    adim_sayilari,
    bins=20,
    edgecolor="black"
)

plt.title("PTCG Karsilasmalarinin Adim Sayisi Dagilimi")
plt.xlabel("Adim Sayisi")
plt.ylabel("Karsilasma Sayisi")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig(
    "reports/adim_sayisi_dagilimi.png",
    dpi=300
)

plt.show()

