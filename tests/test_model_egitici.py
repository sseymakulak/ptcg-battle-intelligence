import pandas as pd
import pytest

from sklearn.ensemble import RandomForestClassifier

from ptcg.models.model_egitici import (
    model_olustur,
    egitim_agirliklarini_hesapla,
    modeli_egit,
)


def ornek_egitim_verisi_olustur():
    return pd.DataFrame({
        "karsilasma_id": [
            "karsilasma_1",
            "karsilasma_1",
            "karsilasma_2",
            "karsilasma_2",
        ],
        "round": [1, 1, 2, 2],
        "turn": [3, 4, 5, 6],
        "kendi_el_sayisi": [5, 6, 4, 7],
        "rakip_el_sayisi": [4, 3, 6, 5],
        "kendi_deste_sayisi": [30, 29, 28, 27],
        "rakip_deste_sayisi": [28, 27, 26, 25],
        "kendi_aktif_sayisi": [1, 1, 1, 1],
        "rakip_aktif_sayisi": [1, 1, 1, 1],
        "kendi_yedek_sayisi": [2, 3, 1, 2],
        "rakip_yedek_sayisi": [3, 2, 2, 1],
        "kendi_zehirli": [0, 1, 0, 0],
        "rakip_zehirli": [0, 0, 1, 0],
        "kendi_uyuyor": [0, 0, 0, 1],
        "rakip_uyuyor": [1, 0, 0, 0],
        "hedef": [0, 0, 1, 1],
    })


def test_model_dogru_parametrelerle_olusturulmali():
    model = model_olustur()

    assert isinstance(model, RandomForestClassifier)
    assert model.n_estimators == 150
    assert model.max_depth == 12
    assert model.min_samples_leaf == 30
    assert model.max_features == "sqrt"
    assert model.random_state == 42
    assert model.n_jobs == -1


def test_egitim_agirliklari_karsilasma_bazli_hesaplanmali():
    veri = ornek_egitim_verisi_olustur()

    agirliklar = egitim_agirliklarini_hesapla(veri)

    assert len(agirliklar) == len(veri)
    assert all(abs(deger - 0.5) < 0.000001 for deger in agirliklar)

    toplamlar = agirliklar.groupby(veri["karsilasma_id"]).sum()

    assert all(abs(deger - 1.0) < 0.000001 for deger in toplamlar)


def test_karsilasma_id_yoksa_hata_verilmeli():
    veri = ornek_egitim_verisi_olustur()
    veri = veri.drop(columns=["karsilasma_id"])

    with pytest.raises(ValueError, match="karsilasma_id"):
        egitim_agirliklarini_hesapla(veri)


def test_model_basariyla_egitilmeli():
    veri = ornek_egitim_verisi_olustur()

    model = modeli_egit(veri)

    assert isinstance(model, RandomForestClassifier)
    assert hasattr(model, "classes_")
    assert list(model.classes_) == [0, 1]

    tahminler = model.predict(veri.drop(
        columns=["karsilasma_id", "hedef"]
    ))

    assert len(tahminler) == len(veri)
    assert set(tahminler).issubset({0, 1})
