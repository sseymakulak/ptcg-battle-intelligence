from pathlib import Path

import duckdb
import pandas as pd


# --------------------------------------------------
# 1. PROJE DIZINI
# --------------------------------------------------

PROJE_DIZINI = Path(__file__).resolve().parents[3]

VERI_DIZINI = PROJE_DIZINI / "data" / "processed"


# --------------------------------------------------
# 2. PARQUET DOSYASINI YUKLE
# --------------------------------------------------

def veri_yukle(dosya_adi: str) -> pd.DataFrame:
    """
    Islenen veri klasorundeki Parquet dosyasini yukler.
    """

    dosya_yolu = VERI_DIZINI / dosya_adi

    if not dosya_yolu.exists():
        raise FileNotFoundError(
            f"Veri dosyasi bulunamadi: {dosya_yolu}"
        )

    with duckdb.connect(database=":memory:") as baglanti:
        veri = baglanti.execute(
            "SELECT * FROM read_parquet(?)",
            [str(dosya_yolu)]
        ).df()

    return veri


# --------------------------------------------------
# 3. EGITIM VE TEST VERISINI YUKLE
# --------------------------------------------------

def egitim_test_verisini_yukle():
    """
    Egitim ve test Parquet dosyalarini yukler.
    """

    egitim_verisi = veri_yukle("egitim_verisi.parquet")
    test_verisi = veri_yukle("test_verisi.parquet")

    return egitim_verisi, test_verisi
