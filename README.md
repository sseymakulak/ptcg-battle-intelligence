&#x20;\<p align="center">
&#x20; \<img src="docs/images/genel_bakis1.png" width="100%" alt="PokéMind AI Dashboard" />
\</p>

\<h1 align="center">⚡ PokéMind AI\</h1>
\<h3 align="center">Pokémon TCG Battle Intelligence\</h3>

\<p align="center">
&#x20; \<strong>Oyun verilerini keşfet. Karşılaşmaları analiz et. Yapay zekâ ile sonuçları tahmin et.\</strong>
\</p>

\<p align="center">
&#x20; Veri Bilimi · Veri Mühendisliği · Makine Öğrenmesi · Açıklanabilir Yapay Zekâ
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square\&logo=python\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Scikit--learn-Machine%20Learning-F7931E?style=flat-square&logo=scikitlearn&logoColor=white](https://img.shields.io/badge/Scikit--learn-Machine%20Learning-F7931E?style=flat-square\&logo=scikitlearn\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=flat-square&logo=streamlit&logoColor=white](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=flat-square\&logo=streamlit\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/DuckDB-Analytics-FFF000?style=flat-square&logo=duckdb&logoColor=black](https://img.shields.io/badge/DuckDB-Analytics-FFF000?style=flat-square\&logo=duckdb\&logoColor=black)" />
&#x20; \<img src="[https://img.shields.io/badge/SHAP-Explainable%20AI-8B5CF6?style=flat-square](https://img.shields.io/badge/SHAP-Explainable%20AI-8B5CF6?style=flat-square)" />
&#x20; \<img src="[https://img.shields.io/badge/Tests-22%20Passed-success?style=flat-square](https://img.shields.io/badge/Tests-22%20Passed-success?style=flat-square)" />
\</p>

\<p align="center">
&#x20; \<a href="[https://pokemind-ai.streamlit.app/](https://pokemind-ai.streamlit.app/)">🌐 Canlı Demo\</a>
&#x20; ·
&#x20; \<a href="[https://github.com/sseymakulak/ptcg-battle-intelligence](https://github.com/sseymakulak/ptcg-battle-intelligence)">💻 GitHub\</a>
&#x20; ·
&#x20; \<a href="[https://www.kaggle.com/datasets/kaggle/the-pokemon-company-ptcg-ai-battle-challenge-playground-episodes-2026-11-28/data](https://www.kaggle.com/datasets/kaggle/the-pokemon-company-ptcg-ai-battle-challenge-playground-episodes-2026-11-28/data)">📊 Kaggle Veri Seti\</a>
&#x20; ·
&#x20; \<a href="#-dashboard">🖥️ Ekran Görüntüleri\</a>
\</p>

---

## 👋 PokéMind AI Nedir?

Bir Pokémon TCG karşılaşması sırasında oyuncuların elindeki kart sayısı, destesindeki kartlar, yedek Pokémon'ları ve oyun sırası gibi bilgiler karşılaşmanın gidişatı hakkında bize neler söyleyebilir?

**PokéMind AI, bu soruya veri bilimi ve makine öğrenmesi ile cevap arayan bir karşılaşma analiz projesidir.**

Pokémon Trading Card Game (TCG) karşılaşmalarına ait oyun kayıtlarını inceler, bu kayıtlardan anlamlı bilgiler çıkarır ve makine öğrenmesi kullanarak karşılaşma sonucunu tahmin etmeye çalışır.

Üstelik yalnızca tahmin üretmekle kalmaz. Modelin hangi değişkenlere önem verdiğini de araştırır ve bütün analizleri interaktif bir web uygulamasında sunar.

### 🎮 Basit bir örnekle düşünelim

Bir Pokémon karşılaşmasında şu oyun durumunu ele alalım:

| Oyun bilgisi                   | Örnek |
| ------------------------------ | ----: |
| Oyuncunun elindeki kart        |     5 |
| Rakibin elindeki kart          |     3 |
| Oyuncunun deste kartı          |    18 |
| Rakibin deste kartı            |    12 |
| Oyuncunun yedek Pokémon sayısı |     2 |
| Rakibin yedek Pokémon sayısı   |     1 |
| Mevcut tur                     |     8 |

Bu bilgiler makine öğrenmesi modeline verildiğinde model, geçmiş karşılaşmalardan öğrendiği örüntülere dayanarak bir sonuç tahmini üretmeye çalışır.

**PokéMind AI'nin temel fikri budur: Oyun durumlarını veriye dönüştürmek ve bu verilerden anlamlı tahminler elde etmek.**

> Önemli: Proje gerçek zamanlı Pokémon oyunlarına bağlanmaz. Önceden kaydedilmiş karşılaşmaları analiz eder ve kullanıcının girdiği oyun durumu üzerinden tahmin üretir.

---

## ✨ Proje Neler Yapabiliyor?

\<details>
\<summary>\<strong>📊 Karşılaşmaları analiz eder\</strong>\</summary>

Toplam karşılaşma sayısını, galibiyet ve mağlubiyet dağılımlarını, oyun uzunluklarını ve temel istatistikleri inceler.

\</details>

\<details>
\<summary>\<strong>🤖 Kazanma tahmini üretir\</strong>\</summary>

Kullanıcının belirlediği oyun durumu özelliklerini Random Forest modeline aktarır ve modelin tahmin çıktısını gösterir.

\</details>

\<details>
\<summary>\<strong>📈 Model başarısını değerlendirir\</strong>\</summary>

Accuracy, Precision, Recall, F1-score ve ROC-AUC gibi metriklerle model performansını inceler.

\</details>

\<details>
\<summary>\<strong>🔍 Yapay zekâ kararlarını açıklar\</strong>\</summary>

SHAP, Permutation Importance ve Random Forest Feature Importance yöntemleriyle modelin hangi özelliklere önem verdiğini gösterir.

\</details>

\<details>
\<summary>\<strong>🖥️ İnteraktif dashboard sunar\</strong>\</summary>

Bütün analizleri beş ayrı sayfadan oluşan, koyu temalı bir Streamlit uygulamasında bir araya getirir.

\</details>

---

## 🌐 Canlı Uygulama

\<blockquote>
&#x20; \*\*PokéMind AI'yi kendiniz deneyin!\*\*

Dashboard üzerinden karşılaşma istatistiklerini inceleyebilir, tahmin ekranını kullanabilir ve model analizlerini görüntüleyebilirsiniz.

👉 [**PokéMind AI – Canlı Uygulamayı Aç**](https://pokemind-ai.streamlit.app/)

\</blockquote>

---

## 🔄 Proje Nasıl Çalışıyor?

PokéMind AI, ham oyun kayıtlarından başlayarak kullanıcıların erişebildiği bir analiz uygulamasına kadar uzanan bir süreç izler.

Bunu beş temel aşamada düşünebiliriz:

| Aşama               | Ne yapılıyor?                                                    |
| ------------------- | ---------------------------------------------------------------- |
| 1. Veri toplama     | Kaggle'dan karşılaşma kayıtları alınıyor.                        |
| 2. Veri işleme      | JSON dosyaları okunuyor, temizleniyor ve düzenleniyor.           |
| 3. Veri analizi     | Karşılaşmalar inceleniyor ve model özellikleri hazırlanıyor.     |
| 4. Makine öğrenmesi | Random Forest modeli eğitiliyor ve değerlendiriliyor.            |
| 5. Sunum            | Sonuçlar Streamlit dashboard üzerinden kullanıcıya gösteriliyor. |

### Projenin veri akışı

```text
                 KAGGLE VERİ SETİ
                        |
                        v
                  HAM JSON VERİLERİ
                        |
                        v
               VERİ ÇIKARIMI VE TEMİZLEME
                        |
                        v
                ÖZELLİK MÜHENDİSLİĞİ
                        |
                        v
                 İŞLENMİŞ VERİLER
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
                 RANDOM FOREST
                        |
                 +------+------+
                 |             |
                 v             v
             TAHMİNLER       MODEL ANALİZİ
                 |             |
                 |             v
                 |            SHAP
                 |       PERMUTATION IMPORTANCE
                 |       FEATURE IMPORTANCE
                 |             |
                 +------+------+
                        |
                        v
                 STREAMLIT DASHBOARD
                        |
                        v
                  KULLANICI ARAYÜZÜ
```

---

## 📊 Kullanılan Veri Seti

Projede Kaggle üzerinde yayımlanan **Pokémon TCG AI Battle Challenge Playground Episodes** veri seti kullanılmıştır.

📂 [Kaggle Veri Setini İncele](https://www.kaggle.com/datasets/kaggle/the-pokemon-company-ptcg-ai-battle-challenge-playground-episodes-2026-11-28/data)

Veri seti, Pokémon TCG karşılaşmalarına ait JSON formatındaki oyun kayıtlarından oluşmaktadır.

### Veri setimizin büyüklüğü

| Ölçüt                |           Değer |
| -------------------- | --------------: |
| Toplam kayıt         |           1.720 |
| Normal karşılaşma    |           1.719 |
| Özel kayıt           |               1 |
| Oyuncu 0 galibiyeti  |             868 |
| Oyuncu 0 mağlubiyeti |             851 |
| Ham arşiv boyutu     | Yaklaşık 732 MB |

Ham JSON kayıtları doğrudan model eğitiminde kullanılamayacağı için önce veri çıkarımı, temizleme ve dönüştürme işlemleri uygulanmıştır.

### Neden DuckDB ve Parquet kullandık?

- **DuckDB:** Karşılaşma verilerini SQL sorgularıyla analiz edebilmek ve dashboard'a veri sağlamak için kullanıldı.
- **Parquet:** İşlenmiş verileri verimli ve analitik işlemlere uygun bir dosya formatında saklamak için kullanıldı.

Projenin canlı uygulamasında kullanılan DuckDB dosyası GitHub deposunda bulunmaktadır. Ham veri arşivi ise boyutu nedeniyle depoya eklenmemiştir.

---

## 🧠 Özellik Mühendisliği

Makine öğrenmesi modelinin tahmin yapabilmesi için karşılaşma durumlarını sayısal özelliklerle temsil etmemiz gerekiyor.

Bu işleme **Feature Engineering (Özellik Mühendisliği)** denir.

Projede toplam 14 özellik kullanılmıştır:

| Özellik              | Açıklama                                  |
| -------------------- | ----------------------------------------- |
| `round`              | Mevcut tur                                |
| `turn`               | Mevcut sıra                               |
| `kendi_el_sayisi`    | Oyuncunun elindeki kart sayısı            |
| `rakip_el_sayisi`    | Rakibin elindeki kart sayısı              |
| `kendi_deste_sayisi` | Oyuncunun destesindeki kalan kart sayısı  |
| `rakip_deste_sayisi` | Rakibin destesindeki kalan kart sayısı    |
| `kendi_aktif_sayisi` | Oyuncunun aktif Pokémon bilgisi           |
| `rakip_aktif_sayisi` | Rakibin aktif Pokémon bilgisi             |
| `kendi_yedek_sayisi` | Oyuncunun yedek alanındaki Pokémon sayısı |
| `rakip_yedek_sayisi` | Rakibin yedek alanındaki Pokémon sayısı   |
| `kendi_zehirli`      | Oyuncunun zehirlenme durumu               |
| `rakip_zehirli`      | Rakibin zehirlenme durumu                 |
| `kendi_uyuyor`       | Oyuncunun uyku durumu                     |
| `rakip_uyuyor`       | Rakibin uyku durumu                       |

Bu özellikler sayesinde her karşılaşma, modelin işleyebileceği sayısal bir yapıya dönüştürülmüştür.

---

## 🤖 Makine Öğrenmesi: Random Forest

Projede karşılaşma sonucunu tahmin etmek için **Random Forest (Rastgele Orman)** sınıflandırma algoritması kullanılmıştır.

### Random Forest nasıl çalışır?

Random Forest, birden fazla karar ağacının tahminlerini bir araya getiren bir makine öğrenmesi algoritmasıdır.

Bunu şöyle düşünebiliriz:

- Bir karar ağacı oyuncunun elindeki kart sayısına bakabilir.
- Başka bir karar ağacı rakibin yedek Pokémon sayısını değerlendirebilir.
- Bir diğeri mevcut tur bilgisini dikkate alabilir.

Bu ağaçların sonuçları bir araya getirilerek nihai sınıflandırma tahmini oluşturulur.

### Modeli nasıl değerlendirdik?

Modelin daha önce görmediği karşılaşmalarda nasıl performans gösterdiğini ölçmek için:

- %80 eğitim / %20 test ayrımı
- Karşılaşma kimliğine göre gruplandırılmış veri bölme
- 5 katlı GroupKFold çapraz doğrulama
- Confusion Matrix analizi
- Accuracy, Precision, Recall, F1-score ve ROC-AUC metrikleri

kullanılmıştır.

Karşılaşma kimliğine göre bölme yaklaşımı, aynı karşılaşmanın farklı kayıtlarının hem eğitim hem test tarafında bulunmasından kaynaklanabilecek veri sızıntısı riskini azaltır.

### Model sonuçları

\<p align="center">
&#x20; \<strong>Random Forest – Test Performansı\</strong>
\</p>

| Metrik               |      Değer |
| -------------------- | ---------: |
| Accuracy (Doğruluk)  | **0.5894** |
| Precision (Kesinlik) |     0.5909 |
| Recall (Duyarlılık)  |     0.6811 |
| F1-score             |     0.6328 |
| ROC-AUC              |     0.6214 |

**5 katlı GroupKFold çapraz doğrulama sonuçları**

| Metrik   | Ortalama |
| -------- | -------: |
| Accuracy |   0.5785 |
| F1-score |   0.6212 |
| ROC-AUC  |   0.6140 |

Bu sonuçlar modelin karşılaşma sonuçlarıyla ilişkili sınırlı bir tahmin sinyali yakaladığını göstermektedir.

Model henüz yüksek doğrulukta bir tahmin sistemi değildir. Tahmin çıktıları kesin sonuç veya kalibre edilmiş gerçek olasılık olarak değerlendirilmemelidir.

---

## 🔍 Açıklanabilir Yapay Zekâ (XAI)

Makine öğrenmesi modelleri tahmin üretebilir. Ancak önemli bir soru daha vardır:

**Model neden bu tahmini yaptı?**

Örneğin model bir oyuncunun kazanacağını tahmin ettiğinde, bu karar üzerinde hangi oyun özelliklerinin etkili olduğunu bilmek isteriz.

Bu nedenle projede Açıklanabilir Yapay Zekâ (Explainable AI – XAI) yöntemleri kullanılmıştır.

### Kullandığımız üç yöntem

| Yöntem                               | Ne işe yarıyor?                                                                       |
| ------------------------------------ | ------------------------------------------------------------------------------------- |
| **SHAP**                             | Özelliklerin model tahminlerine katkısını inceler.                                    |
| **Permutation Importance**           | Bir özelliğin bilgisi karıştırıldığında model performansının nasıl değiştiğini ölçer. |
| **Random Forest Feature Importance** | Random Forest modelinin özellik önem değerlerini gösterir.                            |

Analizlerde rakibin yedek alanındaki Pokémon sayısı, oyuncunun yedek alanındaki Pokémon sayısı, deste sayıları, rakibin elindeki kart sayısı ve tur bilgisi gibi değişkenler öne çıkmıştır.

Bu sonuçlar modelin öğrendiği ilişkileri gösterir; oyun içindeki değişkenlerin doğrudan nedensel etkisini kanıtlamaz.

---

## 🖥️ Dashboard

PokéMind AI, bütün analizleri beş ana sayfadan oluşan interaktif bir Streamlit uygulamasında sunar.

Arayüzde koyu lacivert arka plan, mor ve mavi vurgular kullanılmıştır.

### 1. Genel Bakış

\<details>
\<summary>\<strong>Bu sayfada neler var?\</strong>\</summary>

Veri setinin genel durumunu, toplam karşılaşma sayısını, galibiyet ve mağlubiyet dağılımlarını ve temel istatistikleri sunar.

\</details>







### 2. Karşılaşma Analizi

\<details>
\<summary>\<strong>Bu sayfada neler var?\</strong>\</summary>

Karşılaşma kayıtlarını, sonuç dağılımlarını, oyun uzunluklarını ve karşılaşma istatistiklerini incelemeyi sağlar.

\</details>







### 3. Kazanma Tahmini

\<details>
\<summary>\<strong>Bu sayfada neler var?\</strong>\</summary>

Kullanıcının belirlediği oyun durumu özelliklerini Random Forest modeline aktararak tahmin çıktısını görüntülemesini sağlar.

\</details>





### 4. Model Performansı

\<details>
\<summary>\<strong>Bu sayfada neler var?\</strong>\</summary>

Modelin doğruluk, kesinlik, duyarlılık, F1 ve ROC-AUC sonuçlarını ve karışıklık matrisini gösterir.

\</details>











### 5. Açıklanabilir Yapay Zekâ

\<details>
\<summary>\<strong>Bu sayfada neler var?\</strong>\</summary>

SHAP, Permutation Importance ve Random Forest özellik önem analizlerini grafikler ve tablolarla görselleştirir.

\</details>















---

## 🛠️ Kullanılan Teknolojiler

| Kategori                 | Teknolojiler                 |
| ------------------------ | ---------------------------- |
| Programlama Dili         | Python 3.11                  |
| Veri İşleme              | Pandas, NumPy                |
| Analitik Veri Tabanı     | DuckDB                       |
| Veri Depolama            | Parquet                      |
| Makine Öğrenmesi         | Scikit-learn                 |
| Açıklanabilir Yapay Zekâ | SHAP, Permutation Importance |
| Veri Görselleştirme      | Plotly, Matplotlib           |
| İnteraktif Dashboard     | Streamlit                    |
| Test                     | Pytest                       |
| Sürüm Kontrolü           | Git, GitHub                  |
| Deployment               | Streamlit Community Cloud    |

---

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

*Not: Ham veri arşivi GitHub deposunda bulunmamaktadır. Projeyi sıfırdan yeniden çalıştırmak için orijinal veri setinin ve gerekli üretilmiş dosyaların hazırlanması gerekir.*

---

## 🚀 Projeyi Yerel Ortamda Çalıştırma

### Gereksinimler

- Python 3.11
- Git

### 1. Depoyu klonlayın

```bash
git clone https://github.com/sseymakulak/ptcg-battle-intelligence.git
cd ptcg-battle-intelligence
```

### 2. Sanal ortam oluşturun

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

### 3. Bağımlılıkları yükleyin

```bash
pip install -r requirements.txt
```

### 4. Veri ve model dosyalarını hazırlayın

Kaggle üzerinden veri setini indirin ve gerekli veri işleme adımlarını uygulayın.

Uygulamanın ihtiyaç duyduğu DuckDB, Parquet ve model dosyalarını ilgili dizinlere yerleştirin.

### 5. Dashboard'u başlatın

```bash
python -m streamlit run dashboard/ana_sayfa.py
```

Uygulama yerel ortamda şu adreste açılır:

```text
http://localhost:8501
```

---

## 🧪 Testler

Proje kapsamında otomatik testler Pytest kullanılarak gerçekleştirilmiştir.

```bash
python -m pytest
```

Son kaydedilen test sonucu:

```text
22 passed
```

---

## ⚠️ Projenin Sınırlılıkları

- Kullanılan veri seti belirli bir Pokémon TCG AI karşılaşma koleksiyonunu temsil etmektedir.
- Model 14 seçilmiş özellik üzerinden eğitilmiştir.
- Mevcut tahmin performansı sınırlıdır; sonuçlar kesin karşılaşma tahmini olarak değerlendirilmemelidir.
- Modelin ürettiği skorlar kalibre edilmiş gerçek kazanma olasılıkları değildir.
- Özellik önem analizleri nedensellik göstermez.
- Proje gerçek zamanlı oyun takibi yapmaz; kayıtlı karşılaşmaları analiz eder.
- Projenin tüm aşamalarını yeniden çalıştırmak için orijinal veri setine ve üretilen dosyalara erişim gerekir.

---

## 🔮 Gelecek Geliştirmeler

- Özellik mühendisliği sürecinin genişletilmesi
- Farklı makine öğrenmesi algoritmalarının karşılaştırılması
- Tahmin olasılıklarının kalibrasyonunun iyileştirilmesi
- Oyun içi zamansal örüntülerin incelenmesi
- Daha detaylı karşılaşma durumu analizleri
- Daha fazla karşılaşma verisiyle model genelleme performansının geliştirilmesi
- Dashboard'un kullanıcı geri bildirimleriyle geliştirilmesi

