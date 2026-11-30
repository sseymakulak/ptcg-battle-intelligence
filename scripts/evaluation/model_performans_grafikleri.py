
import duckdb
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    roc_curve,
    roc_auc_score,
    precision_recall_curve,
    average_precision_score
)


# --------------------------------------------------
# 1. VERILERI OKU
# --------------------------------------------------

print("\nMODEL PERFORMANS GRAFIKLERI")
print("=" * 65)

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

karsilastirma = pd.read_csv(
    "reports/model_karsilastirma.csv"
)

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


# --------------------------------------------------
# 2. KARSILASMA AGIRLIKLARI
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
# 3. RANDOM FOREST MODELINI EGIT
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

tahmin_olasiliklari = model.predict_proba(x_test)[:, 1]

print("\nModel egitimi tamamlandi.")


# --------------------------------------------------
# 4. ROC EGRISI
# --------------------------------------------------

fpr, tpr, esikler = roc_curve(
    y_test,
    tahmin_olasiliklari,
    sample_weight=test_agirliklari
)

roc_auc = roc_auc_score(
    y_test,
    tahmin_olasiliklari,
    sample_weight=test_agirliklari
)

plt.figure(figsize=(8, 6))

plt.plot(
    fpr,
    tpr,
    label=f"Random Forest (AUC = {roc_auc:.4f})"
)

plt.plot(
    [0, 1],
    [0, 1],
    linestyle="--",
    label="Rastgele siniflandirici"
)

plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("ROC Curve - Nihai Test Verisi")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "reports/roc_egrisi.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("ROC grafigi kaydedildi.")


# --------------------------------------------------
# 5. PRECISION-RECALL EGRISI
# --------------------------------------------------

precision, recall, esikler = precision_recall_curve(
    y_test,
    tahmin_olasiliklari,
    sample_weight=test_agirliklari
)

ortalama_precision = average_precision_score(
    y_test,
    tahmin_olasiliklari,
    sample_weight=test_agirliklari
)

plt.figure(figsize=(8, 6))

plt.plot(
    recall,
    precision,
    label=f"Random Forest (AP = {ortalama_precision:.4f})"
)

plt.xlabel("Recall")
plt.ylabel("Precision")
plt.title("Precision-Recall Curve - Nihai Test Verisi")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "reports/precision_recall_egrisi.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Precision-Recall grafigi kaydedildi.")


# --------------------------------------------------
# 6. MODEL KARSILASTIRMA GRAFIGI
# --------------------------------------------------

metrikler = [
    "accuracy",
    "f1",
    "roc_auc"
]

grafik_verisi = karsilastirma.set_index("model")[metrikler]

ax = grafik_verisi.plot(
    kind="bar",
    figsize=(12, 7),
    width=0.75
)

ax.set_title("Makine Ogrenmesi Model Karsilastirmasi")
ax.set_xlabel("Model")
ax.set_ylabel("Performans Degeri")
ax.set_ylim(0, 1)
ax.legend(
    ["Accuracy", "F1 Score", "ROC-AUC"],
    loc="lower right"
)

plt.xticks(rotation=20, ha="right")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "reports/model_karsilastirma_grafigi.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Model karsilastirma grafigi kaydedildi.")


# --------------------------------------------------
# 7. SONUCLARI YAZDIR
# --------------------------------------------------

print("\nGRAFIK PERFORMANS BILGILERI")
print("=" * 65)

print(f"ROC-AUC: {roc_auc:.4f}")
print(f"Average Precision: {ortalama_precision:.4f}")

print("\nOlusturulan dosyalar:")
print("reports/roc_egrisi.png")
print("reports/precision_recall_egrisi.png")
print("reports/model_karsilastirma_grafigi.png")

print("\nMODEL PERFORMANS GRAFIKLERI TAMAMLANDI.")
