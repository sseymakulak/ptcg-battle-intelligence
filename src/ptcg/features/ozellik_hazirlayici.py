import pandas as pd

HEDEF_KOLONU = "hedef"

KULLANILACAK_OZELLIKLER = [
    "round",
    "turn",
    "kendi_el_sayisi",
    "rakip_el_sayisi",
    "kendi_deste_sayisi",
    "rakip_deste_sayisi",
    "kendi_aktif_sayisi",
    "rakip_aktif_sayisi",
    "kendi_yedek_sayisi",
    "rakip_yedek_sayisi",
    "kendi_zehirli",
    "rakip_zehirli",
    "kendi_uyuyor",
    "rakip_uyuyor",
]


def ozellikleri_ve_hedefi_ayir(veri: pd.DataFrame):
    gerekli_kolonlar = KULLANILACAK_OZELLIKLER + [HEDEF_KOLONU]

    eksik_kolonlar = [
        kolon for kolon in gerekli_kolonlar
        if kolon not in veri.columns
    ]

    if eksik_kolonlar:
        raise ValueError(
            f"Veri setinde eksik kolonlar var: {eksik_kolonlar}"
        )

    ozellikler = veri[KULLANILACAK_OZELLIKLER].copy()
    hedef = veri[HEDEF_KOLONU].copy()

    return ozellikler, hedef
