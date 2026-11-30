
import json
import joblib
import duckdb
import pandas as pd

from pathlib import Path


# --------------------------------------------------
# 1. DOSYA YOLLARI
# --------------------------------------------------

PROJE_DIZINI = Path(__file__).resolve().parents[2]

MODEL_YOLU = (
    PROJE_DIZINI / "models" / "trained"
    / "random_forest_14_ozellik.joblib"
)

BILGI_YOLU = (
    PROJE_DIZINI / "models" / "trained"
    / "random_forest_14_ozellik_bilgileri.json"
)

TEST_YOLU = (
    PROJE_DIZINI / "data" / "processed"
    / "test_verisi.parquet"
)

CIKTI_DIZINI = PROJE_DIZINI / "reports" / "metrics"
CIKTI_DIZINI.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. MODELI VE OZELLIKLERI YUKLE
# --------------------------------------------------

print("\nKARSILASMA BAZLI HATA ANALIZI")
print("=" * 60)

model = joblib.load(MODEL_YOLU)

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

analiz_verisi["dogru_tahmin"] = (
    analiz_verisi["hedef"] == analiz_verisi["tahmin"]
)


# --------------------------------------------------
# 5. KARSILASMA BAZINDA OZET OLUSTUR
# --------------------------------------------------

karsilasma_ozeti = (
    analiz_verisi
    .groupby("karsilasma_id")
    .agg(
        gozlem_sayisi=("hedef", "count"),
        gercek_sinif=("hedef", "first"),
        dogru_tahmin_orani=("dogru_tahmin", "mean"),
        ortalama_kazanma_olasiligi=("kazanma_olasiligi", "mean"),
        minimum_kazanma_olasiligi=("kazanma_olasiligi", "min"),
        maksimum_kazanma_olasiligi=("kazanma_olasiligi", "max")
    )
    .reset_index()
)


# --------------------------------------------------
# 6. KARSILASMA TAHMIN DURUMUNU BELIRLE
# --------------------------------------------------

karsilasma_ozeti["karsilasma_tahmin_durumu"] = "Karisik"

karsilasma_ozeti.loc[
    karsilasma_ozeti["dogru_tahmin_orani"] == 1,
    "karsilasma_tahmin_durumu"
] = "Tum gozlemler dogru"

karsilasma_ozeti.loc[
    karsilasma_ozeti["dogru_tahmin_orani"] == 0,
    "karsilasma_tahmin_durumu"
] = "Tum gozlemler hatali"


# --------------------------------------------------
# 7. GENEL SONUCLARI YAZDIR
# --------------------------------------------------

print("\nKARSILASMA OZETI")
print("=" * 60)

print("Test karsilasma sayisi:", len(karsilasma_ozeti))

print("\nKarsilasma tahmin durumlari:")

print(
    karsilasma_ozeti["karsilasma_tahmin_durumu"]
    .value_counts()
)

print("\nKarsilasma basina ortalama dogru tahmin orani:")
print(
    f"{karsilasma_ozeti['dogru_tahmin_orani'].mean():.4f}"
)


# --------------------------------------------------
# 8. KARSILASMA OZETINI KAYDET
# --------------------------------------------------

karsilasma_ozeti.to_csv(
    CIKTI_DIZINI / "karsilasma_bazli_tahmin_analizi.csv",
    index=False,
    encoding="utf-8-sig"
)


# --------------------------------------------------
# 9. EN COK HATA YAPILAN KARSILASMALAR
# --------------------------------------------------

hatali_karsilasmalar = (
    karsilasma_ozeti
    .sort_values("dogru_tahmin_orani")
    .head(10)
)

print("\nEN COK HATA YAPILAN 10 KARSILASMA")
print("=" * 60)

print(
    hatali_karsilasmalar[
        [
            "karsilasma_id",
            "gozlem_sayisi",
            "gercek_sinif",
            "dogru_tahmin_orani",
            "ortalama_kazanma_olasiligi"
        ]
    ].to_string(index=False)
)


# --------------------------------------------------
# 10. TAMAMLANMA
# --------------------------------------------------

print("\nDosya kaydedildi:")
print(
    CIKTI_DIZINI / "karsilasma_bazli_tahmin_analizi.csv"
)

print("\nKARSILASMA BAZLI HATA ANALIZI TAMAMLANDI.")
