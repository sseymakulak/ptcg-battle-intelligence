
import duckdb
import pandas as pd

from sklearn.model_selection import GroupKFold
from sklearn.ensemble import RandomForestClassifier

egitim_yolu = "data/processed/egitim_verisi.parquet"
cikti_yolu = "reports/ozellik_onemleri.csv"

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

onem_listesi = []

print("\nRANDOM FOREST OZELLIK ONEMI ANALIZI")
print("=" * 60)

for kat, (egitim_indeksi, dogrulama_indeksi) in enumerate(
    capraz_dogrulama.split(X, y, groups=gruplar),
    start=1
):

    X_egitim = X.iloc[egitim_indeksi]
    y_egitim = y.iloc[egitim_indeksi]

    gruplar_egitim = gruplar.iloc[egitim_indeksi]

    egitim_agirliklari = (
        1 / gruplar_egitim.groupby(
            gruplar_egitim
        ).transform("size")
    )

    model = RandomForestClassifier(
        n_estimators=150,
        max_depth=12,
        min_samples_leaf=30,
        max_features="sqrt",
        random_state=42,
        n_jobs=-1
    )

    model.fit(
        X_egitim,
        y_egitim,
        sample_weight=egitim_agirliklari
    )

    for ozellik, onem in zip(
        ozellikler,
        model.feature_importances_
    ):
        onem_listesi.append({
            "kat": kat,
            "ozellik": ozellik,
            "onem": onem
        })

    print(f"{kat}. kat tamamlandi.")

# Katlarin ozellik onemlerini birlestir
onem_tablo = pd.DataFrame(onem_listesi)

ozet = (
    onem_tablo
    .groupby("ozellik")["onem"]
    .agg(["mean", "std"])
    .reset_index()
)

ozet = ozet.sort_values(
    "mean",
    ascending=False
)

ozet = ozet.rename(columns={
    "mean": "ortalama_onem",
    "std": "standart_sapma"
})

print("\nOZELLIK ONEM SIRALAMASI")
print("=" * 60)

print(ozet.to_string(index=False))

# Sonuclari CSV olarak kaydet
ozet.to_csv(
    cikti_yolu,
    index=False,
    encoding="utf-8-sig"
)

print("\nSONUCLAR KAYDEDILDI:")
print(cikti_yolu)

print("\nOZELLIK ONEMI ANALIZI TAMAMLANDI.")
