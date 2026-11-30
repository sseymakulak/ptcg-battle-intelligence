import pandas as pd
import pytest

from ptcg.features.ozellik_hazirlayici import (
    KULLANILACAK_OZELLIKLER,
    ozellikleri_ve_hedefi_ayir,
)


def ornek_veri_olustur():
    veri = {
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
        "hedef": [0, 1],
    }

    return pd.DataFrame(veri)


def test_ozellikler_dogru_ayrilmali():
    veri = ornek_veri_olustur()

    ozellikler, hedef = ozellikleri_ve_hedefi_ayir(veri)

    assert list(ozellikler.columns) == KULLANILACAK_OZELLIKLER
    assert ozellikler.shape == (2, 14)
    assert hedef.name == "hedef"
    assert hedef.tolist() == [0, 1]


def test_hedef_ozelliklerden_ayri_olmali():
    veri = ornek_veri_olustur()

    ozellikler, hedef = ozellikleri_ve_hedefi_ayir(veri)

    assert "hedef" not in ozellikler.columns
    assert len(ozellikler) == len(hedef)


def test_eksik_kolon_varsa_hata_verilmeli():
    veri = pd.DataFrame({
        "round": [1],
        "hedef": [1],
    })

    with pytest.raises(ValueError):
        ozellikleri_ve_hedefi_ayir(veri)


def test_eksik_degerler_kontrol_edilmeli():
    veri = ornek_veri_olustur()
    veri.loc[0, "kendi_el_sayisi"] = None

    ozellikler, hedef = ozellikleri_ve_hedefi_ayir(veri)

    assert ozellikler["kendi_el_sayisi"].isnull().any()
