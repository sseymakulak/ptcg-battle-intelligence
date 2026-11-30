
import sys
from pathlib import Path

import streamlit as st

# =========================================================
# PROJE VE KAYNAK KOD DIZINLERI
# =========================================================

PROJE_DIZINI = Path(__file__).resolve().parent.parent
KAYNAK_DIZINI = PROJE_DIZINI / "src"

# Proje kok dizinini Python arama yollarina ekle
if str(PROJE_DIZINI) not in sys.path:
    sys.path.insert(0, str(PROJE_DIZINI))

# src klasorunu Python arama yollarina ekle
if str(KAYNAK_DIZINI) not in sys.path:
    sys.path.insert(0, str(KAYNAK_DIZINI))


# =========================================================
# SAYFA AYARLARI VE TEMA
# =========================================================

from dashboard.config.sayfa_ayarlari import sayfa_ayarlari_yap
from dashboard.config.tema import tema_uygula


# =========================================================
# BILESENLER
# =========================================================

from dashboard.components.yan_menu import yan_menu_goster


# =========================================================
# SAYFA MODULLERI
# =========================================================

from dashboard.views.genel_bakis import genel_bakis_goster
from dashboard.views.karsilasma_analizi import karsilasma_analizi_goster
from dashboard.views.kazanma_tahmini import kazanma_tahmini_goster
from dashboard.views.model_performansi import model_performansi_goster
from dashboard.views.aciklanabilir_yapay_zeka import (
    aciklanabilir_yapay_zeka_goster
)


# =========================================================
# UYGULAMA BASLANGICI
# =========================================================

sayfa_ayarlari_yap()
tema_uygula()


# =========================================================
# SOL NAVIGASYON MENUSU
# =========================================================

secilen_sayfa = yan_menu_goster()


# =========================================================
# SAYFA YONLENDIRME
# =========================================================

if secilen_sayfa == "Genel Bakış":

    genel_bakis_goster()


elif secilen_sayfa == "Karşılaşma Analizi":

    karsilasma_analizi_goster()


elif secilen_sayfa == "Kazanma Tahmini":

    kazanma_tahmini_goster()


elif secilen_sayfa == "Model Performansı":

    model_performansi_goster()


elif secilen_sayfa == "Açıklanabilir Yapay Zekâ":

    aciklanabilir_yapay_zeka_goster()
