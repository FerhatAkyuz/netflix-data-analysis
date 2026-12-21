# 🎬 Netflix Data Analysis

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-11557C)
![Seaborn](https://img.shields.io/badge/Seaborn-0.13-4C72B0)
![Tests](https://github.com/FerhatAkyuz/netflix-data-analysis/actions/workflows/tests.yml/badge.svg)
![License](https://img.shields.io/badge/license-MIT-green)

## 👋 Merhaba!

Bu projede ilk kez **gerçek ve dağınık bir veri setiyle** çalıştım. Netflix kataloğundaki ~7.800 film ve diziyi incelerken asıl zorluğun analizden önce geldiğini gördüm: Bir hücrede virgülle ayrılmış beş ülke, `"90 min"` ile `"3 Seasons"`un aynı sütunda durması, baştaki boşluk yüzünden okunamayan tarihler...

Merak ettiğim sorular şunlardı: Netflix kataloğu nasıl büyüdü? Hangi ülkeler ne tür içerik üretiyor? Diziler gerçekten neden hep tek sezonda kalıyor? Ve tabii ki: **Türkiye bu kataloğun neresinde?**

Bu projede çoklu değerli sütunlarla çalışmayı (`explode`), metin ayrıştırmayı (regex), tarih işlemlerini ve basit metin analizini öğrendim.

Önerin ya da geri bildirimin varsa issue açman veya bana yazman beni çok mutlu eder. 🙌

---

## 📖 Proje Hakkında

Netflix'in film ve dizi kataloğunun uçtan uca keşifsel veri analizi (EDA): veri kalitesi kontrolü → temizleme ve özellik çıkarma → 18 analiz tablosu → 15 grafik + dashboard → otomatik rapor.

> **Ana soru:** Netflix kataloğu zaman içinde nasıl değişti ve hangi ülke, tür ve kitleye odaklanıyor?

![Dashboard](reports/figures/00_dashboard.png)

---

## 📌 İçindekiler

- [Veri Seti](#-veri-seti)
- [Öne Çıkan Bulgular](#-öne-çıkan-bulgular)
- [Kurulum ve Çalıştırma](#-kurulum-ve-çalıştırma)
- [Proje Yapısı](#-proje-yapısı)
- [Veri Temizleme](#-veri-temizleme)
- [Yapılan Analizler](#-yapılan-analizler)
- [Grafikler](#-grafikler)
- [Testler](#-testler)
- [Kullanılan Teknikler](#-kullanılan-teknikler)
- [Sınırlılıklar](#-sınırlılıklar)

---

## 🗂 Veri Seti

| | |
| --- | --- |
| **Kaynak** | [Netflix Movies and TV Shows – Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows) (Shivam Bansal), [TidyTuesday 2021-04-20](https://github.com/rfordatascience/tidytuesday/tree/main/data/2021/2021-04-20) üzerinden |
| **Boyut** | 7.787 içerik × 12 sütun |
| **Kapsam** | Kataloğa eklenme: Ocak 2008 – 16 Ocak 2021 |

| Sütun | Açıklama |
| --- | --- |
| `show_id` | Benzersiz kimlik |
| `type` | `Movie` veya `TV Show` |
| `title`, `description` | Başlık ve kısa açıklama |
| `director`, `cast` | Yönetmen(ler) ve oyuncular (virgülle ayrılmış) |
| `country` | Yapımcı ülke(ler) (virgülle ayrılmış) |
| `date_added` | Netflix'e eklenme tarihi (`"August 14, 2020"`) |
| `release_year` | Yapım yılı |
| `rating` | ABD yaş sınırı derecesi (TV-MA, PG-13, ...) |
| `duration` | Film için dakika (`"90 min"`), dizi için sezon (`"3 Seasons"`) |
| `listed_in` | Türler (virgülle ayrılmış) |

---

## 🔍 Öne Çıkan Bulgular

| Metrik | Değer |
| --- | --- |
| Toplam içerik | **7.787** (5.377 film · 2.410 dizi) |
| Ülke / tür sayısı | 117 / 42 |
| 2016 → 2019 büyüme | **4,9 kat** (443 → 2.153 içerik/yıl) |
| Medyan film süresi | 98 dk |
| Tek sezonluk dizi oranı | **%66,7** |
| Türkiye | 108 yapım, **14. sıra** |

1. **Katalog 2016'dan sonra patladı.** Yıllık eklenen içerik 2016'da 443 iken 2019'da 2.153'e çıktı; 2020'de ise %6,7 geriledi.
2. **Diziler "taze", filmler "arşiv".** Dizilerin %50,7'si yapıldığı yıl kataloğa giriyor; filmlerde bu oran %30. Filmlerin %16,6'sı ise 10 yıldan eski.
3. **Ülkelerin karakteri farklı.** Güney Kore (%74) ve Japonya'nın (%64) içeriği ağırlıklı olarak dizi (K-drama ve anime); Hindistan'ın %92'si film.
4. **Netflix yetişkinlere hitap ediyor.** İçeriğin %45'i 17+ yaş grubunda. İspanya'da bu oran %78'e çıkarken Hindistan'da en büyük grup 14+ (%56).
5. **Dizilerin üçte ikisi tek sezon.** Sadece %3,8'i 6 sezon ve üzerine ulaşıyor.
6. **Filmler kısalıyor.** Medyan film süresi 2000'lerde 108 dk iken 2010'larda 96, 2020'lerde 94 dk.
7. **Türkiye:** 80 film, 28 dizi. En çok eklendiği yıl 2017 (45 içerik). Komedi öne çıkıyor; en çok içeriği olan yönetmenler Hakan Algül ve Yılmaz Erdoğan, oyuncu Demet Akbağ.
8. **Yıl sonu yoğunluğu:** En çok içerik Aralık (%10,7), Ekim ve Ocak aylarında ekleniyor; Şubat en sakin ay.

📄 Tüm tablolar: [`reports/analysis_report.md`](reports/analysis_report.md) · Adım adım analiz: [`notebooks/eda.ipynb`](notebooks/eda.ipynb)

---

## 🚀 Kurulum ve Çalıştırma

```bash
git clone https://github.com/FerhatAkyuz/netflix-data-analysis.git
cd netflix-data-analysis

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

python main.py                  # tüm analiz (~15 sn)
python main.py --no-figures     # grafikler hariç
pytest -v                       # testler
```

```
📥 [1/5] Veri yükleniyor...
   7,787 kayıt, 12 sütun
🔎 [2/5] Veri kalitesi kontrol ediliyor...
   director     %30.7 eksik
   cast         %9.2 eksik
   country      %6.5 eksik
🧹 [3/5] Veri temizleniyor...
📊 [4/5] Grafikler oluşturuluyor...
   16 grafik -> reports/figures/
📝 [5/5] Rapor yazılıyor...

========================================================
 NETFLIX KATALOĞU – ÖZET
========================================================
 Toplam içerik        : 7,787
 Film / Dizi          : 5,377 / 2,410
 Ülke / Tür sayısı    : 117 / 42
 Medyan film süresi   : 98 dk
 Türkiye              : 108 yapım (14. sıra)
========================================================
```

---

## 📁 Proje Yapısı

```
netflix-data-analysis/
│
├── data/
│   ├── raw/netflix_titles.csv            # Ham veri
│   └── processed/netflix_clean.csv       # Temizlenmiş + türetilmiş sütunlar
│
├── notebooks/
│   └── eda.ipynb                         # Adım adım keşifsel analiz
│
├── reports/
│   ├── analysis_report.md                # Otomatik rapor
│   ├── figures/                          # Dashboard + 15 grafik
│   └── tables/                           # 19 CSV tablo (veri kalitesi dahil)
│
├── src/
│   ├── config.py                         # Yollar, yaş grupları, ülke çevirileri, renkler
│   ├── data_loader.py                    # Okuma, şema doğrulama, veri kalitesi raporu
│   ├── cleaning.py                       # Temizleme, süre ayrıştırma, explode
│   ├── analysis.py                       # 19 analiz fonksiyonu
│   ├── visualization.py                  # Grafikler + dashboard
│   └── report.py                         # Markdown rapor + CSV tablolar
│
├── tests/                                # 33 test
├── .github/workflows/tests.yml           # GitHub Actions CI
├── main.py
└── requirements.txt
```

---

## 🧹 Veri Temizleme

| Sorun | Örnek | Çözüm |
| --- | --- | --- |
| Çoklu değerli hücreler | `"United States, India"` | `split_list` + `explode_column` ile her değer bir satır |
| Tek sütunda iki birim | `"90 min"`, `"3 Seasons"` | Regex ile `movie_minutes` ve `show_seasons` olarak ayrıldı |
| Baştaki boşluklu tarihler | `" August 4, 2017"` | Boşluk temizlenip `%B %d, %Y` ile ayrıştırıldı |
| Mantıksız gecikme | Eklenme yılı < yapım yılı (12 kayıt) | Gecikme değeri boş bırakıldı |
| Kaymış süre bilgisi | `rating="74 min"`, `duration=NaN` | `fix_shifted_ratings` ile yer değiştirildi (Kaggle'ın yeni sürümünde görülür) |
| 14 farklı yaş sınırı kodu | `TV-Y7-FV`, `PG-13`, `NC-17` ... | 5 anlaşılır hedef kitle grubuna indirildi |
| Eksik 2021 yılı | Veri 16 Ocak 2021'de bitiyor | Yıllık trendlerde son tam yıl 2020 |

**Türetilen sütunlar:** `year_added`, `month_added`, `added_lag_years`, `release_decade`, `movie_minutes`, `show_seasons`, `rating_group`, `n_countries`, `primary_country`, `n_genres`, `n_cast`

---

## 📊 Yapılan Analizler

| Konu | Fonksiyonlar |
| --- | --- |
| Genel bakış | `overview` |
| Zaman | `additions_by_year`, `additions_by_month`, `release_vs_added`, `originals_trend` |
| Ülkeler | `top_countries`, `country_growth`, `coproduction_stats`, `country_spotlight` |
| Türler | `top_genres`, `genre_pairs`, `genre_trends` |
| Hedef kitle | `rating_distribution`, `rating_by_country` |
| Süre | `movie_duration_stats`, `duration_by_genre`, `season_distribution` |
| Kişiler | `top_people` (yönetmen / oyuncu) |
| Metin | `description_keywords` (stopword temizliği, içerik başına bir kez sayım) |

---

## 📈 Grafikler

| Yıllara göre eklenen içerik | Ülkeler |
| --- | --- |
| ![](reports/figures/02_yillara_gore_eklenen.png) | ![](reports/figures/03_ulkeler.png) |

| Eklenme gecikmesi | Ülkelere göre hedef kitle |
| --- | --- |
| ![](reports/figures/09_eklenme_gecikmesi.png) | ![](reports/figures/13_ulkelere_gore_hedef_kitle.png) |

| Film süresi | Sezon sayısı |
| --- | --- |
| ![](reports/figures/07_film_suresi.png) | ![](reports/figures/08_sezon_sayisi.png) |

| Ülke büyümesi | Türkiye |
| --- | --- |
| ![](reports/figures/12_ulke_buyumesi.png) | ![](reports/figures/14_turkiye.png) |

| Aylık desen | Anahtar kelimeler |
| --- | --- |
| ![](reports/figures/10_aylik_desen.png) | ![](reports/figures/15_anahtar_kelimeler.png) |

![Tür trendleri](reports/figures/11_tur_trendleri.png)

---

## 🧪 Testler

```bash
pytest -v
```

| Dosya | Kapsam |
| --- | --- |
| `test_cleaning.py` | Liste ayrıştırma, süre regex'i, kaymış rating düzeltmesi, şema doğrulama, türetilen sütunlar, girdinin değişmediği |
| `test_analysis.py` | Elle hesaplanabilen 5 satırlık veriyle analizler + gerçek veride tutarlılık kontrolleri (yüzdelerin 100'e tamamlanması, toplamların eşleşmesi) |

Her push'ta GitHub Actions testleri Python 3.10, 3.11 ve 3.12 üzerinde çalıştırır.

---

## 🛠 Kullanılan Teknikler

- **Veri temizleme:** regex ile ayrıştırma, tarih biçimleri, `explode` ile çoklu değerli sütunlar, nullable integer (`Int64`)
- **Veri işleme:** `groupby`, `pivot_table`, `crosstab` (normalize), `pd.cut` ile gruplama, `Counter` + `combinations` ile tür çiftleri
- **Metin analizi:** küçük harfe çevirme, noktalama temizliği, stopword filtresi, belge frekansı
- **Görselleştirme:** yığılmış bar, donut, ısı haritası, %100 yığılmış yatay bar, histogram, KPI kartlı dashboard
- **Yazılım:** modüler yapı, şema doğrulama ve özel hata sınıfı, pytest fixture/parametrize, GitHub Actions CI

---

## ⚠️ Sınırlılıklar

- Veri, Netflix'in **ABD kataloğunun** 2021 başındaki halidir; ülkeye göre katalog farklıdır ve kaldırılan içerikler veride yoktur.
- `country` yapımcı ülkeyi gösterir, izlenme bilgisi içermez. İzlenme/popülerlik verisi olmadığı için "en çok izlenen" sorusu cevaplanamaz.
- Ortak yapımlar her ülkeye ayrı ayrı sayıldığı için ülke toplamları içerik sayısından fazladır.

---

## 👤 Yazar

**Ferhat Akyüz** — Junior Data Analyst

[GitHub](https://github.com/FerhatAkyuz) · [E-posta](mailto:ferhatakyuz151@icloud.com)

## 📄 Lisans

Kod [MIT Lisansı](LICENSE) ile lisanslanmıştır. Veri setinin lisansı için kaynağına bakınız.
