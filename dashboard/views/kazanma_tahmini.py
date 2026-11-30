
import streamlit as st

from ptcg.models.tahmin_edici import tek_tahmin_yap


def kazanma_tahmini_goster() -> None:
    """
    Kullanıcı girdileriyle Random Forest kazanma tahmini yapar.
    """

    st.title("Kazanma Tahmini")

    st.markdown(
        "Oyun durumunu belirle ve eğitilmiş makine öğrenmesi "
        "modelinin tahmin sonuçlarını incele."
    )

    st.markdown("---")

    st.markdown("## Oyun Durumu")

    with st.form("kazanma_tahmin_formu"):

        # =================================================
        # TUR BİLGİLERİ
        # =================================================

        st.markdown("### Tur Bilgileri")

        col_1, col_2 = st.columns(2)

        with col_1:
            round_sayisi = st.number_input(
                "Tur Numarası",
                min_value=0,
                value=1,
                step=1
            )

        with col_2:
            turn_sayisi = st.number_input(
                "Sıra Numarası",
                min_value=0,
                value=1,
                step=1
            )

        st.markdown("---")

        # =================================================
        # EL VE DESTE BİLGİLERİ
        # =================================================

        st.markdown("### El ve Deste Durumu")

        col_1, col_2 = st.columns(2)

        with col_1:

            kendi_el = st.number_input(
                "Elinizdeki Kart Sayısı",
                min_value=0,
                value=7,
                step=1
            )

            kendi_deste = st.number_input(
                "Destenizdeki Kart Sayısı",
                min_value=0,
                value=53,
                step=1
            )

        with col_2:

            rakip_el = st.number_input(
                "Rakibin Elindeki Kart Sayısı",
                min_value=0,
                value=7,
                step=1
            )

            rakip_deste = st.number_input(
                "Rakibin Destesindeki Kart Sayısı",
                min_value=0,
                value=53,
                step=1
            )

        st.markdown("---")

        # =================================================
        # POKÉMON BİLGİLERİ
        # =================================================

        st.markdown("### Pokémon Durumu")

        col_1, col_2 = st.columns(2)

        with col_1:

            kendi_aktif = st.number_input(
                "Kendi Aktif Pokémon Sayınız",
                min_value=0,
                value=1,
                step=1
            )

            kendi_yedek = st.number_input(
                "Kendi Yedek Pokémon Sayınız",
                min_value=0,
                value=0,
                step=1
            )

        with col_2:

            rakip_aktif = st.number_input(
                "Rakibin Aktif Pokémon Sayısı",
                min_value=0,
                value=1,
                step=1
            )

            rakip_yedek = st.number_input(
                "Rakibin Yedek Pokémon Sayısı",
                min_value=0,
                value=0,
                step=1
            )

        st.markdown("---")

        # =================================================
        # POKÉMON DURUM ETKİLERİ
        # =================================================

        st.markdown("### Pokémon Durum Etkileri")

        col_1, col_2 = st.columns(2)

        with col_1:

            st.markdown("**Kendi Pokémonlarınız**")

            kendi_zehirli = st.checkbox(
                "Pokémon'um zehirli",
                value=False
            )

            kendi_uyuyor = st.checkbox(
                "Pokémon'um uyuyor",
                value=False
            )

        with col_2:

            st.markdown("**Rakibin Pokémonları**")

            rakip_zehirli = st.checkbox(
                "Rakibin Pokémon'u zehirli",
                value=False
            )

            rakip_uyuyor = st.checkbox(
                "Rakibin Pokémon'u uyuyor",
                value=False
            )

        st.markdown("---")

        tahmin_butonu = st.form_submit_button(
            "Kazanma Tahmini Yap",
            type="primary",
            use_container_width=True
        )

    # =====================================================
    # TAHMİN İŞLEMİ
    # =====================================================

    if tahmin_butonu:

        oyun_durumu = {
            "round": round_sayisi,
            "turn": turn_sayisi,

            "kendi_el_sayisi": kendi_el,
            "rakip_el_sayisi": rakip_el,

            "kendi_deste_sayisi": kendi_deste,
            "rakip_deste_sayisi": rakip_deste,

            "kendi_aktif_sayisi": kendi_aktif,
            "rakip_aktif_sayisi": rakip_aktif,

            "kendi_yedek_sayisi": kendi_yedek,
            "rakip_yedek_sayisi": rakip_yedek,

            "kendi_zehirli": int(kendi_zehirli),
            "rakip_zehirli": int(rakip_zehirli),

            "kendi_uyuyor": int(kendi_uyuyor),
            "rakip_uyuyor": int(rakip_uyuyor)
        }

        try:

            sonuc = tek_tahmin_yap(oyun_durumu)

            kazanma_olasiligi = sonuc["kazanma_olasiligi"]
            kaybetme_olasiligi = sonuc["kaybetme_olasiligi"]

            st.markdown("---")
            st.markdown("## Tahmin Sonucu")

            col_1, col_2 = st.columns(2)

            with col_1:
                st.metric(
                    "Galibiyet Sınıfı Tahmin Skoru",
                    f"%{kazanma_olasiligi * 100:.2f}"
                )

            with col_2:
                st.metric(
                    "Mağlubiyet Sınıfı Tahmin Skoru",
                    f"%{kaybetme_olasiligi * 100:.2f}"
                )

            if sonuc["tahmin"] == 1:

                st.success(
                    "Model, bu oyun durumu için "
                    "galibiyet sınıfını tahmin etti."
                )

            else:

                st.warning(
                    "Model, bu oyun durumu için "
                    "mağlubiyet sınıfını tahmin etti."
                )

            st.progress(
                float(kazanma_olasiligi),
                text="Galibiyet sınıfı tahmin skoru"
            )

            st.caption(
                "Gösterilen değerler modelin tahmin skorlarıdır. "
                "Gerçekleşecek oyun sonucunu garanti etmez ve "
                "kalibre edilmiş kazanma olasılığı olarak "
                "değerlendirilmemelidir."
            )

        except Exception as hata:

            st.error(
                f"Tahmin işlemi sırasında hata oluştu: {hata}"
            )
