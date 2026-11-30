
import pandas as pd
import plotly.express as px
import streamlit as st

from dashboard.services.dashboard_veri_servisi import (
    karsilasma_ozetlerini_getir
)


def sayi_formatla(deger: int) -> str:
    """Sayıları Türkçe binlik ayırıcıyla biçimlendirir."""
    return f"{deger:,}".replace(",", ".")


def karsilasma_analizi_goster() -> None:
    """
    Karşılaşma analiz sayfasını oluşturur.
    """

    st.title("Karşılaşma Analizi")

    st.markdown(
        "Pokémon TCG karşılaşmalarının uzunluklarını, "
        "sonuçlarını ve dağılımlarını detaylı olarak incele."
    )

    st.markdown("---")

    # =====================================================
    # VERİYİ YÜKLE
    # =====================================================

    try:
        veri = karsilasma_ozetlerini_getir()

    except Exception as hata:
        st.error(
            f"Karşılaşma verileri yüklenemedi: {hata}"
        )
        return

    if veri.empty:
        st.warning(
            "Analiz edilecek karşılaşma bulunamadı."
        )
        return

    # =====================================================
    # VERİ HAZIRLIĞI
    # =====================================================

    veri["adim_sayisi"] = pd.to_numeric(
        veri["adim_sayisi"],
        errors="coerce"
    )

    veri["odul_oyuncu_0"] = pd.to_numeric(
        veri["odul_oyuncu_0"],
        errors="coerce"
    )

    veri = veri.dropna(
        subset=["adim_sayisi", "odul_oyuncu_0"]
    ).copy()

    veri["sonuc"] = veri["odul_oyuncu_0"].map({
        1: "Galibiyet",
        -1: "Mağlubiyet",
        0: "Özel Sonuç"
    }).fillna("Bilinmeyen")

    if veri.empty:
        st.warning(
            "Geçerli analiz verisi bulunamadı."
        )
        return

    # =====================================================
    # FİLTRELER
    # =====================================================

    st.markdown("## Analiz Filtreleri")

    min_adim = int(veri["adim_sayisi"].min())
    max_adim = int(veri["adim_sayisi"].max())

    col_filtre_1, col_filtre_2 = st.columns(2)

    with col_filtre_1:
        adim_araligi = st.slider(
            "Karşılaşma adım aralığı",
            min_value=min_adim,
            max_value=max_adim,
            value=(min_adim, max_adim)
        )

    with col_filtre_2:
        sonuc_secimi = st.multiselect(
            "Karşılaşma sonucu",
            options=[
                "Galibiyet",
                "Mağlubiyet",
                "Özel Sonuç",
                "Bilinmeyen"
            ],
            default=[
                "Galibiyet",
                "Mağlubiyet",
                "Özel Sonuç"
            ]
        )

    filtreli_veri = veri[
        veri["adim_sayisi"].between(
            adim_araligi[0],
            adim_araligi[1]
        )
        & veri["sonuc"].isin(sonuc_secimi)
    ].copy()

    st.markdown("---")

    if filtreli_veri.empty:
        st.info(
            "Seçilen filtrelere uygun karşılaşma bulunamadı."
        )
        return

    # =====================================================
    # ÖZET METRİKLER
    # =====================================================

    st.markdown("## Karşılaşma Özetleri")

    toplam = len(filtreli_veri)

    galibiyet = int(
        (filtreli_veri["sonuc"] == "Galibiyet").sum()
    )

    maglubiyet = int(
        (filtreli_veri["sonuc"] == "Mağlubiyet").sum()
    )

    ozel_sonuc = int(
        (filtreli_veri["sonuc"] == "Özel Sonuç").sum()
    )

    col_1, col_2, col_3, col_4 = st.columns(4)

    col_1.metric(
        "Toplam Karşılaşma",
        sayi_formatla(toplam)
    )

    col_2.metric(
        "Galibiyet",
        sayi_formatla(galibiyet)
    )

    col_3.metric(
        "Mağlubiyet",
        sayi_formatla(maglubiyet)
    )

    col_4.metric(
        "Özel Sonuç",
        sayi_formatla(ozel_sonuc)
    )

    st.markdown("---")

    # =====================================================
    # KARŞILAŞMA UZUNLUĞU DAĞILIMI
    # =====================================================

    st.markdown("## Karşılaşma Uzunluğu Dağılımı")

    col_grafik_1, col_grafik_2 = st.columns(2)

    with col_grafik_1:

        fig_dagilim = px.histogram(
            filtreli_veri,
            x="adim_sayisi",
            color="sonuc",
            nbins=30,
            title="Sonuca Göre Adım Dağılımı",
            labels={
                "adim_sayisi": "Adım Sayısı",
                "count": "Karşılaşma Sayısı",
                "sonuc": "Karşılaşma Sonucu"
            },
            color_discrete_map={
                "Galibiyet": "#8B5CF6",
                "Mağlubiyet": "#3B82F6",
                "Özel Sonuç": "#F59E0B",
                "Bilinmeyen": "#94A3B8"
            }
        )

        fig_dagilim.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            title_font_color="#F8FAFC",
            height=400
        )

        st.plotly_chart(
            fig_dagilim,
            use_container_width=True
        )

    with col_grafik_2:

        fig_kutu = px.box(
            filtreli_veri,
            x="sonuc",
            y="adim_sayisi",
            color="sonuc",
            title="Sonuca Göre Karşılaşma Uzunluğu",
            labels={
                "sonuc": "Karşılaşma Sonucu",
                "adim_sayisi": "Adım Sayısı"
            },
            color_discrete_map={
                "Galibiyet": "#8B5CF6",
                "Mağlubiyet": "#3B82F6",
                "Özel Sonuç": "#F59E0B",
                "Bilinmeyen": "#94A3B8"
            }
        )

        fig_kutu.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            title_font_color="#F8FAFC",
            height=400,
            showlegend=False
        )

        st.plotly_chart(
            fig_kutu,
            use_container_width=True
        )

    # =====================================================
    # DETAYLI İSTATİSTİKLER
    # =====================================================

    st.markdown("---")
    st.markdown("## Sonuca Göre Temel İstatistikler")

    istatistikler = (
        filtreli_veri
        .groupby("sonuc")["adim_sayisi"]
        .agg(
            Karsilasma_Sayisi="count",
            Ortalama_Adim="mean",
            Medyan_Adim="median",
            Minimum_Adim="min",
            Maksimum_Adim="max"
        )
        .reset_index()
    )

    istatistikler = istatistikler.rename(
        columns={
            "sonuc": "Karşılaşma Sonucu",
            "Karsilasma_Sayisi": "Karşılaşma Sayısı",
            "Ortalama_Adim": "Ortalama Adım",
            "Medyan_Adim": "Medyan Adım",
            "Minimum_Adim": "En Az Adım",
            "Maksimum_Adim": "En Fazla Adım"
        }
    )

    st.dataframe(
        istatistikler,
        use_container_width=True,
        hide_index=True
    )

    # =====================================================
    # KARŞILAŞMA TABLOSU
    # =====================================================

    st.markdown("---")
    st.markdown("## Karşılaşma Kayıtları")

    gosterilecek_kolonlar = [
        "karsilasma_id",
        "adim_sayisi",
        "sonuc",
        "odul_oyuncu_0",
        "odul_oyuncu_1"
    ]

    tablo_verisi = filtreli_veri[
        gosterilecek_kolonlar
    ].copy()

    tablo_verisi = tablo_verisi.rename(
        columns={
            "karsilasma_id": "Karşılaşma ID",
            "adim_sayisi": "Adım Sayısı",
            "sonuc": "Oyuncu 0 Sonucu",
            "odul_oyuncu_0": "Oyuncu 0 Ödülü",
            "odul_oyuncu_1": "Oyuncu 1 Ödülü"
        }
    )

    st.dataframe(
        tablo_verisi,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        f"Filtrelere uygun {sayi_formatla(len(tablo_verisi))} "
        "karşılaşma listeleniyor."
    )
