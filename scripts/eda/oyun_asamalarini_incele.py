
import json
import zipfile

arsiv_yolu = (
    "data/raw/"
    "the-pokemon-company-ptcg-ai-battle-challenge-playground-episodes-2026-11-28.zip"
)

dosya_adi = "128188594.json"

with zipfile.ZipFile(arsiv_yolu, "r") as arsiv:
    with arsiv.open(dosya_adi) as dosya:
        veri = json.load(dosya)

# Farkli oyun asamalarini temsil eden gozlemler
incelenecek_adimlar = [2, 20, 50, 100, 200, 300, 400]

print("\nOYUN ASAMALARI ANALIZI")
print("=" * 60)

for adim_no in incelenecek_adimlar:

    adimlar = veri.get("steps", [])

    if adim_no > len(adimlar):
        continue

    adim = adimlar[adim_no - 1]

    print(f"\nADIM: {adim_no}")
    print("-" * 60)

    for kayit_no, oyuncu_kaydi in enumerate(adim):

        gozlem = oyuncu_kaydi.get("observation") or {}
        mevcut = gozlem.get("current")

        if not isinstance(mevcut, dict):
            continue

        oyuncular = mevcut.get("players") or []

        print(
            f"\nGozlem sahibi: {mevcut.get('yourIndex')} | "
            f"Durum: {oyuncu_kaydi.get('status')} | "
            f"Round: {mevcut.get('round')} | "
            f"Turn: {mevcut.get('turn')}"
        )

        for oyuncu_indeksi, oyuncu_verisi in enumerate(oyuncular):

            el = oyuncu_verisi.get("hand")
            aktif = oyuncu_verisi.get("active") or []
            yedek = oyuncu_verisi.get("bench") or []

            print(
                f"Oyuncu {oyuncu_indeksi} | "
                f"El: {oyuncu_verisi.get('handCount')} | "
                f"Deste: {oyuncu_verisi.get('deckCount')} | "
                f"Aktif: {len(aktif)} | "
                f"Yedek: {len(yedek)} | "
                f"El verisi: {type(el).__name__}"
            )

