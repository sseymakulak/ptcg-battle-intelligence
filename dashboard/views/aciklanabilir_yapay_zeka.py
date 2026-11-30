
from pathlib import Path
import html

import pandas as pd
import plotly.express as px
import streamlit as st

from dashboard.config.grafik_tema import grafik_temasi_uygula


# =========================================================
# DOSYA YOLLARI
# =========================================================

PROJE_DIZINI = Path(__file__).resolve().parents[2]

METRIK_DIZINI = PROJE_DIZINI / "reports" / "metrics"
GRAFIK_DIZINI = PROJE_DIZINI / "reports" / "figures"


# =========================================================
# VERİ YÜKLEME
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
    genislik: int = 550
):
    """Mevcut analiz görsellerini ekranda gösterir."""

    grafik_yolu = GRAFIK_DIZINI / dosya_adi

    st.markdown(f"### {baslik}")

    if grafik_yolu.exists():
        st.image(
            str(grafik_yolu),
            width=genislik
        )
    else:
        st.caption(
            f"{dosya_adi} görseli bulunamadı."
        )


# =========================================================
# ÖZELLİK VE DEĞER SÜTUNLARINI BELİRLEME
# =========================================================

def kolonlari_belirle(
    veri: pd.DataFrame,
    tercih_edilen_deger_kolonu: str | None = None
) -> tuple[str | None, str | None]:

    kolonlar = veri.columns.tolist()

    # Özellik isimlerinin bulunduğu sütun
    isim_adaylari = [
        "ozellik",
        "özellik",
        "feature",
        "ozellik_adi",
        "feature_name"
    ]

    isim_kolonu = next(
        (
            kolon for kolon in kolonlar
            if kolon.lower() in isim_adaylari
        ),
        None
    )

    # Öncelikli önem değeri sütunları
    deger_adaylari = [
        tercih_edilen_deger_kolonu,
        "ortalama_shap",
        "ortalama_onem",
        "mean_abs_shap",
        "importance",
        "importance_mean",
        "onem",
        "onem_degeri",
        "mean_importance"
    ]

    deger_adaylari = [
        kolon.lower()
        for kolon in deger_adaylari
        if kolon is not None
    ]

    deger_kolonu = next(
        (
            kolon for kolon in kolonlar
            if kolon.lower() in deger_adaylari
        ),
        None
    )

    # Bilinen bir sütun bulunamazsa sayısal sütunları kontrol et.
    if deger_kolonu is None:

        sayisal_kolonlar = veri.select_dtypes(
            include="number"
        ).columns.tolist()

        sayisal_kolonlar = [
            kolon for kolon in sayisal_kolonlar
            if "sapma" not in kolon.lower()
            and "std" not in kolon.lower()
        ]

        if sayisal_kolonlar:
            deger_kolonu = sayisal_kolonlar[0]

    return isim_kolonu, deger_kolonu


# =========================================================
# ETKİLEŞİMLİ ÖZELLİK ÖNEM GRAFİĞİ
# =========================================================

def ozellik_onem_grafigi_olustur(
    veri: pd.DataFrame,
    baslik: str,
    renk: str,
    deger_etiketi: str = "Önem değeri",
    tercih_edilen_deger_kolonu: str | None = None
):

    if veri.empty:
        st.caption(
            "Gösterilecek analiz verisi bulunamadı."
        )
        return

    isim_kolonu, deger_kolonu = kolonlari_belirle(
        veri,
        tercih_edilen_deger_kolonu
    )

    if isim_kolonu is None or deger_kolonu is None:
        st.caption(
            f"{baslik} grafiği için uygun veri sütunları bulunamadı."
        )
        return

    grafik_verisi = veri[
        [isim_kolonu, deger_kolonu]
    ].copy()

    grafik_verisi[deger_kolonu] = pd.to_numeric(
        grafik_verisi[deger_kolonu],
        errors="coerce"
    )

    grafik_verisi = grafik_verisi.dropna()

    grafik_verisi = grafik_verisi.sort_values(
        by=deger_kolonu,
        ascending=True
    )

    if grafik_verisi.empty:
        st.caption(
            "Grafik oluşturmak için geçerli veri bulunamadı."
        )
        return

    fig = px.bar(
        grafik_verisi,
        x=deger_kolonu,
        y=isim_kolonu,
        orientation="h",
        text=deger_kolonu,
        color_discrete_sequence=[renk],
        labels={
            isim_kolonu: "Özellik",
            deger_kolonu: deger_etiketi
        }
    )

    fig.update_traces(
        texttemplate="%{text:.4f}",
        textposition="outside",
        cliponaxis=False
    )

    fig.update_layout(
        title=baslik,
        height=max(
            350,
            len(grafik_verisi) * 38
        ),
        xaxis_title=deger_etiketi,
        yaxis_title="",
        margin=dict(
            l=30,
            r=75,
            t=65,
            b=45
        )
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
# ÖZEL TASARIMLI ANALİZ TABLOSU
# =========================================================

def analiz_tablosu_goster(
    veri: pd.DataFrame
):
    """Analiz sonuçlarını ortalanmış HTML tablosunda gösterir."""

    if veri.empty:
        st.caption(
            "Gösterilecek analiz verisi bulunamadı."
        )
        return

    # Tablo başlıklarını oluştur.
    basliklar = "".join(
        f"<th>{html.escape(str(kolon))}</th>"
        for kolon in veri.columns
    )

    # Tablo satırlarını oluştur.
    satirlar = []

    for _, satir in veri.iterrows():

        hucreler = []

        for kolon in veri.columns:

            deger = satir[kolon]

            if pd.isna(deger):
                gorunen_deger = "—"

            elif pd.api.types.is_numeric_dtype(veri[kolon]):
                gorunen_deger = f"{float(deger):.4f}"

            else:
                gorunen_deger = html.escape(
                    str(deger)
                )

            hucreler.append(
                f"<td>{gorunen_deger}</td>"
            )

        satirlar.append(
            "<tr>" + "".join(hucreler) + "</tr>"
        )

    tablo_satirlari = "".join(satirlar)

    # Özel tablo tasarımı.
    tablo_html = f"""
    <style>
        .analiz-tablo-kapsayici {{
            width: 100%;
            overflow: hidden;
            border: 1px solid #26334D;
            border-radius: 12px;
            margin-top: 8px;
            margin-bottom: 12px;
        }}

        .analiz-tablo {{
            width: 100%;
            border-collapse: collapse;
            table-layout: fixed;
            background-color: #111A2E;
        }}

        .analiz-tablo th {{
            background-color: #1A2440;
            color: #E5E7EB;
            font-size: 14px;
            font-weight: 600;
            text-align: center;
            padding: 15px 12px;
            border-bottom: 1px solid #35415C;
        }}

        .analiz-tablo td {{
            color: #DCE4F2;
            font-size: 14px;
            text-align: center;
            vertical-align: middle;
            padding: 13px 12px;
            border-bottom: 1px solid #26334D;
            overflow-wrap: anywhere;
        }}

        .analiz-tablo tr:nth-child(even) {{
            background-color: #151F35;
        }}

        .analiz-tablo tr:nth-child(odd) {{
            background-color: #111A2E;
        }}

        .analiz-tablo tr:last-child td {{
            border-bottom: none;
        }}

        .analiz-tablo tbody tr:hover {{
            background-color: #202D49;
        }}
    </style>

    <div class="analiz-tablo-kapsayici">
        <table class="analiz-tablo">
            <thead>
                <tr>
                    {basliklar}
                </tr>
            </thead>
            <tbody>
                {tablo_satirlari}
            </tbody>
        </table>
    </div>
    """

    st.markdown(
        tablo_html,
        unsafe_allow_html=True
    )


# =========================================================
# AÇIKLANABİLİR YAPAY ZEKA SAYFASI
# =========================================================

def aciklanabilir_yapay_zeka_goster():

    st.title("Açıklanabilir Yapay Zekâ")

    st.markdown(
        """
        Bu bölümde Random Forest modelinin tahminlerini
        hangi özelliklerin etkilediği incelenmektedir.

        SHAP, Permutation Importance ve modelin kendi
        özellik önem değerleri kullanılarak modelin
        karar mekanizması farklı açılardan değerlendirilir.
        """
    )

    st.markdown("---")

    # =====================================================
    # SHAP ANALİZİ
    # =====================================================

    st.header("SHAP Analizi")

    st.write(
        """
        SHAP (SHapley Additive exPlanations), modelin
        tahminlerinde her bir özelliğin katkısını incelemek
        için kullanılan bir açıklanabilir yapay zekâ yöntemidir.

        Ortalama mutlak SHAP değeri, bir özelliğin model
        çıktısı üzerindeki ortalama etki büyüklüğünü gösterir.
        Ancak bu değer, etkinin olumlu veya olumsuz yönünü
        tek başına açıklamaz.
        """
    )

    col1, col2 = st.columns(2)

    with col1:
        grafik_goster(
            "shap_ozellik_onemleri.png",
            "SHAP Özellik Önemleri",
            genislik=550
        )

    with col2:
        grafik_goster(
            "shap_ozellik_etkileri.png",
            "SHAP Özellik Etkileri",
            genislik=550
        )

    st.markdown("---")

    # =====================================================
    # SHAP SAYISAL SONUÇLARI
    # =====================================================

    st.header("SHAP Özellik Önem Tablosu")

    try:

        shap_verisi = csv_yukle(
            "shap_onemleri.csv"
        )

        analiz_tablosu_goster(
            shap_verisi
        )

        st.caption(
            "Değerler, özelliklerin ortalama mutlak SHAP "
            "etkisini gösterir. Etkinin yönünü belirtmez."
        )

        ozellik_onem_grafigi_olustur(
            shap_verisi,
            "SHAP Özellik Önem Dağılımı",
            "#8B5CF6",
            "Ortalama Mutlak SHAP Değeri",
            "ortalama_shap"
        )

    except Exception as hata:

        st.error(
            f"SHAP verileri yüklenirken hata oluştu: {hata}"
        )

    st.markdown("---")

    # =====================================================
    # PERMUTATION IMPORTANCE
    # =====================================================

    st.header("Permutation Importance")

    st.write(
        """
        Permutation Importance, bir özelliğin değerleri
        karıştırıldığında model performansının ne kadar
        değiştiğini ölçer.

        Performanstaki düşüşün büyüklüğü, ilgili özelliğin
        model tahminleri açısından taşıdığı öneme ilişkin
        bilgi verir.
        """
    )

    try:

        permutation_verisi = csv_yukle(
            "permutation_onemleri.csv"
        )

        analiz_tablosu_goster(
            permutation_verisi
        )

        ozellik_onem_grafigi_olustur(
            permutation_verisi,
            "Permutation Importance Dağılımı",
            "#22D3EE",
            "Ortalama Önem Değeri",
            "ortalama_onem"
        )

    except Exception as hata:

        st.error(
            f"Permutation Importance verileri yüklenirken "
            f"hata oluştu: {hata}"
        )

    st.markdown("---")

    # =====================================================
    # RANDOM FOREST ÖZELLİK ÖNEMLERİ
    # =====================================================

    st.header("Random Forest Özellik Önemleri")

    st.write(
        """
        Random Forest modeli, karar ağaçlarının oluşturulması
        sırasında özelliklerin tahminlerdeki katkısını
        hesaplayabilir.

        Bu bölümde modelin kendi özellik önem sıralaması
        incelenmektedir.
        """
    )

    try:

        model_onem_verisi = csv_yukle(
            "ozellik_onemleri.csv"
        )

        analiz_tablosu_goster(
            model_onem_verisi
        )

        ozellik_onem_grafigi_olustur(
            model_onem_verisi,
            "Random Forest Özellik Önem Dağılımı",
            "#3B82F6",
            "Önem Değeri"
        )

    except Exception as hata:

        st.error(
            f"Model özellik önemleri yüklenirken hata oluştu: {hata}"
        )

    st.markdown("---")

    # =====================================================
    # GENEL DEĞERLENDİRME
    # =====================================================

    st.header("Genel Değerlendirme")

    st.write(
        """
        Üç analiz yöntemi, modelin öğrendiği ilişkileri
        farklı yaklaşımlarla değerlendirmektedir:

        - **SHAP:** Özelliklerin model tahminlerine katkısını inceler.
        - **Permutation Importance:** Özellik değerleri
          karıştırıldığında model performansındaki değişimi ölçer.
        - **Random Forest Özellik Önemleri:** Modelin karar
          ağaçlarından elde edilen önem değerlerini gösterir.

        Analiz sonuçlarında rakibin yedek Pokémon sayısı,
        kendi yedek Pokémon sayısı, deste sayıları,
        rakibin elindeki kart sayısı ve tur bilgisi öne çıkan
        özellikler arasındadır.

        Bu sonuçlar modelin öğrendiği istatistiksel ilişkileri
        açıklar. Özelliklerin oyun sonucuna doğrudan neden
        olduğunu kanıtlamaz.
        """
    )
