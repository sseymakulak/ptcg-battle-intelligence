import sys
from pathlib import Path

PROJE_DIZINI = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJE_DIZINI / "src"))

from ptcg.data.veri_yukleyici import egitim_test_verisini_yukle
from ptcg.models.model_egitici import modeli_egit
from ptcg.models.model_kaydedici import model_kaydet


def ana():
    print("\nPTCG MODEL EGITIM AKISI")
    print("=" * 55)

    print("\n1. Veriler yukleniyor...")
    egitim_verisi, test_verisi = egitim_test_verisini_yukle()

    print(f"Egitim verisi: {egitim_verisi.shape}")
    print(f"Test verisi: {test_verisi.shape}")

    print("\n2. Model egitiliyor...")
    model = modeli_egit(egitim_verisi)

    print("Model egitimi tamamlandi.")

    print("\n3. Model kaydediliyor...")
    model_yolu = model_kaydet(model)

    print(f"Model kaydedildi: {model_yolu}")

    print("\n4. Model bilgileri:")
    print(f"Model tipi: {type(model).__name__}")
    print(f"Agac sayisi: {model.n_estimators}")
    print(f"Maksimum derinlik: {model.max_depth}")

    print("\nEGITIM AKISI BASARIYLA TAMAMLANDI.")


if __name__ == "__main__":
    ana()
