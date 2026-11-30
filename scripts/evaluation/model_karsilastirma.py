
import pandas as pd


# --------------------------------------------------
# 1. MEVCUT MODEL SONUCLARINI OKU
# --------------------------------------------------

print("\nMODEL KARSILASTIRMA ANALIZI")
print("=" * 70)

extra = pd.read_csv(
    "reports/extra_trees_sonuclari.csv"
)

yeni_orman = pd.read_csv(
    "reports/yeni_random_forest_sonuclari.csv"
)


# --------------------------------------------------
# 2. ONCEKI MODEL SONUCLARINI EKLE
# --------------------------------------------------

# Bu degerler onceki 5 katli GroupKFold
# analizlerinde elde ettigimiz ortalamalardir.

lojistik = {
    "model": "Logistic Regression - 14 ozellik",
    "accuracy": 0.5667,
    "accuracy_std": 0.0095,
    "f1": 0.6122,
    "f1_std": 0.0093,
    "roc_auc": 0.5953,
    "roc_auc_std": 0.0135
}

orman = {
    "model": "Random Forest - 14 ozellik",
    "accuracy": 0.5785,
    "accuracy_std": 0.0062,
    "f1": 0.6212,
    "f1_std": 0.0051,
    "roc_auc": 0.6140,
    "roc_auc_std": 0.0069
}


# --------------------------------------------------
# 3. YENI MODEL SONUCLARINI OZETLE
# --------------------------------------------------

def model_ozeti(veri, model_adi):

    return {
        "model": model_adi,
        "accuracy": veri["accuracy"].mean(),
        "accuracy_std": veri["accuracy"].std(ddof=0),
        "f1": veri["f1"].mean(),
        "f1_std": veri["f1"].std(ddof=0),
        "roc_auc": veri["roc_auc"].mean(),
        "roc_auc_std": veri["roc_auc"].std(ddof=0)
    }


yeni_orman_ozeti = model_ozeti(
    yeni_orman,
    "Random Forest - 23 ozellik"
)

extra_ozeti = model_ozeti(
    extra,
    "Extra Trees - 14 ozellik"
)


# --------------------------------------------------
# 4. KARSILASTIRMA TABLOSU
# --------------------------------------------------

modeller = [
    lojistik,
    orman,
    yeni_orman_ozeti,
    extra_ozeti
]

karsilastirma = pd.DataFrame(modeller)

karsilastirma = karsilastirma.sort_values(
    by="roc_auc",
    ascending=False
).reset_index(drop=True)


# --------------------------------------------------
# 5. SONUCLARI GOSTER
# --------------------------------------------------

print("\nMODEL PERFORMANS KARSILASTIRMASI")
print("=" * 100)

print(
    karsilastirma.to_string(
        index=False,
        formatters={
            kolon: "{:.4f}".format
            for kolon in karsilastirma.select_dtypes(
                include="number"
            ).columns
        }
    )
)


# --------------------------------------------------
# 6. SONUCLARI KAYDET
# --------------------------------------------------

karsilastirma.to_csv(
    "reports/model_karsilastirma.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nSonuc kaydedildi:")
print("reports/model_karsilastirma.csv")

print("\nMODEL KARSILASTIRMA TAMAMLANDI.")
