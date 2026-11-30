
import streamlit as st


def sayfa_ayarlari_yap():
    """
    Streamlit uygulamasının genel sayfa ayarlarını yapar.
    """

    st.set_page_config(
        page_title="PokéMind AI | Battle Intelligence",
        page_icon="⚡",
        layout="wide",
        initial_sidebar_state="expanded"
    )
