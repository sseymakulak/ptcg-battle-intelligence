
import json
import zipfile

arsiv_yolu = (
    "data/raw/"
    "the-pokemon-company-ptcg-ai-battle-challenge-playground-episodes-2026-11-28.zip"
)

with zipfile.ZipFile(arsiv_yolu, "r") as arsiv:

    json_dosyalari = [
        ad for ad in arsiv.namelist()
        if ad.endswith(".json")
    ]

    toplam_karsilasma = 0
    toplam_adim = 0
    current_dolu = 0
    current_bos = 0
    aktif_gozlem = 0

    for dosya_adi in json_dosyalari:

        with arsiv.open(dosya_adi) as dosya:
            veri = json.load(dosya)

        toplam_karsilasma += 1

        for adim in veri.get("steps", []):

            toplam_adim += 1

            for oyuncu in adim:

                gozlem = oyuncu.get("observation") or {}
                mevcut = gozlem.get("current")

                if isinstance(mevcut, dict):
                    current_dolu += 1

                    if oyuncu.get("status") == "ACTIVE":
                        aktif_gozlem += 1

                else:
                    current_bos += 1


print("\nGOZLEM KAPSAMI RAPORU")
print("=" * 50)

print("Toplam karsilasma:", toplam_karsilasma)
print("Toplam adim:", toplam_adim)
print("Current dolu kayit:", current_dolu)
print("Current bos kayit:", current_bos)
print("ACTIVE ve current dolu:", aktif_gozlem)
