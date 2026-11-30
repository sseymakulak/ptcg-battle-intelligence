
import streamlit as st


def yan_menu_goster() -> str:
    """
    Uygulamanın sol navigasyon menüsünü oluşturur.

    Returns:
        str: Kullanıcı tarafından seçilen sayfanın adı.
    """

    sayfalar = [
        "Genel Bakış",
        "Karşılaşma Analizi",
        "Kazanma Tahmini",
        "Model Performansı",
        "Açıklanabilir Yapay Zekâ"
    ]

    with st.sidebar:

        # Marka alanı
        st.markdown(
            """
            <div style="padding: 10px 0 20px 0;">
                <div class="brand-text">⚡ PokéMind AI</div>
                <div class="brand-subtitle">BATTLE INTELLIGENCE</div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.divider()

        # Navigasyon menüsü
        st.markdown("### Navigasyon")

        secilen_sayfa = st.radio(
            "Sayfa seç",
            options=sayfalar,
            index=0,
            label_visibility="collapsed"
        )

        st.divider()

        # Alt bilgi
        st.caption("POKÉMON TCG ANALİTİĞİ")
        st.caption("Makine Öğrenmesi • XAI • Veri Bilimi")

    return secilen_sayfa
