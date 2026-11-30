import sys
from pathlib import Path

import numpy as np
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
)

PROJE_DIZINI = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJE_DIZINI / "src"))

from ptcg.data.veri_yukleyici import veri_yukle
from ptcg.features.ozellik_hazirlayici import (
    ozellikleri_ve_hedefi_ayir,
)
from ptcg.models.model_kaydedici import model_yukle


def metrikleri_hesapla(model, ozellikler, hedef, agirliklar):
    tahminler = model.predict(ozellikler)
    olasiliklar = model.predict_proba(ozellikler)[:, 1]

    return {
        "accuracy": accuracy_score(
            hedef, tahminler, sample_weight=agirliklar
        ),
        "precision": precision_score(
            hedef, tahminler, sample_weight=agirliklar
        ),
        "recall": recall_score(
            hedef, tahminler, sample_weight=agirliklar
        ),
        "f1": f1_score(
            hedef, tahminler, sample_weight=agirliklar
        ),
        "roc_auc": roc_auc_score(
            hedef, olasiliklar, sample_weight=agirliklar
        ),
    }


def ana():
    print("\nMIMARI MODEL DOGRULAMA")
    print("=" * 60)

    test_verisi = veri_yukle("test_verisi.parquet")
    ozellikler, hedef = ozellikleri_ve_hedefi_ayir(test_verisi)

    karsilasma_sayilari = (
        test_verisi.groupby("karsilasma_id")["karsilasma_id"]
        .transform("size")
    )
    agirliklar = 1.0 / karsilasma_sayilari

    yedek_yolu = (
        PROJE_DIZINI / "models" / "trained"
        / "random_forest_14_ozellik_yedek.joblib"
    )

    yeni_yol = (
        PROJE_DIZINI / "models" / "trained"
        / "random_forest_14_ozellik.joblib"
    )

    print("\nModeller yukleniyor...")
    eski_model = model_yukle(yedek_yolu)
    yeni_model = model_yukle(yeni_yol)

    print("Eski ve yeni model yuklendi.")

    print("\nTahminler yapiliyor...")
    eski_olasiliklar = eski_model.predict_proba(ozellikler)
    yeni_olasiliklar = yeni_model.predict_proba(ozellikler)

    tahminler_ayni = np.allclose(
        eski_olasiliklar,
        yeni_olasiliklar,
        rtol=0,
        atol=1e-12,
    )

    print(f"Model olasiliklari ayni mi: {tahminler_ayni}")

    eski_metrikler = metrikleri_hesapla(
        eski_model, ozellikler, hedef, agirliklar
    )
    yeni_metrikler = metrikleri_hesapla(
        yeni_model, ozellikler, hedef, agirliklar
    )

    print("\nMETRIK KARSILASTIRMASI")
    print("-" * 60)

    for metrik in eski_metrikler:
        eski_deger = eski_metrikler[metrik]
        yeni_deger = yeni_metrikler[metrik]
        fark = yeni_deger - eski_deger

        print(
            f"{metrik:12} | "
            f"Eski: {eski_deger:.6f} | "
            f"Yeni: {yeni_deger:.6f} | "
            f"Fark: {fark:+.8f}"
        )

    if tahminler_ayni:
        print("\nDOGRULAMA BASARILI.")
        print("Yeni model eski modelle ayni olasiliklari uretiyor.")
    else:
        print("\nDIKKAT: Model tahminleri arasinda fark var.")
        print("Metrikleri ve egitim surecini incelemeliyiz.")


if __name__ == "__main__":
    ana()
