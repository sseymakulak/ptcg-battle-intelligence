
import joblib
import duckdb
import pandas as pd

from pathlib import Path
from sklearn.metrics import confusion_matrix, classification_report


# --------------------------------------------------
# 1. DOSYA YOLLARI
# --------------------------------------------------

PROJE_DIZINI = Path(__file__).resolve().parents[2]

MODEL_YOLU = (
    PROJE_DIZINI
    / "models"
    / "trained"
    / "random_forest_14_ozellik.joblib"
)

BILGI_YOLU = (
    PROJE_DIZINI
    / "models"
    / "trained"
    / "random_forest_14_ozellik_bilgileri.json"
)

TEST_YOLU = (
    PROJE_DIZINI
    / "data"
    / "processed"
    / "test_verisi.parquet"
)

CIKTI_DIZINI = PROJE_DIZINI / "reports" / "metrics"
CIKTI_DIZINI.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. MODELI VE OZELLIKLERI YUKLE
# --------------------------------------------------

print("\nTAHMIN HATA ANALIZI")
print("=" * 60)

model = joblib.load(MODEL_YOLU)

import json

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
# 4. TAHMINLERI URET
# --------------------------------------------------

tahminler = model.predict(x_test)
tahmin_olasiliklari = model.predict_proba(x_test)[:, 1]

analiz_verisi = test_verisi[
    ["karsilasma_id", "hedef"]
].copy()

analiz_verisi["tahmin"] = tahminler
analiz_verisi["kazanma_olasiligi"] = tahmin_olasiliklari


# --------------------------------------------------
# 5. TAHMIN SONUCLARINI SINIFLANDIR
# --------------------------------------------------

analiz_verisi["tahmin_durumu"] = "Dogru"

analiz_verisi.loc[
    (analiz_verisi["hedef"] == 0) &
    (analiz_verisi["tahmin"] == 1),
    "tahmin_durumu"
] = "False Positive"

analiz_verisi.loc[
    (analiz_verisi["hedef"] == 1) &
    (analiz_verisi["tahmin"] == 0),
    "tahmin_durumu"
] = "False Negative"


# --------------------------------------------------
# 6. TAHMIN DURUMU DAGILIMI
# --------------------------------------------------

print("\nTAHMIN DURUMU DAGILIMI")
print("=" * 60)

durum_dagilimi = (
    analiz_verisi["tahmin_durumu"]
    .value_counts()
)

print(durum_dagilimi)


# --------------------------------------------------
# 7. CONFUSION MATRIX
# --------------------------------------------------

matris = confusion_matrix(
    y_test,
    tahminler,
    labels=[0, 1]
)

print("\nCONFUSION MATRIX")
print("=" * 60)

print(matris)

print("\nSiniflandirma raporu:")
print(
    classification_report(
        y_test,
        tahminler,
        target_names=["Kayip (0)", "Kazanma (1)"],
        zero_division=0
    )
)


# --------------------------------------------------
# 8. OLASILIK DAGILIMI
# --------------------------------------------------

print("\nKAZANMA OLASILIGI OZETI")
print("=" * 60)

print(
    analiz_verisi["kazanma_olasiligi"].describe()
)


# --------------------------------------------------
# 9. HATALI TAHMINLERI KAYDET
# --------------------------------------------------

hatali_tahminler = analiz_verisi[
    analiz_verisi["tahmin_durumu"] != "Dogru"
].copy()

hatali_tahminler.to_csv(
    CIKTI_DIZINI / "hatali_tahminler.csv",
    index=False,
    encoding="utf-8-sig"
)


# --------------------------------------------------
# 10. TUM TAHMINLERI KAYDET
# --------------------------------------------------

analiz_verisi.to_csv(
    CIKTI_DIZINI / "tum_tahmin_sonuclari.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nKaydedilen dosyalar:")
print(CIKTI_DIZINI / "hatali_tahminler.csv")
print(CIKTI_DIZINI / "tum_tahmin_sonuclari.csv")

print("\nTAHMIN HATA ANALIZI TAMAMLANDI.")
