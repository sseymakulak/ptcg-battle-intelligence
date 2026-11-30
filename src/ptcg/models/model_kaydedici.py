from pathlib import Path

import joblib
from sklearn.ensemble import RandomForestClassifier


PROJE_DIZINI = Path(__file__).resolve().parents[3]

MODEL_DIZINI = PROJE_DIZINI / "models" / "trained"

MODEL_DOSYASI = MODEL_DIZINI / "random_forest_14_ozellik.joblib"


def model_kaydet(
    model: RandomForestClassifier,
    dosya_yolu: Path = MODEL_DOSYASI,
) -> Path:
    dosya_yolu.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    joblib.dump(model, dosya_yolu)

    return dosya_yolu


def model_yukle(
    dosya_yolu: Path = MODEL_DOSYASI,
) -> RandomForestClassifier:
    if not dosya_yolu.exists():
        raise FileNotFoundError(
            f"Model dosyasi bulunamadi: {dosya_yolu}"
        )

    model = joblib.load(dosya_yolu)

    return model
