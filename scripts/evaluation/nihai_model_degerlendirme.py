
import json
import joblib
import duckdb
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from datetime import datetime

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report,
    ConfusionMatrixDisplay
)


# --------------------------------------------------
# 1. PROJE YOLLARINI TANIMLA
# --------------------------------------------------

PROJE_DIZINI = Path(__file__).resolve().parents[2]

EGITIM_YOLU = PROJE_DIZINI / "data" / "processed" / "egitim_verisi.parquet"
TEST_YOLU = PROJE_DIZINI / "data" / "processed" / "test_verisi.parquet"

MODEL_DIZINI = PROJE_DIZINI / "models" / "trained"
METRIK_DIZINI = PROJE_DIZINI / "reports" / "metrics"
GRAFIK_DIZINI = PROJE_DIZINI / "reports" / "figures"

MODEL_DIZINI.mkdir(parents=True, exist_ok=True)
METRIK_DIZINI.mkdir(parents=True, exist_ok=True)
GRAFIK_DIZINI.mkdir(parents=True, exist_ok=True)

MODEL_YOLU = MODEL_DIZINI / "random_forest_14_ozellik.joblib"
BILGI_YOLU = MODEL_DIZINI / "random_forest_14_ozellik_bilgileri.json"


# --------------------------------------------------
# 2. VERIYI OKU
# --------------------------------------------------

print("\nNIHAI RANDOM FOREST MODEL DEGERLENDIRMESI")
print("=" * 65)

baglanti = duckdb.connect()

egitim_verisi = baglanti.execute(
    "SELECT * FROM read_parquet(?)",
    [str(EGITIM_YOLU)]
).df()

test_verisi = baglanti.execute(
    "SELECT * FROM read_parquet(?)",
    [str(TEST_YOLU)]
).df()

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

x_test = test_verisi[ozellik_kolonlari]
y_test = test_verisi[hedef_kolon]

print(f"Egitim gozlem sayisi: {len(x_egitim)}")
print(f"Test gozlem sayisi: {len(x_test)}")
print(f"Ozellik sayisi: {len(ozellik_kolonlari)}")


# --------------------------------------------------
# 3. KARSILASMA AGIRLIKLARINI HESAPLA
# --------------------------------------------------

egitim_grup_sayilari = (
    egitim_verisi.groupby(grup_kolon)[grup_kolon]
    .transform("count")
)

egitim_agirliklari = 1 / egitim_grup_sayilari

test_grup_sayilari = (
    test_verisi.groupby(grup_kolon)[grup_kolon]
    .transform("count")
)

test_agirliklari = 1 / test_grup_sayilari


# --------------------------------------------------
# 4. RANDOM FOREST MODELINI EGIT
# --------------------------------------------------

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

print("\nModel egitimi tamamlandi.")


# --------------------------------------------------
# 5. TEST TAHMINLERI
# --------------------------------------------------

tahminler = model.predict(x_test)
tahmin_olasiliklari = model.predict_proba(x_test)[:, 1]


# --------------------------------------------------
# 6. PERFORMANS METRIKLERI
# --------------------------------------------------

accuracy = accuracy_score(
    y_test,
    tahminler,
    sample_weight=test_agirliklari
)

precision = precision_score(
    y_test,
    tahminler,
    sample_weight=test_agirliklari,
    zero_division=0
)

recall = recall_score(
    y_test,
    tahminler,
    sample_weight=test_agirliklari,
    zero_division=0
)

f1 = f1_score(
    y_test,
    tahminler,
    sample_weight=test_agirliklari,
    zero_division=0
)

roc_auc = roc_auc_score(
    y_test,
    tahmin_olasiliklari,
    sample_weight=test_agirliklari
)


# --------------------------------------------------
# 7. SONUCLARI YAZDIR
# --------------------------------------------------

print("\nNIHAI TEST SONUCLARI")
print("=" * 65)

print(f"Accuracy:  {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall:    {recall:.4f}")
print(f"F1 Score:  {f1:.4f}")
print(f"ROC-AUC:   {roc_auc:.4f}")


# --------------------------------------------------
# 8. SINIFLANDIRMA RAPORU
# --------------------------------------------------

print("\nSINIFLANDIRMA RAPORU")
print("=" * 65)

print(
    classification_report(
        y_test,
        tahminler,
        sample_weight=test_agirliklari,
        target_names=["Kayip (0)", "Kazanma (1)"],
        zero_division=0
    )
)


# --------------------------------------------------
# 9. CONFUSION MATRIX
# --------------------------------------------------

matris = confusion_matrix(
    y_test,
    tahminler,
    labels=[0, 1],
    sample_weight=test_agirliklari
)

goruntuleyici = ConfusionMatrixDisplay(
    confusion_matrix=matris,
    display_labels=["Kayip (0)", "Kazanma (1)"]
)

fig, ax = plt.subplots(figsize=(8, 6))

goruntuleyici.plot(
    ax=ax,
    cmap="Blues",
    values_format=".1f"
)

plt.title("Random Forest - Nihai Test Confusion Matrix")
plt.tight_layout()

plt.savefig(
    GRAFIK_DIZINI / "nihai_confusion_matrix.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# --------------------------------------------------
# 10. METRIKLERI KAYDET
# --------------------------------------------------

sonuclar = pd.DataFrame([{
    "model": "Random Forest - 14 ozellik",
    "accuracy": accuracy,
    "precision": precision,
    "recall": recall,
    "f1": f1,
    "roc_auc": roc_auc
}])

sonuclar.to_csv(
    METRIK_DIZINI / "nihai_test_sonuclari.csv",
    index=False,
    encoding="utf-8-sig"
)


# --------------------------------------------------
# 11. EGITILMIS MODELI KAYDET
# --------------------------------------------------

joblib.dump(model, MODEL_YOLU)

print("\nModel dosyasi kaydedildi:")
print(MODEL_YOLU)


# --------------------------------------------------
# 12. MODEL BILGILERINI KAYDET
# --------------------------------------------------

model_bilgileri = {
    "model_adi": "Random Forest",
    "model_surumu": "1.0",
    "ozellik_sayisi": len(ozellik_kolonlari),
    "ozellikler": ozellik_kolonlari,
    "hedef_kolon": hedef_kolon,
    "hedef_aciklamasi": {
        "0": "Kayip",
        "1": "Kazanma"
    },
    "egitim_gozlem_sayisi": len(x_egitim),
    "test_gozlem_sayisi": len(x_test),
    "egitim_karsilasma_sayisi": int(
        egitim_verisi[grup_kolon].nunique()
    ),
    "test_karsilasma_sayisi": int(
        test_verisi[grup_kolon].nunique()
    ),
    "model_parametreleri": model.get_params(),
    "performans": {
        "accuracy": float(accuracy),
        "precision": float(precision),
        "recall": float(recall),
        "f1": float(f1),
        "roc_auc": float(roc_auc)
    },
    "egitim_tarihi": datetime.now().isoformat(timespec="seconds")
}

with open(BILGI_YOLU, "w", encoding="utf-8") as dosya:
    json.dump(
        model_bilgileri,
        dosya,
        ensure_ascii=False,
        indent=4
    )

print("\nModel bilgileri kaydedildi:")
print(BILGI_YOLU)


# --------------------------------------------------
# 13. TAMAMLANDI
# --------------------------------------------------

print("\nDosyalar kaydedildi:")
print(MODEL_YOLU)
print(BILGI_YOLU)
print(METRIK_DIZINI / "nihai_test_sonuclari.csv")
print(GRAFIK_DIZINI / "nihai_confusion_matrix.png")

print("\nNIHAI MODEL DEGERLENDIRMESI TAMAMLANDI.")
