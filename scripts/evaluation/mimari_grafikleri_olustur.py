import sys
from pathlib import Path

import pandas as pd

PROJE_DIZINI = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJE_DIZINI / "src"))

from ptcg.data.veri_yukleyici import veri_yukle
from ptcg.models.model_kaydedici import model_yukle
from ptcg.features.ozellik_hazirlayici import (
    ozellikleri_ve_hedefi_ayir,
)
from ptcg.evaluation.model_degerlendirici import (
    degerlendirme_agirliklarini_hesapla,
)
from ptcg.visualization.grafik_olusturucu import (
    roc_grafigi_olustur,
    precision_recall_grafigi_olustur,
    karisiklik_matrisi_grafigi_olustur,
    kalibrasyon_grafigi_olustur,
)


def ana():
    print("\nMIMARI GRAFIK URETIMI")
    print("=" * 60)

    grafik_dizini = PROJE_DIZINI / "reports" / "figures"
    metrik_dizini = PROJE_DIZINI / "reports" / "metrics"

    grafik_dizini.mkdir(parents=True, exist_ok=True)

    print("\n1. Test verisi ve model yukleniyor...")

    test_verisi = veri_yukle("test_verisi.parquet")
    model = model_yukle()

    ozellikler, hedef = ozellikleri_ve_hedefi_ayir(
        test_verisi
    )

    agirliklar = degerlendirme_agirliklarini_hesapla(
        test_verisi
    )

    print(f"Test gozlem sayisi: {len(test_verisi)}")
    print(f"Test karsilasma sayisi: {test_verisi['karsilasma_id'].nunique()}")

    print("\n2. Model tahminleri hesaplanıyor...")

    tahminler = model.predict(ozellikler)
    olasiliklar = model.predict_proba(ozellikler)[:, 1]

    print("\n3. ROC grafigi olusturuluyor...")

    roc_yolu = roc_grafigi_olustur(
        hedef,
        olasiliklar,
        grafik_dizini / "roc_egrisi.png",
        agirliklar,
    )

    print(f"Kaydedildi: {roc_yolu}")

    print("\n4. Precision-Recall grafigi olusturuluyor...")

    pr_yolu = precision_recall_grafigi_olustur(
        hedef,
        olasiliklar,
        grafik_dizini / "precision_recall_egrisi.png",
        agirliklar,
    )

    print(f"Kaydedildi: {pr_yolu}")

    print("\n5. Karisiklik matrisi olusturuluyor...")

    matris_yolu = karisiklik_matrisi_grafigi_olustur(
        hedef,
        tahminler,
        grafik_dizini / "nihai_confusion_matrix.png",
        agirliklar,
    )

    print(f"Kaydedildi: {matris_yolu}")

    print("\n6. Kalibrasyon grafigi olusturuluyor...")

    kalibrasyon_yolu = (
        metrik_dizini / "karsilasma_agirlikli_kalibrasyon.csv"
    )

    if kalibrasyon_yolu.exists():
        kalibrasyon_verisi = pd.read_csv(
            kalibrasyon_yolu
        )

        kalibrasyon_grafigi_olustur(
            kalibrasyon_verisi,
            grafik_dizini / "karsilasma_agirlikli_kalibrasyon.png",
        )

        print("Kalibrasyon grafigi mevcut analiz tablosundan olusturuldu.")
    else:
        print("Kalibrasyon CSV dosyasi bulunamadi; bu grafik atlandi.")

    print("\nGRAFIK URETIMI TAMAMLANDI.")


if __name__ == "__main__":
    ana()
