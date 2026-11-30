
import plotly.graph_objects as go


# =========================================================
# POKEMIND AI - GRAFIK RENK PALETI
# =========================================================

ARKA_PLAN = "#0B1020"
GRAFIK_ARKA_PLAN = "#111A2E"
KART_RENGI = "#1A2440"

MOR = "#8B5CF6"
MAVI = "#3B82F6"
TURKUAZ = "#22D3EE"
YESIL = "#34D399"
TURUNCU = "#F59E0B"
KIRMIZI = "#F87171"

METIN = "#E5E7EB"
IKINCIL_METIN = "#94A3B8"
IZ_CIZGISI = "#26334D"


# =========================================================
# ORTAK PLOTLY TEMASI
# =========================================================

def grafik_temasi_uygula(fig: go.Figure) -> go.Figure:
    fig.update_layout(
        template="plotly_dark",

        paper_bgcolor=ARKA_PLAN,
        plot_bgcolor=GRAFIK_ARKA_PLAN,

        font=dict(
            family="Inter, Arial, sans-serif",
            size=13,
            color=METIN
        ),

        title=dict(
            font=dict(
                size=19,
                color=METIN
            ),
            x=0.02,
            xanchor="left"
        ),

        legend=dict(
            bgcolor="rgba(17, 26, 46, 0.75)",
            borderwidth=0,
            font=dict(color=IKINCIL_METIN)
        ),

        margin=dict(
            l=45,
            r=25,
            t=65,
            b=45
        ),

        hoverlabel=dict(
            bgcolor=KART_RENGI,
            font_color=METIN,
            bordercolor=MOR
        )
    )

    fig.update_xaxes(
        showgrid=False,
        zeroline=False,
        color=IKINCIL_METIN,
        linecolor=IZ_CIZGISI
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor=IZ_CIZGISI,
        zeroline=False,
        color=IKINCIL_METIN
    )

    return fig
