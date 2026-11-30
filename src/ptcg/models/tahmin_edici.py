import pandas as pd

from ptcg.features.ozellik_hazirlayici import (
    KULLANILACAK_OZELLIKLER,
)

from ptcg.models.model_kaydedici import model_yukle


def tahmin_girdisini_kontrol_et(
    oyun_durumlari: pd.DataFrame,
) -> pd.DataFrame:
    eksik_kolonlar = [
        kolon
        for kolon in KULLANILACAK_OZELLIKLER
        if kolon not in oyun_durumlari.columns
    ]

    if eksik_kolonlar:
        raise ValueError(
            f"Eksik ozellikler: {eksik_kolonlar}"
        )

    ozellikler = oyun_durumlari[
        KULLANILACAK_OZELLIKLER
    ].copy()

    if ozellikler.empty:
        raise ValueError(
            "Tahmin icin en az bir oyun durumu gerekli."
        )

    if ozellikler.isnull().any().any():
        raise ValueError(
            "Tahmin verisinde eksik deger bulunuyor."
        )

    return ozellikler


def toplu_tahmin_yap(
    oyun_durumlari: pd.DataFrame,
) -> pd.DataFrame:
    ozellikler = tahmin_girdisini_kontrol_et(
        oyun_durumlari
    )

    model = model_yukle()

    tahminler = model.predict(ozellikler)

    olasiliklar = model.predict_proba(ozellikler)

    siniflar = list(model.classes_)

    kazanma_sinifi_indeksi = siniflar.index(1)
    kaybetme_sinifi_indeksi = siniflar.index(0)

    sonuc = pd.DataFrame(
        {
            "tahmin": tahminler,
            "kazanma_olasiligi": olasiliklar[
                :, kazanma_sinifi_indeksi
            ],
            "kaybetme_olasiligi": olasiliklar[
                :, kaybetme_sinifi_indeksi
            ],
        },
        index=oyun_durumlari.index,
    )

    return sonuc


def tek_tahmin_yap(
    oyun_durumu: dict,
) -> dict:
    veri = pd.DataFrame([oyun_durumu])

    sonuc = toplu_tahmin_yap(veri)

    return sonuc.iloc[0].to_dict()
