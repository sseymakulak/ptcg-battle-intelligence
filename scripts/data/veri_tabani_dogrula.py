
from pathlib import Path
import duckdb

# Proje yolları
PROJE_DIZINI = Path(__file__).resolve().parents[2]

VERITABANI_YOLU = (
    PROJE_DIZINI
    / "data"
    / "processed"
    / "ptcg_analiz.duckdb"
)

PARQUET_YOLU = (
    PROJE_DIZINI
    / "data"
    / "processed"
    / "karsilasma_ozetleri.parquet"
)

# Dosyaların varlığını kontrol et
print("Veri tabanı mevcut:", VERITABANI_YOLU.exists())
print("Parquet mevcut:", PARQUET_YOLU.exists())

baglanti = duckdb.connect(str(VERITABANI_YOLU), read_only=True)

try:
    # DuckDB tablosundaki kayıt sayısı
    tablo_sayisi = baglanti.execute("""
        SELECT COUNT(*)
        FROM karsilasma_ozetleri
    """).fetchone()[0]

    # Parquet dosyasındaki kayıt sayısı
    parquet_sayisi = baglanti.execute("""
        SELECT COUNT(*)
        FROM read_parquet(?)
    """, [str(PARQUET_YOLU)]).fetchone()[0]

    # Benzersiz karşılaşma kimliği sayısı
    benzersiz_id_sayisi = baglanti.execute("""
        SELECT COUNT(DISTINCT karsilasma_id)
        FROM karsilasma_ozetleri
    """).fetchone()[0]

    # Ödül çiftlerinin dağılımı
    odul_dagilimi = baglanti.execute("""
        SELECT
            odul_oyuncu_0,
            odul_oyuncu_1,
            COUNT(*) AS karsilasma_sayisi
        FROM karsilasma_ozetleri
        GROUP BY 1, 2
        ORDER BY 3 DESC
    """).fetchall()

    # Eksik karşılaşma kimliği sayısı
    eksik_id_sayisi = baglanti.execute("""
        SELECT COUNT(*)
        FROM karsilasma_ozetleri
        WHERE karsilasma_id IS NULL
    """).fetchone()[0]

    # Tablo şeması
    tablo_semasi = baglanti.execute("""
        DESCRIBE karsilasma_ozetleri
    """).fetchall()

    print("\nVERİ TABANI DOĞRULAMA RAPORU")
    print("=" * 45)

    print("DuckDB kayıt sayısı:", tablo_sayisi)
    print("Parquet kayıt sayısı:", parquet_sayisi)
    print("Benzersiz karşılaşma ID:", benzersiz_id_sayisi)
    print("Eksik karşılaşma ID:", eksik_id_sayisi)

    print("\nÖDÜL DAĞILIMI")
    for satir in odul_dagilimi:
        print(satir)

    print("\nTABLO ŞEMASI")
    for kolon in tablo_semasi:
        print(kolon)

    print("\nDOĞRULAMA SONUCU")

    if (
        tablo_sayisi == 1720
        and parquet_sayisi == 1720
        and benzersiz_id_sayisi == 1720
        and eksik_id_sayisi == 0
    ):
        print("BAŞARILI: Temel veri kontrolleri geçti.")
    else:
        print("UYARI: Bazı veri kontrolleri başarısız.")

finally:
    baglanti.close()

