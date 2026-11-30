
import duckdb
import shap
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestClassifier


# --------------------------------------------------
# 1. VERIYI OKU
# --------------------------------------------------

print("\nSHAP ANALIZI")
print("=" * 60)

baglanti = duckdb.connect()

egitim_verisi = baglanti.execute("""
    SELECT *
    FROM 'data/processed/egitim_verisi.parquet'
""").df()

test_verisi = baglanti.execute("""
    SELECT *
    FROM 'data/processed/test_verisi.parquet'
""").df()

baglanti.close()

hedef_kolon = "hedef"
grup_kolon = "karsilasma_id"

ozellik_kolonlari = [
    kolon
    for kolon in egitim_verisi.columns
    if kolon not in [hedef_kolon, grup_kolon]
]

x_egitim = egitim_verisi[ozellik_kolonlari]
y_egitim = egitim_verisi[hedef_kolon]

# Test verisinden sabit ve tekrarlanabilir orneklem sec.
x_test = (
    test_verisi[ozellik_kolonlari]
    .sample(n=min(2000, len(test_verisi)), random_state=42)
)

print(f"Egitim gozlem sayisi: {len(x_egitim)}")
print(f"SHAP analiz gozlem sayisi: {len(x_test)}")
print(f"Ozellik sayisi: {len(ozellik_kolonlari)}")


# --------------------------------------------------
# 2. RANDOM FOREST MODELINI EGIT
# --------------------------------------------------

egitim_grup_sayilari = (
    egitim_verisi.groupby(grup_kolon)[grup_kolon]
    .transform("count")
)

egitim_agirliklari = 1 / egitim_grup_sayilari

model = RandomForestClassifier(
    n_estimators=150,
    max_depth=12,
    min_samples_leaf=30,
    max_features="sqrt",
    random_state=42,
    n_jobs=-1
)

model.fit(
    x_egitim,
    y_egitim,
    sample_weight=egitim_agirliklari
)

print("\nRandom Forest modeli egitildi.")


# --------------------------------------------------
# 3. SHAP DEGERLERINI HESAPLA
# --------------------------------------------------

print("\nSHAP degerleri hesaplaniyor...")

aciklayici = shap.TreeExplainer(model)

shap_degerleri = aciklayici.shap_values(x_test)

# SHAP surumune gore cikti list veya ndarray olabilir.
if isinstance(shap_degerleri, list):
    pozitif_sinif_degerleri = shap_degerleri[1]
elif len(shap_degerleri.shape) == 3:
    pozitif_sinif_degerleri = shap_degerleri[:, :, 1]
else:
    pozitif_sinif_degerleri = shap_degerleri

print("SHAP hesaplamasi tamamlandi.")


# --------------------------------------------------
# 4. OZELLIK ONEM SIRALAMASI
# --------------------------------------------------

ortalama_shap = abs(pozitif_sinif_degerleri).mean(axis=0)

onem_tablosu = pd.DataFrame({
    "ozellik": ozellik_kolonlari,
    "ortalama_shap": ortalama_shap
})

onem_tablosu = onem_tablosu.sort_values(
    by="ortalama_shap",
    ascending=False
).reset_index(drop=True)

print("\nSHAP OZELLIK ONEM SIRALAMASI")
print("=" * 60)
print(
    onem_tablosu.to_string(
        index=False,
        formatters={
            "ortalama_shap": "{:.6f}".format
        }
    )
)


# --------------------------------------------------
# 5. SHAP GRAFIKLERI
# --------------------------------------------------

plt.figure(figsize=(10, 8))

shap.summary_plot(
    pozitif_sinif_degerleri,
    x_test,
    show=False,
    plot_type="bar"
)

plt.title("SHAP - Ozellik Onemleri")
plt.tight_layout()
plt.savefig(
    "reports/shap_ozellik_onemleri.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close()

print("\nSHAP onem grafigi kaydedildi.")


plt.figure(figsize=(10, 8))

shap.summary_plot(
    pozitif_sinif_degerleri,
    x_test,
    show=False
)

plt.title("SHAP - Ozellik Etkileri")
plt.tight_layout()
plt.savefig(
    "reports/shap_ozellik_etkileri.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close()

print("SHAP etki grafigi kaydedildi.")


# --------------------------------------------------
# 6. SONUCLARI KAYDET
# --------------------------------------------------

onem_tablosu.to_csv(
    "reports/shap_onemleri.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nSonuclar kaydedildi:")
print("reports/shap_onemleri.csv")
print("reports/shap_ozellik_onemleri.png")
print("reports/shap_ozellik_etkileri.png")

print("\nSHAP ANALIZI TAMAMLANDI.")
