
import streamlit as st


def tema_uygula():
    """
    PokéMind AI dashboard temasini uygular.
    """

    st.markdown("""
    <style>
        .stApp {
            background-color: #0B1020;
            color: #F1F5F9;
        }

        header[data-testid="stHeader"] {
            background-color: #0B1020;
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 3rem;
            max-width: 1450px;
        }

        section[data-testid="stSidebar"] {
            background-color: #11182B;
            border-right: 1px solid #26314D;
        }

        section[data-testid="stSidebar"] * {
            color: #E2E8F0;
        }

        h1, h2, h3 {
            color: #F8FAFC !important;
        }

        p {
            color: #AAB6CC;
        }

        div[role="radiogroup"] label {
            background-color: #17213A;
            padding: 12px 15px;
            border-radius: 9px;
            margin-bottom: 8px;
            border: 1px solid transparent;
        }

        div[role="radiogroup"] label:hover {
            border-color: #8B5CF6;
            background-color: #202B49;
        }

        hr {
            border-color: #26314D;
        }

        .welcome-card {
            background: linear-gradient(135deg, #17213A, #25204A);
            border: 1px solid #493B82;
            border-radius: 16px;
            padding: 30px;
            margin-top: 20px;
        }

        .welcome-card h2 {
            color: #C4B5FD !important;
            margin-bottom: 12px;
        }

        .welcome-card p {
            color: #CBD5E1;
            font-size: 16px;
            line-height: 1.7;
        }

        .brand-text {
            font-size: 25px;
            font-weight: 800;
            color: #FFFFFF;
            margin-bottom: 4px;
        }

        .brand-subtitle {
            color: #94A3B8;
            font-size: 12px;
            letter-spacing: 1px;
        }

        .kpi-card {
            background: linear-gradient(145deg, #17213A, #202B49);
            border: 1px solid #344365;
            border-radius: 14px;
            padding: 22px;
            min-height: 125px;
        }

        .kpi-title {
            color: #94A3B8;
            font-size: 14px;
        }

        .kpi-value {
            color: #C4B5FD;
            font-size: 30px;
            font-weight: 800;
            margin-top: 12px;
        }

        div[data-testid="stMetric"] {
            background-color: #17213A;
            border: 1px solid #344365;
            border-radius: 12px;
            padding: 15px;
        }

        div[data-testid="stMetricLabel"] {
            color: #94A3B8;
        }

        div[data-testid="stMetricValue"] {
            color: #C4B5FD;
        }
    </style>
    """, unsafe_allow_html=True)
