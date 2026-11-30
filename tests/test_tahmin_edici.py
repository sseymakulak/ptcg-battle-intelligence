
import numpy as np
import pandas as pd
import pytest

from ptcg.features.ozellik_hazirlayici import KULLANILACAK_OZELLIKLER
from ptcg.models import tahmin_edici


def ornek_oyun_durumlari():
    return pd.DataFrame({
        "round": [1, 2],
        "turn": [3, 4],
        "kendi_el_sayisi": [5, 6],
        "rakip_el_sayisi": [4, 3],
        "kendi_deste_sayisi": [30, 29],
        "rakip_deste_sayisi": [28, 27],
        "kendi_aktif_sayisi": [1, 1],
        "rakip_aktif_sayisi": [1, 1],
        "kendi_yedek_sayisi": [2, 3],
        "rakip_yedek_sayisi": [3, 2],
        "kendi_zehirli": [0, 1],
        "rakip_zehirli": [0, 0],
        "kendi_uyuyor": [0, 0],
        "rakip_uyuyor": [1, 0],
    })


class SahteModel:
    classes_ = [0, 1]

    def predict(self, ozellikler):
        return np.array([1, 0][:len(ozellikler)])

    def predict_proba(self, ozellikler):
        return np.array([
            [0.20, 0.80],
            [0.70, 0.30],
        ][:len(ozellikler)])


def test_tahmin_girdisi_dogru_hazirlanmali():
    veri = ornek_oyun_durumlari()

    sonuc = tahmin_edici.tahmin_girdisini_kontrol_et(veri)

    assert list(sonuc.columns) == KULLANILACAK_OZELLIKLER
    assert sonuc.shape == (2, 14)
    assert not sonuc.isnull().any().any()


def test_eksik_ozellik_varsa_hata_verilmeli():
    veri = ornek_oyun_durumlari()
    veri = veri.drop(columns=["kendi_el_sayisi"])

    with pytest.raises(ValueError, match="Eksik ozellikler"):
        tahmin_edici.tahmin_girdisini_kontrol_et(veri)


def test_bos_veri_ile_tahmin_yapilmamali():
    veri = ornek_oyun_durumlari().iloc[0:0]

    with pytest.raises(ValueError, match="en az bir oyun durumu"):
        tahmin_edici.tahmin_girdisini_kontrol_et(veri)


def test_eksik_deger_varsa_hata_verilmeli():
    veri = ornek_oyun_durumlari()
    veri.loc[0, "kendi_el_sayisi"] = None

    with pytest.raises(ValueError, match="eksik deger"):
        tahmin_edici.tahmin_girdisini_kontrol_et(veri)


def test_toplu_tahmin_dogru_sonuc_dondurmeli(monkeypatch):
    monkeypatch.setattr(
        tahmin_edici,
        "model_yukle",
        lambda: SahteModel(),
    )

    veri = ornek_oyun_durumlari()
    sonuc = tahmin_edici.toplu_tahmin_yap(veri)

    assert len(sonuc) == 2
    assert list(sonuc.columns) == [
        "tahmin",
        "kazanma_olasiligi",
        "kaybetme_olasiligi",
    ]
    assert sonuc["tahmin"].tolist() == [1, 0]
    assert sonuc.index.equals(veri.index)


def test_tahmin_olasiliklari_bir_etmeli(monkeypatch):
    monkeypatch.setattr(
        tahmin_edici,
        "model_yukle",
        lambda: SahteModel(),
    )

    sonuc = tahmin_edici.toplu_tahmin_yap(
        ornek_oyun_durumlari()
    )

    toplam = (
        sonuc["kazanma_olasiligi"]
        + sonuc["kaybetme_olasiligi"]
    )

    assert all(abs(deger - 1.0) < 0.000001 for deger in toplam)


def test_tek_tahmin_dict_dondurmeli(monkeypatch):
    monkeypatch.setattr(
        tahmin_edici,
        "model_yukle",
        lambda: SahteModel(),
    )

    oyun_durumu = ornek_oyun_durumlari().iloc[0].to_dict()
    sonuc = tahmin_edici.tek_tahmin_yap(oyun_durumu)

    assert isinstance(sonuc, dict)
    assert sonuc["tahmin"] == 1
    assert abs(sonuc["kazanma_olasiligi"] - 0.80) < 0.000001
    assert abs(sonuc["kaybetme_olasiligi"] - 0.20) < 0.000001
