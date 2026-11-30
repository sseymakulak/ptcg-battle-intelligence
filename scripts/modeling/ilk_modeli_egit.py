
import duckdb
import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report,
    confusion_matrix
)

egitim_yolu = "data/processed/egitim_verisi.parquet"
test_yolu = "data/processed/test_verisi.parquet"

baglanti = duckdb.connect(
    "data/processed/ptcg_analiz.duckdb"
)

print("\nILK MAKINE OGRENMESI MODELI")
print("=" * 60)

# Egitim ve test verilerini DuckDB ile oku
egitim = baglanti.execute(f"""
    SELECT *
    FROM read_parquet('{egitim_yolu}')
""").fetchdf()

test = baglanti.execute(f"""
    SELECT *
    FROM read_parquet('{test_yolu}')
""").fetchdf()

baglanti.close()

# Modelde kullanilacak ozellikler
ozellikler = [
    "round",
    "turn",
    "kendi_el_sayisi",
    "rakip_el_sayisi",
    "kendi_deste_sayisi",
    "rakip_deste_sayisi",
    "kendi_aktif_sayisi",
    "rakip_aktif_sayisi",
    "kendi_yedek_sayisi",
    "rakip_yedek_sayisi",
    "kendi_zehirli",
    "rakip_zehirli",
    "kendi_uyuyor",
    "rakip_uyuyor"
]

# Girdi ve hedef degiskenlerini ayir
X_egitim = egitim[ozellikler]
y_egitim = egitim["hedef"]

X_test = test[ozellikler]
y_test = test["hedef"]

# Her karsilasmaya esit toplam agirlik ver
egitim_agirliklari = (
    1 / egitim.groupby("karsilasma_id")["karsilasma_id"].transform("size")
)

test_agirliklari = (
    1 / test.groupby("karsilasma_id")["karsilasma_id"].transform("size")
)

print("Egitim gozlemi:", len(X_egitim))
print("Test gozlemi:", len(X_test))
print("Kullanilan ozellik:", len(ozellikler))

# Basit referans modeli
referans_model = DummyClassifier(strategy="most_frequent")
referans_model.fit(X_egitim, y_egitim)

referans_tahmin = referans_model.predict(X_test)

# Logistic Regression modeli
model = Pipeline([
    ("olcekleme", StandardScaler()),
    ("siniflandirici", LogisticRegression(max_iter=1000))
])

model.fit(
    X_egitim,
    y_egitim,
    siniflandirici__sample_weight=egitim_agirliklari
)

# Test tahminleri
tahmin = model.predict(X_test)
tahmin_olasilik = model.predict_proba(X_test)[:, 1]

# Performans metrikleri
print("\nREFERANS MODEL SONUCLARI")
print("=" * 60)

print(
    "Accuracy:",
    round(
        accuracy_score(
            y_test,
            referans_tahmin,
            sample_weight=test_agirliklari
        ),
        4
    )
)

print("\nLOGISTIC REGRESSION SONUCLARI")
print("=" * 60)

print(
    "Accuracy:",
    round(
        accuracy_score(
            y_test,
            tahmin,
            sample_weight=test_agirliklari
        ),
        4
    )
)

print(
    "Precision:",
    round(
        precision_score(
            y_test,
            tahmin,
            sample_weight=test_agirliklari
        ),
        4
    )
)

print(
    "Recall:",
    round(
        recall_score(
            y_test,
            tahmin,
            sample_weight=test_agirliklari
        ),
        4
    )
)

print(
    "F1 Score:",
    round(
        f1_score(
            y_test,
            tahmin,
            sample_weight=test_agirliklari
        ),
        4
    )
)

print(
    "ROC-AUC:",
    round(
        roc_auc_score(
            y_test,
            tahmin_olasilik,
            sample_weight=test_agirliklari
        ),
        4
    )
)

print("\nSINIFLANDIRMA RAPORU")
print(
    classification_report(
        y_test,
        tahmin,
        sample_weight=test_agirliklari,
        zero_division=0
    )
)

print("\nKARISIKLIK MATRISI")

matris = confusion_matrix(
    y_test,
    tahmin,
    sample_weight=test_agirliklari
)

print(matris)

print("\nMODEL EGITIMI TAMAMLANDI.")
