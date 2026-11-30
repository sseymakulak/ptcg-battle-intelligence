
import joblib
import duckdb
import pandas as pd

from pathlib import Path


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


# --------------------------------------------------
# 2. MODELI YUKLE
# --------------------------------------------------

print("\nKAYDEDILMIS MODEL YUKLEME TESTI")
print("=" * 55)

model = joblib.load(MODEL_YOLU)

print("Model basariyla yuklendi.")
print("Model turu:", type(model).__name__)


# --------------------------------------------------
# 3. MODEL BILGILERINI YUKLE
# --------------------------------------------------

import json

with open(BILGI_YOLU, "r", encoding="utf-8") as dosya:
    model_bilgileri = json.load(dosya)

ozellik_kolonlari = model_bilgileri["ozellikler"]

print("Ozellik sayisi:", len(ozellik_kolonlari))


# --------------------------------------------------
# 4. TEST VERISINI OKU
# --------------------------------------------------

baglanti = duckdb.connect()

test_verisi = baglanti.execute(
    "SELECT * FROM read_parquet(?)",
    [str(TEST_YOLU)]
).df()

baglanti.close()

x_test = test_verisi[ozellik_kolonlari]


# --------------------------------------------------
# 5. TAHMIN URET
# --------------------------------------------------

tahminler = model.predict(x_test)
tahmin_olasiliklari = model.predict_proba(x_test)[:, 1]

print("\nTAHMIN TESTI")
print("=" * 55)

print("Toplam tahmin:", len(tahminler))
print("Ilk 10 tahmin:", tahminler[:10])
print("Ilk 10 kazanma olasiligi:")
print(tahmin_olasiliklari[:10])


# --------------------------------------------------
# 6. SONUC KONTROLU
# --------------------------------------------------

assert len(tahminler) == len(test_verisi)
assert len(tahmin_olasiliklari) == len(test_verisi)
assert set(tahminler).issubset({0, 1})

print("\nTum kontroller basarili.")
print("Kaydedilmis model tahmin uretebiliyor.")
