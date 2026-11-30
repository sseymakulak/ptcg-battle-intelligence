"""
Şimdi kalibrasyon analizini karşılaşma ağırlıklı hâle getireceğiz. Böylece her karşılaşmanın analize katkısı eşit olacak.

Önceki model eğitiminde kullandığımız ağırlıklandırma yaklaşımını burada da uygulayacağız:
\[
w_i = \frac{1}{\text{karşılaşmadaki gözlem sayısı}}
\]

Bir karşılaşmada 400 gözlem varsa her gözlem 1/400 ağırlık alacak. Böylece karşılaşmanın toplam ağırlığı 1 olacak.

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

print("\nKARSILASMA AGIRLIKLI KALIBRASYON ANALIZI")
print("=" * 65)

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
# 4. KARSILASMA AGIRLIKLARINI HESAPLA
# --------------------------------------------------

grup_kolon = "karsilasma_id"

grup_sayilari = (
    test_verisi.groupby(grup_kolon)[grup_kolon]
    .transform("count")
)

agirliklar = 1 / grup_sayilari

print("\nVERI BILGISI")
print("=" * 65)
print("Toplam gozlem:", len(test_verisi))
print("Toplam karsilasma:", test_verisi[grup_kolon].nunique())
print("Toplam agirlik:", agirliklar.sum())


# --------------------------------------------------
# 5. TAHMIN OLASILIKLARINI HESAPLA
# --------------------------------------------------

tahmin_olasiliklari = model.predict_proba(x_test)[:, 1]


# --------------------------------------------------
# 6. AGIRLIKLI BRIER SCORE
# --------------------------------------------------

brier_skoru = brier_score_loss(
    y_test,
    tahmin_olasiliklari,
    sample_weight=agirliklar
)

print("\nAGIRLIKLI BRIER SCORE")
print("=" * 65)
print(f"Brier Score: {brier_skoru:.5f}")


# --------------------------------------------------
# 7. AGIRLIKLI KALIBRASYON TABLOSU
# --------------------------------------------------

veri = pd.DataFrame({
    "gercek": y_test.to_numpy(),
    "tahmin": tahmin_olasiliklari,
    "agirlik": agirliklar.to_numpy(),
    "karsilasma_id": test_verisi[grup_kolon].to_numpy()
})

veri["olasilik_araligi"] = pd.cut(
    veri["tahmin"],
    bins=[
        0.0, 0.1, 0.2, 0.3, 0.4,
        0.5, 0.6, 0.7, 0.8, 0.9, 1.0
    ],
    include_lowest=True
)

kalibrasyon_tablo = (
    veri.groupby("olasilik_araligi", observed=True)
    .apply(
        lambda grup: pd.Series({
            "gozlem_sayisi": len(grup),
            "karsilasma_sayisi": grup["karsilasma_id"].nunique(),
            "ortalama_tahmin_olasiligi": (
                (grup["tahmin"] * grup["agirlik"]).sum()
                / grup["agirlik"].sum()
            ),
            "gercek_kazanma_orani": (
                (grup["gercek"] * grup["agirlik"]).sum()
                / grup["agirlik"].sum()
            ),
            "toplam_agirlik": grup["agirlik"].sum()
        })
    )
    .reset_index()
)

print("\nAGIRLIKLI KALIBRASYON TABLOSU")
print("=" * 65)
print(kalibrasyon_tablo.to_string(index=False))


# --------------------------------------------------
# 8. KALIBRASYON GRAFIGI
# --------------------------------------------------

fig, ax = plt.subplots(figsize=(9, 7))

gecerli = kalibrasyon_tablo.dropna(
    subset=[
        "ortalama_tahmin_olasiligi",
        "gercek_kazanma_orani"
    ]
)

ax.plot(
    gecerli["ortalama_tahmin_olasiligi"],
    gecerli["gercek_kazanma_orani"],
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

ax.set_title("Karsilasma Agirlikli Olasilik Kalibrasyonu")
ax.set_xlabel("Ortalama Tahmin Olasiligi")
ax.set_ylabel("Gercek Kazanma Orani")

ax.set_xlim(0, 1)
ax.set_ylim(0, 1)

ax.grid(alpha=0.3)
ax.legend()

plt.tight_layout()

plt.savefig(
    GRAFIK_DIZINI / "karsilasma_agirlikli_kalibrasyon.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# --------------------------------------------------
# 9. SONUCLARI KAYDET
# --------------------------------------------------

kalibrasyon_tablo.to_csv(
    METRIK_DIZINI / "karsilasma_agirlikli_kalibrasyon.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nKaydedilen dosyalar:")
print(
    GRAFIK_DIZINI / "karsilasma_agirlikli_kalibrasyon.png"
)
print(
    METRIK_DIZINI / "karsilasma_agirlikli_kalibrasyon.csv"
)

print("\nKARSILASMA AGIRLIKLI KALIBRASYON TAMAMLANDI.")
