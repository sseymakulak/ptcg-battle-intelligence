
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px

from dashboard.config.grafik_tema import grafik_temasi_uygula


# =========================================================
# DOSYA YOLLARI
# =========================================================

PROJE_DIZINI = Path(__file__).resolve().parents[2]

METRIK_DIZINI = PROJE_DIZINI / "reports" / "metrics"
GRAFIK_DIZINI = PROJE_DIZINI / "reports" / "figures"


# =========================================================
# YARDIMCI FONKSİYONLAR
# =========================================================

def csv_yukle(dosya_adi: str) -> pd.DataFrame:
    """Belirtilen CSV dosyasını yükler."""

    dosya_yolu = METRIK_DIZINI / dosya_adi

    if not dosya_yolu.exists():
        raise FileNotFoundError(
            f"Dosya bulunamadı: {dosya_yolu}"
        )

    return pd.read_csv(dosya_yolu)


def grafik_goster(
    dosya_adi: str,
    baslik: str,
    genislik: int | None = None,
) -> None:
    """Kaydedilmiş analiz grafiğini ekranda gösterir."""

    grafik_yolu = GRAFIK_DIZINI / dosya_adi

    st.markdown(f"### {baslik}")

    if grafik_yolu.exists():

        if genislik is not None:
            st.image(
                str(grafik_yolu),
                width=genislik
            )
        else:
            st.image(
                str(grafik_yolu),
                use_container_width=True
            )

    else:
        st.caption(
            f"{dosya_adi} grafiği bulunamadı."
        )


def yuzde_formatla(deger: float) -> str:
    """Ondalık değeri Türkçe yüzde biçiminde gösterir."""

    return f"%{deger * 100:.2f}".replace(".", ",")


# =========================================================
# ETKİLEŞİMLİ MODEL KARŞILAŞTIRMA GRAFİĞİ
# =========================================================

def model_karsilastirma_grafigi_olustur(
    model_sonuclari: pd.DataFrame,
):

    gerekli_kolonlar = [
        "model",
        "accuracy",
        "f1",
        "roc_auc"
    ]

    eksik_kolonlar = [
        kolon
        for kolon in gerekli_kolonlar
        if kolon not in model_sonuclari.columns
    ]

    if eksik_kolonlar:
        st.caption(
            f"Grafik için eksik sütunlar: {eksik_kolonlar}"
        )
        return

    grafik_verisi = model_sonuclari[
        gerekli_kolonlar
    ].copy()

    grafik_verisi = grafik_verisi.melt(
        id_vars="model",
        value_vars=[
            "accuracy",
            "f1",
            "roc_auc"
        ],
        var_name="metrik",
        value_name="performans"
    )

    metrik_isimleri = {
        "accuracy": "Doğruluk",
        "f1": "F1 Skoru",
        "roc_auc": "ROC-AUC"
    }

    grafik_verisi["metrik"] = (
        grafik_verisi["metrik"].map(metrik_isimleri)
    )

    grafik_verisi["performans"] = (
        pd.to_numeric(
            grafik_verisi["performans"],
            errors="coerce"
        ) * 100
    )

    fig = px.bar(
        grafik_verisi,
        x="model",
        y="performans",
        color="metrik",
        barmode="group",
        text="performans",
        color_discrete_map={
            "Doğruluk": "#8B5CF6",
            "F1 Skoru": "#3B82F6",
            "ROC-AUC": "#22D3EE"
        },
        labels={
            "model": "Model",
            "performans": "Performans (%)",
            "metrik": "Metrik"
        },
        hover_data={
            "model": True,
            "metrik": True,
            "performans": ":.2f"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside",
        marker_line_width=0,
        cliponaxis=False
    )

    fig.update_layout(
        title="Makine Öğrenmesi Model Karşılaştırması",
        xaxis_title="",
        yaxis_title="Performans (%)",
        yaxis=dict(
            range=[0, 80],
            ticksuffix="%"
        ),
        bargap=0.25,
        bargroupgap=0.12,
        height=480,
        legend_title="Performans Metriği"
    )

    fig = grafik_temasi_uygula(fig)

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": True,
            "displaylogo": False
        }
    )


# =========================================================
# MODEL PERFORMANSI SAYFASI
# =========================================================

def model_performansi_goster():

    st.title("Model Performansı")

    st.markdown(
        """
        Random Forest modelinin test performansını,
        çapraz doğrulama sonuçlarını ve model
        karşılaştırmalarını incele.
        """
    )

    st.markdown("---")

    # =====================================================
    # NİHAİ TEST SONUÇLARI
    # =====================================================

    st.header("Nihai Model Performansı")

    try:

        test_sonuclari = csv_yukle(
            "nihai_test_sonuclari.csv"
        )

        if test_sonuclari.empty:
            st.warning("Test sonucu bulunamadı.")
            return

        metrik = test_sonuclari.iloc[0]

        col1, col2, col3, col4, col5 = st.columns(5)

        metrikler = [
            ("Doğruluk", metrik["accuracy"]),
            ("Kesinlik", metrik["precision"]),
            ("Duyarlılık", metrik["recall"]),
            ("F1 Skoru", metrik["f1"]),
            ("ROC-AUC", metrik["roc_auc"]),
        ]

        kolonlar = [col1, col2, col3, col4, col5]

        for kolon, (baslik, deger) in zip(
            kolonlar,
            metrikler
        ):
            with kolon:
                st.metric(
                    label=baslik,
                    value=yuzde_formatla(float(deger))
                )

        st.caption(
            f"Değerlendirilen model: {metrik['model']}"
        )

    except Exception as hata:
        st.error(
            f"Test sonuçları yüklenemedi: {hata}"
        )
        return

    st.markdown("---")

    # =====================================================
    # METRİK AÇIKLAMALARI
    # =====================================================

    st.header("Performans Metrikleri")

    aciklamalar = pd.DataFrame({
        "Metrik": [
            "Doğruluk (Accuracy)",
            "Kesinlik (Precision)",
            "Duyarlılık (Recall)",
            "F1 Skoru",
            "ROC-AUC"
        ],
        "Açıklama": [
            "Tüm tahminler içindeki doğru tahmin oranı.",
            "Modelin galibiyet olarak tahmin ettiği sonuçların ne kadarının doğru olduğu.",
            "Gerçek galibiyetlerin ne kadarının doğru tespit edildiği.",
            "Kesinlik ve duyarlılık değerlerinin harmonik ortalaması.",
            "Modelin sınıfları birbirinden ayırt etme gücünü ölçer."
        ]
    })

    st.dataframe(
        aciklamalar,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    # =====================================================
    # MODEL KARŞILAŞTIRMA
    # =====================================================

    st.header("Model Karşılaştırması")

    try:

        model_sonuclari = csv_yukle(
            "model_karsilastirma.csv"
        )

        gosterilecek_kolonlar = [
            kolon
            for kolon in [
                "model",
                "accuracy",
                "f1",
                "roc_auc"
            ]
            if kolon in model_sonuclari.columns
        ]

        tablo = model_sonuclari[
            gosterilecek_kolonlar
        ].copy()

        tablo = tablo.rename(
            columns={
                "model": "Model",
                "accuracy": "Doğruluk",
                "f1": "F1 Skoru",
                "roc_auc": "ROC-AUC"
            }
        )

        for kolon in [
            "Doğruluk",
            "F1 Skoru",
            "ROC-AUC"
        ]:
            if kolon in tablo.columns:
                tablo[kolon] = (
                    pd.to_numeric(
                        tablo[kolon],
                        errors="coerce"
                    ) * 100
                ).round(2)

        st.dataframe(
            tablo,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Tablodaki değerler, 5 katlı çapraz doğrulama "
            "ortalama sonuçlarıdır. Nihai test sonuçlarıyla "
            "aynı değerlendirme değildir."
        )

        st.markdown("### Modellerin Karşılaştırma Grafiği")

        model_karsilastirma_grafigi_olustur(
            model_sonuclari
        )

    except Exception as hata:
        st.error(
            f"Model karşılaştırma verileri yüklenemedi: {hata}"
        )

    st.markdown("---")

    # =====================================================
    # SINIFLANDIRMA HATA MATRİSİ
    # =====================================================

    st.header("Sınıflandırma Hata Matrisi")

    grafik_goster(
        "nihai_confusion_matrix.png",
        "Karışıklık Matrisi",
        genislik=700
    )

    st.markdown("---")

    # =====================================================
    # ROC VE KESİNLIK-DUYARLILIK EĞRİLERİ
    # =====================================================

    st.header("Sınıflandırma Eğrileri")

    col_roc, col_pr = st.columns(2)

    with col_roc:
        grafik_goster(
            "roc_egrisi.png",
            "ROC Eğrisi"
        )

    with col_pr:
        grafik_goster(
            "precision_recall_egrisi.png",
            "Kesinlik-Duyarlılık Eğrisi"
        )

    st.markdown("---")

    # =====================================================
    # OLASILIK KALİBRASYONU
    # =====================================================

    st.header("Olasılık Kalibrasyonu")

    grafik_goster(
        "karsilasma_agirlikli_kalibrasyon.png",
        "Karşılaşma Ağırlıklı Kalibrasyon",
        genislik=700
    )

    st.info(
        "Modelin ürettiği olasılıklar tahmin değerleridir. "
        "Bunlar, gerçekleşecek maç sonucunun garantisi değildir."
    )

    st.markdown("---")

    # =====================================================
    # GENEL DEĞERLENDİRME
    # =====================================================

    st.header("Genel Değerlendirme")

    st.write(
        """
        Random Forest - 14 Özellik modeli, nihai model
        olarak seçilmiştir.

        Test sonuçlarında duyarlılık değeri, doğruluk ve
        kesinlik değerlerinden daha yüksektir. Bu durum,
        modelin gerçek galibiyetleri yakalama oranının
        doğru galibiyet tahminlerinin oranından daha
        yüksek olduğunu göstermektedir.

        Modelin ROC-AUC değeri, sınıfları ayırt etme
        performansının geliştirilmeye açık olduğunu
        göstermektedir. Sonuçlar gözlemsel veriler
        üzerinde elde edilmiştir ve nedensel bir
        ilişkiyi kanıtlamaz.
        """
    )
