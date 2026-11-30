
import streamlit as st


def kpi_kartlarini_goster() -> None:
    """
    Dashboard ana sayfasındaki KPI kartlarını oluşturur.
    """

    st.markdown("## Veri Setine Genel Bakış")

    kpi_verileri = [
        {
            "baslik": "Toplam Karşılaşma",
            "deger": "1.720"
        },
        {
            "baslik": "Analiz Edilen Karşılaşma",
            "deger": "1.719"
        },
        {
            "baslik": "Özellik Gözlemi",
            "deger": "730.744"
        },
        {
            "baslik": "Ortalama Adım",
            "deger": "427,15"
        }
    ]

    sutunlar = st.columns(4)

    kpi_sablonu = """
    <div class="kpi-card">
        <div class="kpi-title">{baslik}</div>
        <div class="kpi-value">{deger}</div>
    </div>
    """

    for sutun, kpi in zip(sutunlar, kpi_verileri):

        with sutun:
            st.markdown(
                kpi_sablonu.format(
                    baslik=kpi["baslik"],
                    deger=kpi["deger"]
                ),
                unsafe_allow_html=True
            )
