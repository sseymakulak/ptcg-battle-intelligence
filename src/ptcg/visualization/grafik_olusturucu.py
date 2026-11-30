from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from sklearn.metrics import (
    roc_curve,
    roc_auc_score,
    precision_recall_curve,
    average_precision_score,
    ConfusionMatrixDisplay,
)


def grafik_kaydet(fig, dosya_yolu: Path):
    dosya_yolu.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    fig.tight_layout()
    fig.savefig(
        dosya_yolu,
        dpi=300,
        bbox_inches="tight",
    )
    plt.close(fig)

    return dosya_yolu


def roc_grafigi_olustur(
    hedef,
    olasiliklar,
    dosya_yolu: Path,
    agirliklar=None,
):
    fpr, tpr, _ = roc_curve(
        hedef,
        olasiliklar,
        sample_weight=agirliklar,
    )

    auc_degeri = roc_auc_score(
        hedef,
        olasiliklar,
        sample_weight=agirliklar,
    )

    fig, ax = plt.subplots(figsize=(8, 6))

    ax.plot(
        fpr,
        tpr,
        label=f"Random Forest (AUC = {auc_degeri:.4f})",
    )

    ax.plot(
        [0, 1],
        [0, 1],
        linestyle="--",
        label="Rastgele siniflandirici",
    )

    ax.set_xlabel("False Positive Rate")
    ax.set_ylabel("True Positive Rate")
    ax.set_title("ROC Curve")
    ax.legend()
    ax.grid(alpha=0.3)

    return grafik_kaydet(fig, dosya_yolu)


def precision_recall_grafigi_olustur(
    hedef,
    olasiliklar,
    dosya_yolu: Path,
    agirliklar=None,
):
    precision, recall, _ = precision_recall_curve(
        hedef,
        olasiliklar,
        sample_weight=agirliklar,
    )

    ap_degeri = average_precision_score(
        hedef,
        olasiliklar,
        sample_weight=agirliklar,
    )

    fig, ax = plt.subplots(figsize=(8, 6))

    ax.plot(
        recall,
        precision,
        label=f"Random Forest (AP = {ap_degeri:.4f})",
    )

    ax.set_xlabel("Recall")
    ax.set_ylabel("Precision")
    ax.set_title("Precision-Recall Curve")
    ax.legend()
    ax.grid(alpha=0.3)

    return grafik_kaydet(fig, dosya_yolu)


def karisiklik_matrisi_grafigi_olustur(
    hedef,
    tahminler,
    dosya_yolu: Path,
    agirliklar=None,
):
    fig, ax = plt.subplots(figsize=(7, 6))

    ConfusionMatrixDisplay.from_predictions(
        hedef,
        tahminler,
        sample_weight=agirliklar,
        display_labels=["Kayip", "Galibiyet"],
        cmap="Blues",
        values_format=".2f",
        ax=ax,
    )

    ax.set_title("Karisiklik Matrisi")

    return grafik_kaydet(fig, dosya_yolu)


def kalibrasyon_grafigi_olustur(
    kalibrasyon_tablo: pd.DataFrame,
    dosya_yolu: Path,
):
    gerekli_kolonlar = [
        "ortalama_tahmin_olasiligi",
        "gercek_kazanma_orani",
    ]

    eksik_kolonlar = [
        kolon
        for kolon in gerekli_kolonlar
        if kolon not in kalibrasyon_tablo.columns
    ]

    if eksik_kolonlar:
        raise ValueError(
            f"Eksik kalibrasyon kolonlari: {eksik_kolonlar}"
        )

    gecerli = kalibrasyon_tablo.dropna(
        subset=gerekli_kolonlar
    )

    if gecerli.empty:
        raise ValueError(
            "Kalibrasyon grafigi icin gecerli veri bulunamadi."
        )

    fig, ax = plt.subplots(figsize=(9, 7))

    ax.plot(
        gecerli["ortalama_tahmin_olasiligi"],
        gecerli["gercek_kazanma_orani"],
        marker="o",
        linewidth=2,
        label="Random Forest",
    )

    ax.plot(
        [0, 1],
        [0, 1],
        linestyle="--",
        label="Mukemmel kalibrasyon",
    )

    ax.set_title("Karsilasma Agirlikli Olasilik Kalibrasyonu")
    ax.set_xlabel("Ortalama Tahmin Olasiligi")
    ax.set_ylabel("Gercek Kazanma Orani")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.grid(alpha=0.3)
    ax.legend()

    return grafik_kaydet(fig, dosya_yolu)

def model_karsilastirma_grafigi_olustur(
    karsilastirma_verisi: pd.DataFrame,
    dosya_yolu: Path,
):
    gerekli_kolonlar = [
        "model",
        "accuracy",
        "f1",
        "roc_auc",
    ]

    eksik_kolonlar = [
        kolon
        for kolon in gerekli_kolonlar
        if kolon not in karsilastirma_verisi.columns
    ]

    if eksik_kolonlar:
        raise ValueError(
            f"Eksik karsilastirma kolonlari: {eksik_kolonlar}"
        )

    if karsilastirma_verisi.empty:
        raise ValueError(
            "Model karsilastirma verisi bos."
        )

    grafik_verisi = karsilastirma_verisi.set_index(
        "model"
    )[["accuracy", "f1", "roc_auc"]]

    fig, ax = plt.subplots(figsize=(12, 7))

    grafik_verisi.plot(
        kind="bar",
        width=0.75,
        ax=ax,
    )

    ax.set_title("Makine Ogrenmesi Model Karsilastirmasi")
    ax.set_xlabel("Model")
    ax.set_ylabel("Performans Degeri")
    ax.set_ylim(0, 1)

    ax.legend(
        ["Accuracy", "F1 Score", "ROC-AUC"],
        loc="lower right",
    )

    ax.tick_params(
        axis="x",
        labelrotation=20,
    )

    ax.grid(
        axis="y",
        alpha=0.3,
    )

    return grafik_kaydet(fig, dosya_yolu)
