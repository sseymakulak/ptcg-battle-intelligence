"""
Şimdi modelin verdiği kazanma olasılıklarının ne kadar güvenilir olduğunu inceleyeceğiz.

Örneğin model bir gözleme %70 kazanma olasılığı verdiğinde, benzer olasılık verilen gözlemlerin 
yaklaşık %70'inde gerçekten kazanma gerçekleşiyor mu?

Buna Calibration (olasılık kalibrasyonu) denir.

"""

import json
import joblib
import duckdb
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.calibration import calibration_curve
from sklearn.metrics import brier_score_loss


# --------------------------------------------------
# 1. DOSYA YOLLARI
# --------------------------------------------------

PROJE_DIZINI = Path(__file__).resolve().parents[2]

MODEL_YOLU = (
    PROJE_DIZINI / "models" / "trained"
    / "random_forest_14_ozellik.joblib"
)

BILGI_YOLU = (
    PROJE_DIZINI / "models" / "trained"
    / "random_forest_14_ozellik_bilgileri.json"
)

TEST_YOLU = (
    PROJE_DIZINI / "data" / "processed"
    / "test_verisi.parquet"
)

METRIK_DIZINI = PROJE_DIZINI / "reports" / "metrics"
GRAFIK_DIZINI = PROJE_DIZINI / "reports" / "figures"

METRIK_DIZINI.mkdir(parents=True, exist_ok=True)
GRAFIK_DIZINI.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. MODELI VE OZELLIKLERI YUKLE
# --------------------------------------------------

print("\nOLASILIK KALIBRASYON ANALIZI")
print("=" * 60)

model = joblib.load(MODEL_YOLU)

with open(BILGI_YOLU, "r", encoding="utf-8") as dosya:
    model_bilgileri = json.load(dosya)

ozellik_kolonlari = model_bilgileri["ozellikler"]

print("Model yuklendi.")
print("Ozellik sayisi:", len(ozellik_kolonlari))


# --------------------------------------------------
# 3. TEST VERISINI OKU
# --------------------------------------------------

baglanti = duckdb.connect()

test_verisi = baglanti.execute(
    "SELECT * FROM read_parquet(?)",
    [str(TEST_YOLU)]
).df()

baglanti.close()

x_test = test_verisi[ozellik_kolonlari]
y_test = test_verisi["hedef"]


# --------------------------------------------------
# 4. TAHMIN OLASILIKLARINI HESAPLA
# --------------------------------------------------

tahmin_olasiliklari = model.predict_proba(x_test)[:, 1]


# --------------------------------------------------
# 5. BRIER SCORE HESAPLA
# --------------------------------------------------

brier_skoru = brier_score_loss(
    y_test,
    tahmin_olasiliklari
)

print("\nBRIER SCORE")
print("=" * 60)
print(f"Brier Score: {brier_skoru:.5f}")


# --------------------------------------------------
# 6. KALIBRASYON EGRISINI HESAPLA
# --------------------------------------------------

gercek_oran, tahmin_ortalama = calibration_curve(
    y_test,
    tahmin_olasiliklari,
    n_bins=10,
    strategy="uniform"
)

kalibrasyon_tablo = pd.DataFrame({
    "ortalama_tahmin_olasiligi": tahmin_ortalama,
    "gercek_kazanma_orani": gercek_oran
})

print("\nKALIBRASYON TABLOSU")
print("=" * 60)
print(kalibrasyon_tablo.to_string(index=False))


# --------------------------------------------------
# 7. KALIBRASYON GRAFIGINI OLUSTUR
# --------------------------------------------------

fig, ax = plt.subplots(figsize=(9, 7))

ax.plot(
    tahmin_ortalama,
    gercek_oran,
    marker="o",
    linewidth=2,
    label="Random Forest"
)

ax.plot(
    [0, 1],
    [0, 1],
    linestyle="--",
    label="Mukemmel kalibrasyon"
)

ax.set_title("Random Forest - Olasilik Kalibrasyonu")
ax.set_xlabel("Ortalama Tahmin Olasiligi")
ax.set_ylabel("Gercek Kazanma Orani")

ax.set_xlim(0, 1)
ax.set_ylim(0, 1)

ax.grid(alpha=0.3)
ax.legend()

plt.tight_layout()

plt.savefig(
    GRAFIK_DIZINI / "olasilik_kalibrasyon_grafigi.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# --------------------------------------------------
# 8. KALIBRASYON TABLOSUNU KAYDET
# --------------------------------------------------

kalibrasyon_tablo.to_csv(
    METRIK_DIZINI / "olasilik_kalibrasyon_sonuclari.csv",
    index=False,
    encoding="utf-8-sig"
)


# --------------------------------------------------
# 9. SONUCLARI YAZDIR
# --------------------------------------------------

print("\nKaydedilen dosyalar:")
print(
    GRAFIK_DIZINI / "olasilik_kalibrasyon_grafigi.png"
)
print(
    METRIK_DIZINI / "olasilik_kalibrasyon_sonuclari.csv"
)

print("\nOLASILIK KALIBRASYON ANALIZI TAMAMLANDI.")
