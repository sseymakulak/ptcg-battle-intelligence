
import duckdb
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.model_selection import GroupKFold
from sklearn.metrics import roc_auc_score


# --------------------------------------------------
# 1. VERIYI OKU
# --------------------------------------------------

print("\nPERMUTATION IMPORTANCE ANALIZI")
print("=" * 60)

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

hedef_kolon = "hedef"
grup_kolon = "karsilasma_id"

ozellik_kolonlari = [
    kolon
    for kolon in egitim_verisi.columns
    if kolon not in [hedef_kolon, grup_kolon]
]

x_egitim = egitim_verisi[ozellik_kolonlari]
y_egitim = egitim_verisi[hedef_kolon]
gruplar = egitim_verisi[grup_kolon]

x_test = test_verisi[ozellik_kolonlari]
y_test = test_verisi[hedef_kolon]

# Her karsilasma esit agirlikta temsil edilsin.
egitim_grup_sayilari = egitim_verisi.groupby(grup_kolon)[grup_kolon].transform("count")
egitim_agirliklari = 1 / egitim_grup_sayilari

test_grup_sayilari = test_verisi.groupby(grup_kolon)[grup_kolon].transform("count")
test_agirliklari = 1 / test_grup_sayilari

print(f"Egitim gozlem sayisi: {len(egitim_verisi)}")
print(f"Test gozlem sayisi: {len(test_verisi)}")
print(f"Model ozellik sayisi: {len(ozellik_kolonlari)}")


# --------------------------------------------------
# 2. RANDOM FOREST MODELINI EGIT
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

print("\nRandom Forest modeli egitildi.")


# --------------------------------------------------
# 3. GERCEK TEST PERFORMANSINI HESAPLA
# --------------------------------------------------

test_tahmin_olasiliklari = model.predict_proba(x_test)[:, 1]

temel_auc = roc_auc_score(
    y_test,
    test_tahmin_olasiliklari,
    sample_weight=test_agirliklari
)

print(f"Temel test ROC-AUC: {temel_auc:.4f}")


# --------------------------------------------------
# 4. PERMUTATION IMPORTANCE HESAPLA
# --------------------------------------------------

print("\nPermutation analizi basliyor...")

sonuc = permutation_importance(
    model,
    x_test,
    y_test,
    scoring="roc_auc",
    n_repeats=10,
    random_state=42,
    n_jobs=-1,
    sample_weight=test_agirliklari
)

onem_tablosu = pd.DataFrame({
    "ozellik": ozellik_kolonlari,
    "ortalama_onem": sonuc.importances_mean,
    "standart_sapma": sonuc.importances_std
})

onem_tablosu = onem_tablosu.sort_values(
    by="ortalama_onem",
    ascending=False
).reset_index(drop=True)


# --------------------------------------------------
# 5. SONUCLARI GOSTER
# --------------------------------------------------

print("\nPERMUTATION IMPORTANCE SIRALAMASI")
print("=" * 60)

print(
    onem_tablosu.to_string(
        index=False,
        formatters={
            "ortalama_onem": "{:.6f}".format,
            "standart_sapma": "{:.6f}".format
        }
    )
)


# --------------------------------------------------
# 6. SONUCLARI KAYDET
# --------------------------------------------------

cikti_yolu = "reports/permutation_onemleri.csv"

onem_tablosu.to_csv(
    cikti_yolu,
    index=False,
    encoding="utf-8-sig"
)

print(f"\nSonuclar kaydedildi: {cikti_yolu}")
print("\nPERMUTATION IMPORTANCE ANALIZI TAMAMLANDI.")
