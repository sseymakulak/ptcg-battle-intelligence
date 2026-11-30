
import pandas as pd
import streamlit as st

from dashboard.components.kpi_kartlari import kpi_kartlarini_goster

from dashboard.components.grafikler import (
    karsilasma_sonuclari_grafigi,
    karsilasma_adim_dagilimi_grafigi
)

from dashboard.services.dashboard_veri_servisi import (
    karsilasma_uzunluklarini_getir
)


def genel_bakis_goster() -> None:
    """
    PokéMind AI genel bakış sayfasını oluşturur.
    """

    # =====================================================
    # SAYFA BAŞLIĞI
    # =====================================================

    st.title("⚡ PokéMind AI")
    st.subheader("Pokémon TCG Battle Intelligence")

    st.markdown(
        "Pokémon TCG karşılaşmalarını veri analizi, "
        "makine öğrenmesi ve açıklanabilir yapay zekâ "
        "yöntemleriyle inceleyen analiz platformu."
    )

    # =====================================================
    # KARŞILAMA ALANI
    # =====================================================

    st.markdown(
        """
        <div class="welcome-card">
            <h2>Battle Intelligence Center</h2>
            <p>
                Karşılaşma verilerini keşfet, oyuncu davranışlarını incele
                ve makine öğrenmesi modelleriyle kazanma olasılıklarını analiz et.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # =====================================================
    # KPI KARTLARI
    # =====================================================

    kpi_kartlarini_goster()

    # =====================================================
    # KARŞILAŞMA SONUÇLARI
    # =====================================================

    st.markdown("---")
    st.markdown("## Karşılaşma Sonuçları")

    sonuc_verisi = pd.DataFrame({
        "Sonuç": [
            "Galibiyet",
            "Mağlubiyet",
            "Özel Sonuç"
        ],
        "Adet": [
            868,
            851,
            1
        ]
    })

    col_grafik, col_bilgi = st.columns([1.4, 1])

    with col_grafik:

        karsilasma_sonuclari_grafigi(sonuc_verisi)

    with col_bilgi:

        st.markdown("### Oyuncu 0 Sonuçları")

        st.metric(
            label="Galibiyet",
            value="868"
        )

        st.caption("Toplam karşılaşmaların %50,49'u")

        st.metric(
            label="Mağlubiyet",
            value="851"
        )

        st.caption("Toplam karşılaşmaların %49,51'i")

        st.markdown(
            """
            <div style="
                background: #17213A;
                border: 1px solid #F59E0B;
                border-radius: 12px;
                padding: 16px;
                margin-top: 20px;
            ">
                <div style="
                    color: #FBBF24;
                    font-weight: 700;
                    margin-bottom: 8px;
                ">
                    Özel Sonuç
                </div>
                <div style="color: #CBD5E1; line-height: 1.6;">
                    1 karşılaşmada (0, 0) özel sonucu elde edilmiştir.
                    Bu karşılaşma ikili sınıflandırma analizine
                    dâhil edilmemiştir.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    # =====================================================
    # KARŞILAŞMA UZUNLUĞU ANALİZİ
    # =====================================================

    st.markdown("---")
    st.markdown("## Karşılaşma Uzunluğu Analizi")

    try:

        uzunluk_verisi = karsilasma_uzunluklarini_getir()

        if uzunluk_verisi.empty:

            st.warning(
                "Karşılaşma uzunluğu verisi bulunamadı."
            )

        else:

            col_istatistik, col_dagilim = st.columns([1, 1.5])

            # Temel istatistikler
            with col_istatistik:

                st.markdown("### Temel İstatistikler")

                st.metric(
                    "Ortalama Adım",
                    f"{uzunluk_verisi['steps'].mean():.2f}"
                )

                st.metric(
                    "Medyan Adım",
                    f"{uzunluk_verisi['steps'].median():.0f}"
                )

                st.metric(
                    "En Uzun Karşılaşma",
                    f"{uzunluk_verisi['steps'].max():.0f}"
                )

                st.metric(
                    "En Kısa Karşılaşma",
                    f"{uzunluk_verisi['steps'].min():.0f}"
                )

            # Adım dağılım grafiği
            with col_dagilim:

                karsilasma_adim_dagilimi_grafigi(
                    uzunluk_verisi
                )

    except Exception as hata:

        st.error(
            f"Karşılaşma verileri yüklenemedi: {hata}"
        )
