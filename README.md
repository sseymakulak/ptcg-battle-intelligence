 <p align="center">
  <img src="docs/images/genel_bakis1.png" width="100%" alt="PokéMind AI Dashboard" />
</p>

<h1 align="center">⚡ PokéMind AI</h1>

<h3 align="center">Pokémon TCG Battle Intelligence</h3>

<p align="center">
  <strong>Pokémon TCG karşılaşmalarını veriye dönüştür, örüntüleri keşfet ve sonuçları analiz et.</strong>
</p>

<p align="center">
  Veri Bilimi · Makine Öğrenmesi · Açıklanabilir Yapay Zekâ
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit--learn-Makine%20Öğrenmesi-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/DuckDB-Veri%20Analizi-FFF000?style=flat-square&logo=duckdb&logoColor=black" />
  <img src="https://img.shields.io/badge/SHAP-Açıklanabilir%20YZ-8B5CF6?style=flat-square" />
</p>

<p align="center">
  <a href="https://www.kaggle.com/datasets/kaggle/the-pokemon-company-ptcg-ai-battle-challenge-playground-episodes-2026-11-28/data">📊 Kaggle Veri Seti</a>
  ·
  <a href="https://github.com/sseymakulak/ptcg-battle-intelligence">💻 GitHub Deposu</a>
  ·
  <a href="https://pokemind-ai.streamlit.app/">🌐 Canlı Demo</a>
  ·
  <a href="#-dashboard">🖥️ Dashboard</a>
  ·
  <a href="#-kurulum">🚀 Kurulum</a>
</p>

---

## 🌐 Canlı Demo

PokéMind AI dashboard'unu çevrim içi olarak inceleyebilirsiniz:

👉 **[PokéMind AI – Battle Intelligence](https://pokemind-ai.streamlit.app/)**

Canlı uygulama üzerinden karşılaşma analizlerini, kazanma tahminlerini, model performansını ve açıklanabilir yapay zekâ sonuçlarını interaktif olarak inceleyebilirsiniz.

## 📌 Proje Hakkında

**PokéMind AI**, Pokémon Trading Card Game (TCG) karşılaşmalarını veri bilimi ve makine öğrenmesi yöntemleriyle incelemek amacıyla geliştirilmiş uçtan uca bir veri analizi projesidir.

Ham karşılaşma verileri işlenerek analiz edilebilir veri setlerine dönüştürülür. Elde edilen veriler üzerinden oyun içi örüntüler araştırılır, makine öğrenmesi modelleri eğitilir ve tahminlerde etkili olan değişkenler Açıklanabilir Yapay Zekâ (XAI) yöntemleriyle incelenir.

Projenin temel araştırma sorusu:

> **Bir Pokémon TCG karşılaşması sırasında elde edilen oyun durumu bilgileri kullanılarak karşılaşmanın sonucuna ilişkin anlamlı tahminler yapılabilir mi?**

PokéMind AI yalnızca bir tahmin modeli geliştirmeyi değil, ham veriden etkileşimli analiz paneline kadar uzanan veri bilimi sürecini uygulamayı hedefler.

### 🎯 Projenin Amaçları

- Ham JSON verilerini işleyerek analiz edilebilir veri yapıları oluşturmak.
- Karşılaşma sonuçlarını ve oyun içi istatistikleri incelemek.
- Makine öğrenmesi için anlamlı özellikler oluşturmak.
- Karşılaşma sonuçlarını tahmin edebilen modeller geliştirmek.
- Model performansını farklı değerlendirme metrikleriyle ölçmek.
- Tahminlerde etkili olan değişkenleri açıklanabilir yapay zekâ yöntemleriyle incelemek.
- Analiz sonuçlarını etkileşimli bir Streamlit panelinde sunmak.

## 📊 Veri Seti

Projede Kaggle üzerinde yayımlanan **Pokémon TCG AI Battle Challenge Playground Episodes** veri seti kullanılmıştır.

**[📂 Kaggle Veri Setini İncele](https://www.kaggle.com/datasets/kaggle/the-pokemon-company-ptcg-ai-battle-challenge-playground-episodes-2026-11-28/data)**

Veri seti, karşılaşmalara ait JSON formatındaki oyun kayıtlarından oluşmaktadır.

### Veri Seti Özeti

| Ölçüt | Değer |
|---|---:|
| Toplam kayıt | 1.720 |
| Normal karşılaşma | 1.719 |
| Özel kayıt | 1 |
| Oyuncu 0 galibiyeti | 868 |
| Oyuncu 0 mağlubiyeti | 851 |
| Ham arşiv boyutu | Yaklaşık 732 MB |

Ham veri arşivi açıldığında çok daha fazla depolama alanına ihtiyaç duyulmaktadır. Bu nedenle ham veri dosyaları GitHub deposuna eklenmemiştir.

## ⚙️ Veri İşleme Süreci

Ham JSON verileri doğrudan analiz ve makine öğrenmesi için uygun olmadığından aşamalı bir veri işleme süreci oluşturulmuştur.

### Veri İşleme Mimarisi

```text
              HAM JSON VERİLERİ
                      |
                      v
                VERİ ÇIKARIMI
                      |
                      v
                 VERİ İNCELEME
                      |
                      v
                VERİ TEMİZLEME
                      |
                      v
             ÖZELLİK MÜHENDİSLİĞİ
                      |
                      v
              İŞLENMİŞ VERİ SETİ
                      |
               +------+------+
               |             |
               v             v
             DuckDB        Parquet
               |             |
               +------+------+
                      |
                      v
             MAKİNE ÖĞRENMESİ
                      |
                      v
             MODEL DEĞERLENDİRME
                      |
                      v
           AÇIKLANABİLİR YAPAY ZEKÂ
                      |
                      v
               STREAMLIT PANELİ
```

### İşleme Aşamaları

1. **Veri çıkarımı:** JSON dosyalarındaki karşılaşma kayıtları okunur ve veri yapısı incelenir.
2. **Veri inceleme:** Eksik değerler, kayıt farklılıkları ve karşılaşma sonuçları değerlendirilir.
3. **Veri temizleme:** Özel kayıtlar normal karşılaşmalardan ayrıştırılır.
4. **Özellik mühendisliği:** Oyun durumuna ilişkin bilgiler sayısal özelliklere dönüştürülür.
5. **Veri depolama:** İşlenmiş veriler DuckDB ve Parquet formatlarında saklanır.
6. **Analiz ve modelleme:** İşlenmiş veri seti makine öğrenmesi ve dashboard aşamalarında kullanılır.

### Veri Depolama

| Dosya | Kullanım |
|---|---|
| `ptcg_analiz.duckdb` | Analitik veri tabanı |
| `karsilasma_ozetleri.parquet` | İşlenmiş veri seti |

```text
data/
└── processed/
    ├── ptcg_analiz.duckdb
    └── karsilasma_ozetleri.parquet
```

## 🧠 Özellik Mühendisliği

Makine öğrenmesi aşamasında karşılaşma durumlarını temsil eden toplam 14 özellik kullanılmıştır.

| Özellik | Açıklama |
|---|---|
| `round` | Mevcut tur |
| `turn` | Mevcut sıra |
| `kendi_el_sayisi` | Oyuncunun elindeki kart sayısı |
| `rakip_el_sayisi` | Rakibin elindeki kart sayısı |
| `kendi_deste_sayisi` | Oyuncunun destesindeki kalan kart sayısı |
| `rakip_deste_sayisi` | Rakibin destesindeki kalan kart sayısı |
| `kendi_aktif_sayisi` | Oyuncunun aktif Pokémon bilgisi |
| `rakip_aktif_sayisi` | Rakibin aktif Pokémon bilgisi |
| `kendi_yedek_sayisi` | Oyuncunun yedek alanındaki Pokémon sayısı |
| `rakip_yedek_sayisi` | Rakibin yedek alanındaki Pokémon sayısı |
| `kendi_zehirli` | Oyuncunun zehirlenme durumu |
| `rakip_zehirli` | Rakibin zehirlenme durumu |
| `kendi_uyuyor` | Oyuncunun uyku durumu |
| `rakip_uyuyor` | Rakibin uyku durumu |

## 🤖 Makine Öğrenmesi

Projenin makine öğrenmesi aşamasında karşılaşma sonuçlarını tahmin etmeye yönelik sınıflandırma modelleri değerlendirilmiştir.

Ana model olarak **Random Forest (Rastgele Orman)** sınıflandırıcısı kullanılmıştır.

### Model Değerlendirme Yaklaşımı

Veri sızıntısını azaltmak amacıyla eğitim ve test verileri karşılaşma kimliğine göre ayrılmıştır.

- %80 eğitim / %20 test ayrımı
- Karşılaşma kimliğine göre gruplandırılmış veri bölme
- 5 katlı GroupKFold çapraz doğrulama
- Accuracy, Precision, Recall, F1-score ve ROC-AUC
- Confusion Matrix analizi

### Random Forest Model Sonuçları

**Test verisi sonuçları**

| Metrik | Değer |
|---|---:|
| Accuracy (Doğruluk) | 0.5894 |
| Precision (Kesinlik) | 0.5909 |
| Recall (Duyarlılık) | 0.6811 |
| F1-score | 0.6328 |
| ROC-AUC | 0.6214 |

**5 katlı GroupKFold çapraz doğrulama sonuçları**

| Metrik | Ortalama |
|---|---:|
| Accuracy | 0.5785 |
| F1-score | 0.6212 |
| ROC-AUC | 0.6140 |

Bu sonuçlar modelin karşılaşma sonuçlarıyla ilişkili sınırlı bir tahmin sinyali yakaladığını göstermektedir. Model henüz yüksek doğrulukta bir tahmin sistemi değildir. Tahmin çıktıları kesin sonuç veya kalibre edilmiş gerçek olasılık olarak değerlendirilmemelidir.

## 🔍 Açıklanabilir Yapay Zekâ (XAI)

Bir makine öğrenmesi modelinin yalnızca tahmin üretmesi değil, bu tahminleri hangi değişkenlere dayanarak oluşturduğunun da incelenmesi önemlidir.

Projede üç farklı yöntem kullanılmıştır:

- **SHAP:** Özelliklerin bireysel model tahminlerine katkısını inceler.
- **Permutation Importance:** Bir özelliğin değerleri karıştırıldığında model performansının nasıl değiştiğini ölçer.
- **Random Forest Feature Importance:** Eğitilen Random Forest modelinin özellik önem değerlerini gösterir.

Analizlerde rakibin yedek alanındaki Pokémon sayısı, oyuncunun yedek alanındaki Pokémon sayısı, deste sayıları, rakibin elindeki kart sayısı ve tur bilgisi gibi değişkenler öne çıkmıştır.

Bu sonuçlar modelin öğrendiği ilişkileri gösterir; oyun içindeki değişkenlerin doğrudan nedensel etkisini kanıtlamaz.

---

## 🖥️ Dashboard

PokéMind AI, analiz sonuçlarını kullanıcıların kolayca inceleyebilmesi için beş ana sayfadan oluşan etkileşimli bir Streamlit dashboard'u sunar.

Arayüzde koyu lacivert arka plan, mor ve mavi vurgular kullanılarak bütünlüklü bir tasarım oluşturulmuştur.

### Genel Bakış

Veri setinin genel durumunu, karşılaşma sonuçlarını ve temel istatistikleri sunar.

![Genel Bakış](docs/images/genel_bakis1.png)

![Genel Bakış](docs/images/genel_bakis2.png)

![Genel Bakış](docs/images/genel_bakis3.png)

### Karşılaşma Analizi

Karşılaşma istatistiklerini, sonuç dağılımlarını ve oyun özelliklerini incelemeyi sağlar.

![Karşılaşma Analizi](docs/images/karsilasma_analizi1.png)

![Karşılaşma Analizi](docs/images/karsilasma_analizi2.png)

![Karşılaşma Analizi](docs/images/karsilasma_analizi3.png)

### Kazanma Tahmini

Seçilen oyun durumu özelliklerini kullanarak makine öğrenmesi modelinin tahmin çıktılarını incelemeyi sağlar.

![Kazanma Tahmini](docs/images/kazanma_tahmini1.png)

![Kazanma Tahmini](docs/images/kazanma_tahmini2.png)

### Model Performansı

Sınıflandırma metrikleri ve karışıklık matrisi üzerinden model performansını değerlendirir.

![Model Performansı](docs/images/model_performansi1.png)

![Model Performansı](docs/images/model_performansi2.png)

![Model Performansı](docs/images/model_performansi3.png)

![Model Performansı](docs/images/model_performansi4.png)

![Model Performansı](docs/images/model_performansi5.png)

### Açıklanabilir Yapay Zekâ

SHAP, Permutation Importance ve Random Forest özellik önem analizlerini görselleştirir.

![Açıklanabilir Yapay Zekâ](docs/images/aciklanabilir_yz1.png)

![Açıklanabilir Yapay Zekâ](docs/images/aciklanabilir_yz3.png)

![Açıklanabilir Yapay Zekâ](docs/images/aciklanabilir_yz4.png)

![Açıklanabilir Yapay Zekâ](docs/images/aciklanabilir_yz5.png)

![Açıklanabilir Yapay Zekâ](docs/images/aciklanabilir_yz6.png)

![Açıklanabilir Yapay Zekâ](docs/images/aciklanabilir_yz7.png)

![Açıklanabilir Yapay Zekâ](docs/images/aciklanabilir_yz12.png)

---

## 🛠️ Kullanılan Teknolojiler

| Kategori | Teknolojiler |
|---|---|
| Programlama Dili | Python 3.11 |
| Veri İşleme | Pandas, NumPy |
| Analitik Veri Tabanı | DuckDB |
| Veri Depolama | Parquet |
| Makine Öğrenmesi | Scikit-learn |
| Açıklanabilir Yapay Zekâ | SHAP, Permutation Importance |
| Veri Görselleştirme | Plotly, Matplotlib |
| İnteraktif Panel | Streamlit |
| Test | Pytest |
| Sürüm Kontrolü | Git, GitHub |

## 📁 Proje Yapısı

```text
ptcg-battle-intelligence/
│
├── dashboard/
│   ├── ana_sayfa.py
│   ├── components/
│   ├── config/
│   ├── services/
│   └── views/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│   └── images/
│
├── models/
├── reports/
├── scripts/
├── src/
├── tests/
│
├── requirements.txt
└── README.md
```

*Not: Ham veriler, işlenmiş veri dosyaları ve model çıktıları GitHub deposunda bulunmayabilir.*

## 🚀 Kurulum

### Gereksinimler

- Python 3.11
- Git
- Gerekli veri seti ve işlenmiş model/veri dosyaları

### 1. Depoyu Klonlayın

```bash
git clone https://github.com/sseymakulak/ptcg-battle-intelligence.git
cd ptcg-battle-intelligence
```

### 2. Sanal Ortam Oluşturun

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Bağımlılıkları Yükleyin

```bash
pip install -r requirements.txt
```

### 4. Veri ve Model Dosyalarını Hazırlayın

Kaggle üzerinden veri setini indirin ve projenin veri işleme adımlarını uygulayın.

Uygulamanın beklediği konumlara gerekli DuckDB, Parquet ve model dosyalarını yerleştirin.

### 5. Dashboard'u Başlatın

```bash
python -m streamlit run dashboard/ana_sayfa.py
```

Uygulama yerel ortamda şu adreste açılır:

```text
http://localhost:8501
```

## 🧪 Testler

Proje kapsamında otomatik testler Pytest kullanılarak gerçekleştirilmiştir.

```bash
python -m pytest
```

**Son kaydedilen test sonucu:**

```text
22 passed
```

## 🔮 Gelecek Geliştirmeler

- Özellik mühendisliği sürecinin genişletilmesi
- Farklı makine öğrenmesi algoritmalarının karşılaştırılması
- Tahmin olasılıklarının kalibrasyonunun iyileştirilmesi
- Oyun içi zamansal örüntülerin incelenmesi
- Daha detaylı karşılaşma durumu analizleri
- Daha fazla karşılaşma verisiyle model genelleme performansının geliştirilmesi
- Dashboard'un kullanıcı geri bildirimleriyle geliştirilmesi

## ⚠️ Sınırlılıklar

- Kullanılan veri seti belirli bir Pokémon TCG AI karşılaşma koleksiyonunu temsil etmektedir.
- Model 14 seçilmiş özellik üzerinden eğitilmiştir.
- Mevcut tahmin performansı sınırlıdır; sonuçlar kesin karşılaşma tahmini olarak değerlendirilmemelidir.
- Özellik önem analizleri nedensellik göstermez.
- Projenin tüm aşamalarını yeniden çalıştırmak için orijinal veri setine ve üretilen dosyalara erişim gerekir.

---

<p align="center">
  <strong>⚡ PokéMind AI</strong>
  <br />
  <em>Veriyi keşfet. Karşılaşmayı anla. Örüntüleri ortaya çıkar.</em>
</p>