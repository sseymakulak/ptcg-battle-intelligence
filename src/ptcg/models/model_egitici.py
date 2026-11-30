import pandas as pd
from sklearn.ensemble import RandomForestClassifier

from ptcg.features.ozellik_hazirlayici import (
    ozellikleri_ve_hedefi_ayir,
)


def model_olustur() -> RandomForestClassifier:
    return RandomForestClassifier(
        n_estimators=150,
        max_depth=12,
        min_samples_leaf=30,
        max_features="sqrt",
        random_state=42,
        n_jobs=-1,
    )


def egitim_agirliklarini_hesapla(
    veri: pd.DataFrame,
) -> pd.Series:
    if "karsilasma_id" not in veri.columns:
        raise ValueError(
            "Veri setinde karsilasma_id kolonu bulunamadi."
        )

    karsilasma_basina_ornek_sayisi = (
        veri.groupby("karsilasma_id")["karsilasma_id"]
        .transform("size")
    )

    agirliklar = 1.0 / karsilasma_basina_ornek_sayisi

    return agirliklar


def modeli_egit(
    egitim_verisi: pd.DataFrame,
) -> RandomForestClassifier:
    ozellikler, hedef = ozellikleri_ve_hedefi_ayir(
        egitim_verisi
    )

    agirliklar = egitim_agirliklarini_hesapla(
        egitim_verisi
    )

    model = model_olustur()

    model.fit(
        ozellikler,
        hedef,
        sample_weight=agirliklar,
    )

    return model
