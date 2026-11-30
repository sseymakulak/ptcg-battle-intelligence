
from pathlib import Path

import duckdb
import pandas as pd


def veritabani_yolunu_getir() -> Path:
    """
    DuckDB veritabaninin dosya yolunu dondurur.
    """

    proje_dizini = Path(__file__).resolve().parents[2]

    return (
        proje_dizini
        / "data"
        / "processed"
        / "ptcg_analiz.duckdb"
    )


def karsilasma_uzunluklarini_getir() -> pd.DataFrame:
    """
    Karsilasmalarin adim sayilarini DuckDB'den getirir.
    """

    veritabani_yolu = veritabani_yolunu_getir()

    if not veritabani_yolu.exists():
        raise FileNotFoundError(
            f"Veritabani bulunamadi: {veritabani_yolu}"
        )

    with duckdb.connect(
        str(veritabani_yolu),
        read_only=True
    ) as conn:

        uzunluk_verisi = conn.execute("""
            SELECT adim_sayisi
            FROM karsilasma_ozetleri
            WHERE adim_sayisi IS NOT NULL
        """).df()

    return uzunluk_verisi.rename(
        columns={
            "adim_sayisi": "steps"
        }
    )


def karsilasma_ozetlerini_getir() -> pd.DataFrame:
    """
    Karsilasma seviyesindeki ozet verileri getirir.

    Her satir bir karsilasmayi temsil eder.
    """

    veritabani_yolu = veritabani_yolunu_getir()

    if not veritabani_yolu.exists():
        raise FileNotFoundError(
            f"Veritabani bulunamadi: {veritabani_yolu}"
        )

    with duckdb.connect(
        str(veritabani_yolu),
        read_only=True
    ) as conn:

        karsilasma_verisi = conn.execute("""
            SELECT
                karsilasma_dosyasi,
                karsilasma_id,
                adim_sayisi,
                odul_oyuncu_0,
                odul_oyuncu_1,
                durum_oyuncu_0,
                durum_oyuncu_1
            FROM karsilasma_ozetleri
            ORDER BY adim_sayisi DESC
        """).df()

    return karsilasma_verisi
