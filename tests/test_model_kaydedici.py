import numpy as np
import pytest

from sklearn.ensemble import RandomForestClassifier

from ptcg.models.model_kaydedici import (
    model_kaydet,
    model_yukle,
)


def egitilmis_ornek_model_olustur():
    model = RandomForestClassifier(
        n_estimators=5,
        max_depth=3,
        random_state=42,
    )

    X = np.array([
        [1, 2],
        [2, 3],
        [3, 4],
        [4, 5],
    ])

    y = np.array([0, 0, 1, 1])

    model.fit(X, y)

    return model, X


def test_model_dosyaya_kaydedilmeli(tmp_path):
    model, _ = egitilmis_ornek_model_olustur()
    dosya_yolu = tmp_path / "test_model.joblib"

    sonuc = model_kaydet(model, dosya_yolu)

    assert sonuc == dosya_yolu
    assert dosya_yolu.exists()


def test_kaydedilen_model_tekrar_yuklenebilmeli(tmp_path):
    model, X = egitilmis_ornek_model_olustur()
    dosya_yolu = tmp_path / "test_model.joblib"

    model_kaydet(model, dosya_yolu)
    yuklenen_model = model_yukle(dosya_yolu)

    assert isinstance(yuklenen_model, RandomForestClassifier)
    assert np.array_equal(
        model.predict(X),
        yuklenen_model.predict(X),
    )


def test_olmayan_model_dosyasi_hata_vermeli(tmp_path):
    dosya_yolu = tmp_path / "olmayan_model.joblib"

    with pytest.raises(FileNotFoundError, match="Model dosyasi bulunamadi"):
        model_yukle(dosya_yolu)


def test_olmayan_klasor_otomatik_olusturulmali(tmp_path):
    model, _ = egitilmis_ornek_model_olustur()
    dosya_yolu = tmp_path / "yeni_klasor" / "alt_klasor" / "test_model.joblib"

    model_kaydet(model, dosya_yolu)

    assert dosya_yolu.exists()
    assert dosya_yolu.parent.is_dir()
