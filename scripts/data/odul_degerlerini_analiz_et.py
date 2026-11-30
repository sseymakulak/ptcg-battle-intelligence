
import json
import zipfile
from pathlib import Path
from collections import Counter

ZIP_YOLU = Path(
    "data/raw/the-pokemon-company-ptcg-ai-battle-challenge-playground-episodes-2026-11-28.zip"
)

odul_dagilimi = Counter()
odul_cifti_dagilimi = Counter()
odul_toplami_dagilimi = Counter()
gecersiz_ciftler = []
ornekler = []

with zipfile.ZipFile(ZIP_YOLU) as arsiv:
    dosyalar = [
        ad for ad in arsiv.namelist()
        if ad.endswith(".json")
    ]

    for sira, dosya_adi in enumerate(dosyalar, start=1):
        with arsiv.open(dosya_adi) as dosya:
            karsilasma = json.load(dosya)

        oduller = karsilasma.get("rewards", [])

        odul_dagilimi.update(oduller)

        if len(oduller) == 2:
            odul_cifti = tuple(oduller)
            odul_cifti_dagilimi[odul_cifti] += 1

            odul_toplami = sum(oduller)
            odul_toplami_dagilimi[odul_toplami] += 1

            if odul_toplami != 0:
                gecersiz_ciftler.append((dosya_adi, oduller))

            if len(ornekler) < 10:
                ornekler.append({
                    "dosya": dosya_adi,
                    "oduller": oduller,
                    "toplam": odul_toplami
                })
        else:
            gecersiz_ciftler.append((dosya_adi, oduller))

        if sira % 200 == 0:
            print(f"İşlenen: {sira}/{len(dosyalar)}")

print("\nÖDÜL DEĞERLERİNİN DAĞILIMI")
print(odul_dagilimi)

print("\nÖDÜL ÇİFTLERİNİN DAĞILIMI")
for cift, sayi in odul_cifti_dagilimi.most_common():
    print(cift, ":", sayi)

print("\nÖDÜL TOPLAMLARININ DAĞILIMI")
print(odul_toplami_dagilimi)

print("\nGEÇERSİZ ÇİFT SAYISI:", len(gecersiz_ciftler))
print("İLK 10 GEÇERSİZ ÇİFT:", gecersiz_ciftler[:10])

print("\nÖRNEKLER")
for ornek in ornekler:
    print(ornek)
