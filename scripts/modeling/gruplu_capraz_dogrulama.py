"""
Tek bir eğitim-test ayrımıyla elde ettiğimiz sonuç yeterli değil. 
Modelin farklı karşılaşma gruplarında benzer performans gösterip göstermediğini incelemeliyiz.
Bunun için 5 katlı GroupKFold çapraz doğrulama kullanacağız

"""

import duckdb
import pandas as pd

from sklearn.model_selection import GroupKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    f1_score,
    roc_auc_score
)

egitim_yolu = "data/processed/egitim_verisi.parquet"

baglanti = duckdb.connect(
    "data/processed/ptcg_analiz.duckdb"
)

egitim = baglanti.execute(f"""
    SELECT *
    FROM read_parquet('{egitim_yolu}')
""").fetchdf()

baglanti.close()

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

X = egitim[ozellikler]
y = egitim["hedef"]
gruplar = egitim["karsilasma_id"]

capraz_dogrulama = GroupKFold(n_splits=5)

sonuclar = []

print("\n5 KATLI GRUPLU CAPRAZ DOGRULAMA")
print("=" * 60)

for kat, (egitim_indeksi, dogrulama_indeksi) in enumerate(
    capraz_dogrulama.split(X, y, groups=gruplar),
    start=1
):

    X_egitim = X.iloc[egitim_indeksi]
    y_egitim = y.iloc[egitim_indeksi]

    X_dogrulama = X.iloc[dogrulama_indeksi]
    y_dogrulama = y.iloc[dogrulama_indeksi]

    gruplar_egitim = gruplar.iloc[egitim_indeksi]
    gruplar_dogrulama = gruplar.iloc[dogrulama_indeksi]

    # Her karsilasmaya esit agirlik ver
    egitim_agirliklari = (
        1 / gruplar_egitim.groupby(gruplar_egitim).transform("size")
    )

    dogrulama_agirliklari = (
        1 / gruplar_dogrulama.groupby(
            gruplar_dogrulama
        ).transform("size")
    )

    model = Pipeline([
        ("olcekleme", StandardScaler()),
        ("siniflandirici", LogisticRegression(max_iter=1000))
    ])

    model.fit(
        X_egitim,
        y_egitim,
        siniflandirici__sample_weight=egitim_agirliklari
    )

    tahmin = model.predict(X_dogrulama)
    olasilik = model.predict_proba(X_dogrulama)[:, 1]

    accuracy = accuracy_score(
        y_dogrulama,
        tahmin,
        sample_weight=dogrulama_agirliklari
    )

    f1 = f1_score(
        y_dogrulama,
        tahmin,
        sample_weight=dogrulama_agirliklari
    )

    auc = roc_auc_score(
        y_dogrulama,
        olasilik,
        sample_weight=dogrulama_agirliklari
    )

    egitim_karsilasma = gruplar_egitim.nunique()
    dogrulama_karsilasma = gruplar_dogrulama.nunique()

    sonuclar.append({
        "kat": kat,
        "egitim_karsilasma": egitim_karsilasma,
        "dogrulama_karsilasma": dogrulama_karsilasma,
        "accuracy": accuracy,
        "f1": f1,
        "roc_auc": auc
    })

    print(f"\n{kat}. KAT")
    print("Egitim karsilasmalari:", egitim_karsilasma)
    print("Dogrulama karsilasmalari:", dogrulama_karsilasma)
    print("Accuracy:", round(accuracy, 4))
    print("F1:", round(f1, 4))
    print("ROC-AUC:", round(auc, 4))

# Sonuclari tabloya donustur
sonuc_tablo = pd.DataFrame(sonuclar)

print("\nGENEL CAPRAZ DOGRULAMA SONUCLARI")
print("=" * 60)

for metrik in ["accuracy", "f1", "roc_auc"]:
    print(
        f"{metrik.upper()} ortalama:",
        round(sonuc_tablo[metrik].mean(), 4)
    )

    print(
        f"{metrik.upper()} standart sapma:",
        round(sonuc_tablo[metrik].std(), 4)
    )

print("\nCAPRAZ DOGRULAMA TAMAMLANDI.")
