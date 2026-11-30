
import pandas as pd
import plotly.express as px
import streamlit as st


# =========================================================
# KARŞILAŞMA SONUÇLARI GRAFİĞİ
# =========================================================

def karsilasma_sonuclari_grafigi(
    sonuc_verisi: pd.DataFrame
) -> None:
    """
    Karşılaşma sonuçlarını halka grafik olarak gösterir.
    """

    fig = px.pie(
        sonuc_verisi,
        names="Sonuç",
        values="Adet",
        hole=0.65,
        color="Sonuç",
        color_discrete_map={
            "Galibiyet": "#8B5CF6",
            "Mağlubiyet": "#3B82F6",
            "Özel Sonuç": "#F59E0B"
        }
    )

    fig.update_traces(
        textposition="outside",
        textinfo="label+percent",
        marker=dict(
            line=dict(
                color="#0B1020",
                width=3
            )
        )
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#E2E8F0",
        showlegend=False,
        margin=dict(
            t=30,
            b=30,
            l=30,
            r=30
        ),
        height=380
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =========================================================
# KARŞILAŞMA ADIM DAĞILIMI GRAFİĞİ
# =========================================================

def karsilasma_adim_dagilimi_grafigi(
    uzunluk_verisi: pd.DataFrame
) -> None:
    """
    Karşılaşma adım sayılarının dağılımını histogram olarak gösterir.
    """

    fig = px.histogram(
        uzunluk_verisi,
        x="steps",
        nbins=30,
        title="Karşılaşma Adım Dağılımı",
        labels={
            "steps": "Adım Sayısı",
            "count": "Karşılaşma Sayısı"
        }
    )

    fig.update_traces(
        marker_color="#8B5CF6",
        marker_line_color="#0B1020",
        marker_line_width=1
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#E2E8F0",
        title_font_color="#F8FAFC",
        xaxis=dict(
            gridcolor="#26314D",
            title="Adım Sayısı"
        ),
        yaxis=dict(
            gridcolor="#26314D",
            title="Karşılaşma Sayısı"
        ),
        height=400
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
