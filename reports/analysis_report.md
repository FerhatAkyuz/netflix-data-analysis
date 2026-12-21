# 🎬 Netflix Kataloğu – Analiz Raporu

> Bu rapor `python main.py` komutuyla otomatik üretilmiştir.

## 1. Veri ve Temizleme

| Adım | Sonuç |
| --- | --- |
| Toplam kayıt | 7,787 |
| Eklenme tarihi olmayan | 10 |
| Ülkesi bilinmeyen | 507 |
| Yönetmeni bilinmeyen | 2389 |
| Eklenme yılı yapım yılından önce (hatalı) | 12 |

Veri 2021-01-16 tarihinde kesildiği için yıllık trendlerde son tam yıl **2020** kabul edilmiştir.

## 2. Genel Bakış

| Metrik | Değer |
| --- | --- |
| Toplam içerik | 7,787 |
| Film / Dizi | 5,377 / 2,410 (%69.1 film) |
| Ülke sayısı | 117 |
| Tür sayısı | 42 |
| En eski yapım | 1925 |
| Ortalama / medyan film süresi | 99.3 / 98 dk |
| Tek sezonluk dizi oranı | %66.7 |
| Ortak yapım oranı | %15.8 (1150 içerik) |

## 3. Katalog Büyümesi

| yil | film | dizi | toplam | dizi_payi_yuzde | yillik_degisim_yuzde | kumulatif |
| --- | --- | --- | --- | --- | --- | --- |
| 2008 | 1 | 1 | 2 | 50 |  | 2 |
| 2009 | 2 | 0 | 2 | 0 | 0 | 4 |
| 2010 | 1 | 0 | 1 | 0 | -50 | 5 |
| 2011 | 13 | 0 | 13 | 0 | 1,200 | 18 |
| 2012 | 3 | 0 | 3 | 0 | -76.9 | 21 |
| 2013 | 6 | 5 | 11 | 45.5 | 266.7 | 32 |
| 2014 | 19 | 6 | 25 | 24 | 127.3 | 57 |
| 2015 | 58 | 30 | 88 | 34.1 | 252 | 145 |
| 2016 | 258 | 185 | 443 | 41.8 | 403.4 | 588 |
| 2017 | 864 | 361 | 1225 | 29.5 | 176.5 | 1813 |
| 2018 | 1255 | 430 | 1685 | 25.5 | 37.6 | 3498 |
| 2019 | 1497 | 656 | 2153 | 30.5 | 27.8 | 5651 |
| 2020 | 1312 | 697 | 2009 | 34.7 | -6.7 | 7660 |

Yıllık eklenen içerik 2016'dan 2019'a **4.9 katına** çıktı; 2020'de ilk kez **%6.7** geriledi. Aynı dönemde dizilerin payı %25.5'ten %34.7'e yükseldi.

### Eklenme gecikmesi (yapım yılı → Netflix)

| gecikme | film | dizi | film_yuzde | dizi_yuzde |
| --- | --- | --- | --- | --- |
| Aynı yıl | 1614 | 1211 | 30 | 50.7 |
| 1 yıl | 1087 | 398 | 20.2 | 16.7 |
| 2-5 yıl | 1169 | 476 | 21.7 | 19.9 |
| 6-10 yıl | 616 | 188 | 11.5 | 7.9 |
| 11-20 yıl | 510 | 82 | 9.5 | 3.4 |
| 20+ yıl | 379 | 35 | 7.1 | 1.5 |

Dizilerin **%50.7**'i yapıldığı yıl kataloğa giriyor; filmlerde bu oran %30.0. Netflix eski film arşivlerini lisanslarken dizilerde güncel/orijinal içeriğe ağırlık veriyor.

### Aylara göre eklenme

| ay | toplam | pay_yuzde |
| --- | --- | --- |
| Ocak | 757 | 9.7 |
| Şubat | 472 | 6.1 |
| Mart | 669 | 8.6 |
| Nisan | 601 | 7.7 |
| Mayıs | 543 | 7.0 |
| Haziran | 542 | 7.0 |
| Temmuz | 600 | 7.7 |
| Ağustos | 618 | 8.0 |
| Eylül | 619 | 8.0 |
| Ekim | 785 | 10.1 |
| Kasım | 738 | 9.5 |
| Aralık | 833 | 10.7 |

## 4. Ülkeler

| ulke | film | dizi | toplam | dizi_payi_yuzde |
| --- | --- | --- | --- | --- |
| United States | 2431 | 866 | 3297 | 26.3 |
| India | 915 | 75 | 990 | 7.6 |
| United Kingdom | 467 | 256 | 723 | 35.4 |
| Canada | 286 | 126 | 412 | 30.6 |
| France | 265 | 84 | 349 | 24.1 |
| Japan | 103 | 184 | 287 | 64.1 |
| Spain | 158 | 57 | 215 | 26.5 |
| South Korea | 55 | 157 | 212 | 74.1 |
| Germany | 157 | 42 | 199 | 21.1 |
| Mexico | 101 | 53 | 154 | 34.4 |
| China | 102 | 45 | 147 | 30.6 |
| Australia | 84 | 60 | 144 | 41.7 |
| Egypt | 97 | 13 | 110 | 11.8 |
| Turkey | 80 | 28 | 108 | 25.9 |
| Hong Kong | 97 | 5 | 102 | 4.9 |

Japonya ve Güney Kore'nin kataloğu dizi ağırlıklı (anime ve K-drama), Hindistan ve Mısır'ınki ise neredeyse tamamen film.

## 5. Türler

### Film türleri

| tur | adet | icerik_yuzde |
| --- | --- | --- |
| International Movies | 2437 | 45.3 |
| Dramas | 2106 | 39.2 |
| Comedies | 1471 | 27.4 |
| Documentaries | 786 | 14.6 |
| Action & Adventure | 721 | 13.4 |
| Independent Movies | 673 | 12.5 |
| Children & Family Movies | 532 | 9.9 |
| Romantic Movies | 531 | 9.9 |
| Thrillers | 491 | 9.1 |
| Stand-Up Comedy | 329 | 6.1 |

### Dizi türleri

| tur | adet | icerik_yuzde |
| --- | --- | --- |
| International TV Shows | 1199 | 49.8 |
| TV Dramas | 704 | 29.2 |
| TV Comedies | 525 | 21.8 |
| Crime TV Shows | 427 | 17.7 |
| Kids' TV | 414 | 17.2 |
| Docuseries | 353 | 14.6 |
| Romantic TV Shows | 333 | 13.8 |
| British TV Shows | 232 | 9.6 |
| Reality TV | 222 | 9.2 |
| Korean TV Shows | 150 | 6.2 |

### En sık birlikte görülen türler

| tur_1 | tur_2 | adet |
| --- | --- | --- |
| Dramas | International Movies | 1295 |
| Comedies | International Movies | 732 |
| Dramas | Independent Movies | 514 |
| International TV Shows | TV Dramas | 469 |
| Comedies | Dramas | 436 |
| Action & Adventure | International Movies | 353 |
| International Movies | Romantic Movies | 330 |
| International TV Shows | Romantic TV Shows | 285 |
| Crime TV Shows | International TV Shows | 269 |
| Documentaries | International Movies | 263 |

## 6. Hedef Kitle

| yas_grubu | film | dizi | toplam | pay_yuzde |
| --- | --- | --- | --- | --- |
| Çocuk | 367 | 423 | 790 | 10.1 |
| Aile | 752 | 301 | 1053 | 13.5 |
| Genç (14+) | 1658 | 659 | 2317 | 29.8 |
| Yetişkin (17+) | 2511 | 1020 | 3531 | 45.3 |
| Derecesiz | 89 | 7 | 96 | 1.2 |

| ulke | Çocuk | Aile | Genç (14+) | Yetişkin (17+) | Derecesiz |
| --- | --- | --- | --- | --- | --- |
| United States | 11.4 | 15 | 24.4 | 47.7 | 1.5 |
| India | 3.2 | 14.8 | 55.7 | 25.4 | 0.9 |
| United Kingdom | 8.9 | 17.4 | 22.5 | 49.4 | 1.8 |
| Canada | 24.3 | 15 | 18.2 | 41 | 1.5 |
| France | 13.5 | 8.3 | 18.6 | 57.9 | 1.7 |
| Japan | 12.5 | 19.9 | 32.1 | 35.2 | 0.3 |
| Spain | 4.2 | 6.5 | 10.7 | 78.1 | 0.5 |
| South Korea | 11.3 | 9.4 | 34.9 | 42.5 | 1.9 |

## 7. Süre

| on_yil | film_sayisi | ortalama_dk | medyan_dk | min_dk | max_dk |
| --- | --- | --- | --- | --- | --- |
| 1940'ler | 13 | 51.4 | 52 | 18 | 82 |
| 1950'ler | 11 | 107.1 | 108 | 73 | 143 |
| 1960'ler | 22 | 142.4 | 141.5 | 66 | 228 |
| 1970'ler | 63 | 119.1 | 112 | 25 | 253 |
| 1980'ler | 99 | 116.4 | 104 | 48 | 233 |
| 1990'ler | 194 | 113.9 | 108 | 28 | 204 |
| 2000'ler | 601 | 112.6 | 108 | 25 | 224 |
| 2010'ler | 3951 | 96.8 | 96 | 3 | 312 |
| 2020'ler | 423 | 89.5 | 94 | 5 | 190 |

| tur | film_sayisi | medyan_dk | ortalama_dk |
| --- | --- | --- | --- |
| Classic Movies | 103 | 112 | 115.6 |
| Dramas | 2106 | 109 | 113.4 |
| Action & Adventure | 721 | 108 | 113.3 |
| International Movies | 2437 | 107 | 110.8 |
| Music & Musicals | 321 | 107 | 108.7 |
| Romantic Movies | 531 | 106 | 110.7 |
| Faith & Spirituality | 57 | 105 | 105.2 |
| Thrillers | 491 | 103 | 106.9 |
| Sci-Fi & Fantasy | 218 | 102 | 105.8 |
| Comedies | 1471 | 101 | 104.6 |
| Cult Movies | 59 | 99 | 104.7 |
| Independent Movies | 673 | 98 | 100.8 |

| sezon | dizi_sayisi | pay_yuzde |
| --- | --- | --- |
| 1 | 1608 | 66.7 |
| 2 | 382 | 15.9 |
| 3 | 184 | 7.6 |
| 4 | 87 | 3.6 |
| 5 | 58 | 2.4 |
| 6+ | 91 | 3.8 |

## 8. Yönetmenler ve Oyuncular

| kisi | icerik | ana_ulke |
| --- | --- | --- |
| Jan Suter | 21 | Mexico |
| Raúl Campos | 19 | Mexico |
| Marcus Raboy | 16 | United States |
| Jay Karas | 15 | United States |
| Cathy Garcia-Molina | 13 | Philippines |
| Youssef Chahine | 12 | Egypt |
| Jay Chapman | 12 | United States |
| Martin Scorsese | 12 | United States |
| Steven Spielberg | 10 | United States |
| Anurag Kashyap | 9 | India |

| kisi | icerik | ana_ulke |
| --- | --- | --- |
| Anupam Kher | 42 | India |
| Shah Rukh Khan | 35 | India |
| Om Puri | 30 | India |
| Naseeruddin Shah | 30 | India |
| Takahiro Sakurai | 29 | Japan |
| Akshay Kumar | 29 | India |
| Yuki Kaji | 27 | Japan |
| Paresh Rawal | 27 | India |
| Amitabh Bachchan | 27 | India |
| Boman Irani | 27 | India |

## 9. 🇹🇷 Türkiye Odağı

| Metrik | Değer |
| --- | --- |
| İçerik | 108 (80 film, 28 dizi) |
| Katalog payı | %1.39 |
| Ülkeler arası sıra | 14. |
| En çok eklendiği yıl | 2017 |
| Medyan film süresi | 104 dk |
| En sık türler | International Movies (77), Comedies (58), International TV Shows (28), Dramas (27), TV Dramas (23) |
| En sık yönetmenler | Hakan Algül (8), Yılmaz Erdoğan (8), Ozan Açıktan (6), Kıvanç Baruönü (5), Ömer Faruk Sorak (3) |
| En sık oyuncular | Demet Akbağ (12), Cezmi Baskın (10), Büşra Pekin (7), Haluk Bilginer (7), Fatih Artman (7) |

## 10. Açıklamalarda En Sık Geçen Kelimeler

| kelime | icerik_sayisi | icerik_yuzde |
| --- | --- | --- |
| family | 549 | 7.1 |
| world | 496 | 6.4 |
| love | 437 | 5.6 |
| friends | 381 | 4.9 |
| documentary | 327 | 4.2 |
| school | 292 | 3.7 |
| father | 286 | 3.7 |
| home | 265 | 3.4 |
| group | 224 | 2.9 |
| girl | 218 | 2.8 |
| take | 204 | 2.6 |
| other | 202 | 2.6 |
| year | 199 | 2.6 |
| city | 196 | 2.5 |
| town | 191 | 2.5 |
