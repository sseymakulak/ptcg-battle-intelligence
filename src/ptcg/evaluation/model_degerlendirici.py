import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report,
)

from ptcg.features.ozellik_hazirlayici import (
    ozellikleri_ve_hedefi_ayir,
)


def degerlendirme_agirliklarini_hesapla(
    veri: pd.DataFrame,
) -> pd.Series:
    if "karsilasma_id" not in veri.columns:
        raise ValueError(
            "karsilasma_id kolonu bulunamadi."
        )

    ornek_sayilari = (
        veri.groupby("karsilasma_id")["karsilasma_id"]
        .transform("size")
    )

    return 1.0 / ornek_sayilari


def modeli_degerlendir(
    model,
    test_verisi: pd.DataFrame,
) -> dict:
    ozellikler, hedef = ozellikleri_ve_hedefi_ayir(
        test_verisi
    )

    agirliklar = degerlendirme_agirliklarini_hesapla(
        test_verisi
    )

    tahminler = model.predict(ozellikler)
    olasiliklar = model.predict_proba(ozellikler)[:, 1]

    metrikler = {
        "accuracy": accuracy_score(
            hedef,
            tahminler,
            sample_weight=agirliklar,
        ),
        "precision": precision_score(
            hedef,
            tahminler,
            sample_weight=agirliklar,
        ),
        "recall": recall_score(
            hedef,
            tahminler,
            sample_weight=agirliklar,
        ),
        "f1": f1_score(
            hedef,
            tahminler,
            sample_weight=agirliklar,
        ),
        "roc_auc": roc_auc_score(
            hedef,
            olasiliklar,
            sample_weight=agirliklar,
        ),
        "confusion_matrix": confusion_matrix(
            hedef,
            tahminler,
            sample_weight=agirliklar,
        ),
        "classification_report": classification_report(
            hedef,
            tahminler,
            sample_weight=agirliklar,
            output_dict=True,
            zero_division=0,
        ),
    }

    return metrikler
