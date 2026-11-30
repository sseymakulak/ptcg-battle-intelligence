import sys
from pathlib import Path

import pandas as pd

PROJE_DIZINI = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJE_DIZINI / "src"))

from ptcg.visualization.grafik_olusturucu import (
    model_karsilastirma_grafigi_olustur,
)


def ana():
    print("\nMIMARI MODEL KARSILASTIRMA GRAFIGI")
    print("=" * 55)

    csv_yolu = (
        PROJE_DIZINI
        / "reports"
        / "metrics"
        / "model_karsilastirma.csv"
    )

    grafik_yolu = (
        PROJE_DIZINI
        / "reports"
        / "figures"
        / "model_karsilastirma_grafigi.png"
    )

    veri = pd.read_csv(csv_yolu)

    print(f"Karsilastirilan model sayisi: {len(veri)}")

    kaydedilen_yol = model_karsilastirma_grafigi_olustur(
        veri,
        grafik_yolu,
    )

    print(f"Grafik kaydedildi: {kaydedilen_yol}")
    print(f"Dosya boyutu: {kaydedilen_yol.stat().st_size} byte")

    print("\nMODEL KARSILASTIRMA GRAFIGI TAMAMLANDI.")


if __name__ == "__main__":
    ana()
