import duckdb
import pandas as pd
import pytest

from ptcg.data import veri_yukleyici


def parquet_dosyasi_olustur(dosya_yolu, veri):
    dosya_yolu.parent.mkdir(parents=True, exist_ok=True)

    with duckdb.connect(database=":memory:") as baglanti:
        baglanti.register("ornek_veri", veri)

        hedef_yolu = str(dosya_yolu).replace("\\", "/")

        baglanti.execute(
            f"COPY ornek_veri TO '{hedef_yolu}' (FORMAT PARQUET)"
        )


def test_parquet_verisi_dogru_yuklenmeli(tmp_path, monkeypatch):
    veri_dizini = tmp_path / "processed"
    veri_dizini.mkdir()

    monkeypatch.setattr(
        veri_yukleyici,
        "VERI_DIZINI",
        veri_dizini,
    )

    beklenen_veri = pd.DataFrame({
        "round": [1, 2, 3],
        "hedef": [0, 1, 1],
    })

    parquet_dosyasi_olustur(
        veri_dizini / "ornek.parquet",
        beklenen_veri,
    )

    sonuc = veri_yukleyici.veri_yukle("ornek.parquet")

    pd.testing.assert_frame_equal(sonuc, beklenen_veri)


def test_olmayan_veri_dosyasi_hata_vermeli(tmp_path, monkeypatch):
    monkeypatch.setattr(
        veri_yukleyici,
        "VERI_DIZINI",
        tmp_path,
    )

    with pytest.raises(
        FileNotFoundError,
        match="Veri dosyasi bulunamadi",
    ):
        veri_yukleyici.veri_yukle("olmayan.parquet")


def test_egitim_ve_test_verisi_birlikte_yuklenmeli(tmp_path, monkeypatch):
    veri_dizini = tmp_path / "processed"
    veri_dizini.mkdir()

    monkeypatch.setattr(
        veri_yukleyici,
        "VERI_DIZINI",
        veri_dizini,
    )

    egitim_verisi = pd.DataFrame({
        "round": [1, 2, 3],
        "hedef": [0, 1, 0],
    })

    test_verisi = pd.DataFrame({
        "round": [4, 5],
        "hedef": [1, 0],
    })

    parquet_dosyasi_olustur(
        veri_dizini / "egitim_verisi.parquet",
        egitim_verisi,
    )

    parquet_dosyasi_olustur(
        veri_dizini / "test_verisi.parquet",
        test_verisi,
    )

    yuklenen_egitim, yuklenen_test = (
        veri_yukleyici.egitim_test_verisini_yukle()
    )

    pd.testing.assert_frame_equal(
        yuklenen_egitim,
        egitim_verisi,
    )

    pd.testing.assert_frame_equal(
        yuklenen_test,
        test_verisi,
    )
