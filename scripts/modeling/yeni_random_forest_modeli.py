
import duckdb
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GroupKFold
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)


# --------------------------------------------------
# 1. VERIYI OKU
# --------------------------------------------------

print("\nYENI RANDOM FOREST MODEL ANALIZI")
print("=" * 60)

baglanti = duckdb.connect()

veri = baglanti.execute("""
    SELECT *
    FROM 'data/processed/yeni_egitim_verisi.parquet'
""").df()

baglanti.close()

hedef_kolon = "hedef"
grup_kolon = "karsilasma_id"

ozellik_kolonlari = [
    kolon
    for kolon in veri.columns
    if kolon not in [hedef_kolon, grup_kolon]
]

x = veri[ozellik_kolonlari]
y = veri[hedef_kolon]
gruplar = veri[grup_kolon]

print(f"Egitim gozlem sayisi: {len(veri)}")
print(f"Karsilasma sayisi: {gruplar.nunique()}")
print(f"Ozellik sayisi: {len(ozellik_kolonlari)}")


# --------------------------------------------------
# 2. GRUPLU CAPRAZ DOGRULAMA
# --------------------------------------------------

capraz_dogrulama = GroupKFold(n_splits=5)

sonuclar = []

for kat, (egitim_indeksleri, dogrulama_indeksleri) in enumerate(
    capraz_dogrulama.split(x, y, gruplar),
    start=1
):

    x_egitim = x.iloc[egitim_indeksleri]
    y_egitim = y.iloc[egitim_indeksleri]

    x_dogrulama = x.iloc[dogrulama_indeksleri]
    y_dogrulama = y.iloc[dogrulama_indeksleri]

    egitim_gruplari = gruplar.iloc[egitim_indeksleri]
    dogrulama_gruplari = gruplar.iloc[dogrulama_indeksleri]

    # Her karsilasma esit toplam agirlikta temsil edilir.
    egitim_grup_sayilari = (
        egitim_gruplari.groupby(egitim_gruplari)
        .transform("count")
    )

    egitim_agirliklari = 1 / egitim_grup_sayilari

    dogrulama_grup_sayilari = (
        dogrulama_gruplari.groupby(dogrulama_gruplari)
        .transform("count")
    )

    dogrulama_agirliklari = 1 / dogrulama_grup_sayilari

    # Model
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

    # Tahminler
    tahminler = model.predict(x_dogrulama)
    tahmin_olasiliklari = model.predict_proba(x_dogrulama)[:, 1]

    # Performans metrikleri
    accuracy = accuracy_score(
        y_dogrulama,
        tahminler,
        sample_weight=dogrulama_agirliklari
    )

    precision = precision_score(
        y_dogrulama,
        tahminler,
        sample_weight=dogrulama_agirliklari,
        zero_division=0
    )

    recall = recall_score(
        y_dogrulama,
        tahminler,
        sample_weight=dogrulama_agirliklari,
        zero_division=0
    )

    f1 = f1_score(
        y_dogrulama,
        tahminler,
        sample_weight=dogrulama_agirliklari,
        zero_division=0
    )

    roc_auc = roc_auc_score(
        y_dogrulama,
        tahmin_olasiliklari,
        sample_weight=dogrulama_agirliklari
    )

    sonuclar.append({
        "kat": kat,
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "roc_auc": roc_auc
    })

    print(f"\n{kat}. KAT SONUCLARI")
    print("-" * 40)
    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1:        {f1:.4f}")
    print(f"ROC-AUC:   {roc_auc:.4f}")


# --------------------------------------------------
# 3. GENEL SONUCLAR
# --------------------------------------------------

sonuc_tablosu = pd.DataFrame(sonuclar)

metrikler = [
    "accuracy",
    "precision",
    "recall",
    "f1",
    "roc_auc"
]

print("\nGENEL CAPRAZ DOGRULAMA SONUCLARI")
print("=" * 60)

for metrik in metrikler:
    ortalama = sonuc_tablosu[metrik].mean()
    standart_sapma = sonuc_tablosu[metrik].std(ddof=0)

    print(
        f"{metrik.upper():10} "
        f"Ortalama: {ortalama:.4f} | "
        f"Std: {standart_sapma:.4f}"
    )


# --------------------------------------------------
# 4. SONUCLARI KAYDET
# --------------------------------------------------

sonuc_tablosu.to_csv(
    "reports/yeni_random_forest_sonuclari.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nSonuclar kaydedildi:")
print("reports/yeni_random_forest_sonuclari.csv")

print("\nYENI RANDOM FOREST ANALIZI TAMAMLANDI.")
