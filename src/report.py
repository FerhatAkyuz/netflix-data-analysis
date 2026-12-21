"""
Analiz tablolarını CSV'ye aktarır ve bulguları içeren Markdown raporu yazar.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from src import analysis, config


def _md_table(df: pd.DataFrame, index: bool = True) -> str:
    """tabulate bağımlılığı olmadan DataFrame -> Markdown tablo."""
    data = df.reset_index() if index else df.copy()
    lines = ["| " + " | ".join(str(c) for c in data.columns) + " |",
             "| " + " | ".join("---" for _ in data.columns) + " |"]
    for row in data.itertuples(index=False):
        cells = []
        for v in row:
            if isinstance(v, float):
                cells.append("" if pd.isna(v) else (f"{v:,.0f}" if v.is_integer() else f"{v:,.1f}"))
            else:
                cells.append(str(v))
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def build_tables(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    return {
        "yillara_gore_eklenen": analysis.additions_by_year(df),
        "aylara_gore_eklenen": analysis.additions_by_month(df),
        "eklenme_gecikmesi": analysis.release_vs_added(df),
        "yeni_icerik_trendi": analysis.originals_trend(df),
        "ulkeler": analysis.top_countries(df, 20),
        "ulke_buyumesi": analysis.country_growth(df),
        "film_turleri": analysis.top_genres(df, "Movie", 20),
        "dizi_turleri": analysis.top_genres(df, "TV Show", 20),
        "tur_ciftleri": analysis.genre_pairs(df, 20),
        "tur_trendleri": analysis.genre_trends(df),
        "yas_gruplari": analysis.rating_distribution(df),
        "ulkelere_gore_yas_gruplari": analysis.rating_by_country(df),
        "film_suresi_on_yillar": analysis.movie_duration_stats(df),
        "turlere_gore_film_suresi": analysis.duration_by_genre(df),
        "sezon_dagilimi": analysis.season_distribution(df),
        "en_cok_icerikli_yonetmenler": analysis.top_people(df, "director", 15),
        "en_cok_icerikli_oyuncular": analysis.top_people(df, "cast", 15),
        "anahtar_kelimeler": analysis.description_keywords(df, n=30),
    }


def export_tables(tables: dict[str, pd.DataFrame], out_dir: Path = config.TABLES_DIR) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, table in tables.items():
        table.to_csv(out_dir / f"{name}.csv", encoding="utf-8")


def build_report(df: pd.DataFrame, cleaning_info: dict) -> str:
    ov = analysis.overview(df)
    yearly = analysis.additions_by_year(df)
    co = analysis.coproduction_stats(df)
    tr = analysis.country_spotlight(df, "Turkey")
    lag = analysis.release_vs_added(df)

    def fmt_dict(d: dict) -> str:
        return ", ".join(f"{k} ({v})" for k, v in d.items())

    lines = [
        "# 🎬 Netflix Kataloğu – Analiz Raporu",
        "",
        "> Bu rapor `python main.py` komutuyla otomatik üretilmiştir.",
        "",
        "## 1. Veri ve Temizleme",
        "",
        "| Adım | Sonuç |",
        "| --- | --- |",
        f"| Toplam kayıt | {cleaning_info['satir']:,} |",
        f"| Eklenme tarihi olmayan | {cleaning_info['tarihi_olmayan_kayit']} |",
        f"| Ülkesi bilinmeyen | {cleaning_info['ulkesi_olmayan_kayit']} |",
        f"| Yönetmeni bilinmeyen | {cleaning_info['yonetmeni_olmayan_kayit']} |",
        f"| Eklenme yılı yapım yılından önce (hatalı) | {cleaning_info['negatif_gecikme_temizlendi']} |",
        "",
        f"Veri {ov['son_eklenme']} tarihinde kesildiği için yıllık trendlerde "
        f"son tam yıl **{config.LAST_FULL_YEAR}** kabul edilmiştir.",
        "",
        "## 2. Genel Bakış",
        "",
        "| Metrik | Değer |",
        "| --- | --- |",
        f"| Toplam içerik | {ov['toplam_icerik']:,} |",
        f"| Film / Dizi | {ov['film']:,} / {ov['dizi']:,} (%{ov['film_orani']} film) |",
        f"| Ülke sayısı | {ov['ulke_sayisi']} |",
        f"| Tür sayısı | {ov['tur_sayisi']} |",
        f"| En eski yapım | {ov['en_eski_yapim']} |",
        f"| Ortalama / medyan film süresi | {ov['ortalama_film_suresi']} / {ov['medyan_film_suresi']:.0f} dk |",
        f"| Tek sezonluk dizi oranı | %{ov['tek_sezon_dizi_orani']} |",
        f"| Ortak yapım oranı | %{co['ortak_yapim_yuzde']} ({co['ortak_yapim_sayisi']} içerik) |",
        "",
        "## 3. Katalog Büyümesi",
        "",
        _md_table(yearly),
        "",
        f"Yıllık eklenen içerik 2016'dan 2019'a **{yearly.loc[2019, 'toplam'] / yearly.loc[2016, 'toplam']:.1f} katına** "
        f"çıktı; 2020'de ise **%{abs(yearly.loc[2020, 'yillik_degisim_yuzde'])}** geriledi. "
        f"2018'den 2020'ye dizilerin payı %{yearly.loc[2018, 'dizi_payi_yuzde']} → "
        f"%{yearly.loc[2020, 'dizi_payi_yuzde']} oldu.",
        "",
        "### Eklenme gecikmesi (yapım yılı → Netflix)",
        "",
        _md_table(lag),
        "",
        f"Dizilerin **%{lag.loc['Aynı yıl', 'dizi_yuzde']}**'i yapıldığı yıl kataloğa giriyor; "
        f"filmlerde bu oran %{lag.loc['Aynı yıl', 'film_yuzde']}. Netflix eski film arşivlerini "
        "lisanslarken dizilerde güncel/orijinal içeriğe ağırlık veriyor.",
        "",
        "### Aylara göre eklenme",
        "",
        _md_table(analysis.additions_by_month(df)),
        "",
        "## 4. Ülkeler",
        "",
        _md_table(analysis.top_countries(df, 15)),
        "",
        "Japonya ve Güney Kore'nin kataloğu dizi ağırlıklı (anime ve K-drama), "
        "Hindistan ve Mısır'ınki ise neredeyse tamamen film.",
        "",
        "## 5. Türler",
        "",
        "### Film türleri",
        "",
        _md_table(analysis.top_genres(df, "Movie", 10)),
        "",
        "### Dizi türleri",
        "",
        _md_table(analysis.top_genres(df, "TV Show", 10)),
        "",
        "### En sık birlikte görülen türler",
        "",
        _md_table(analysis.genre_pairs(df, 10), index=False),
        "",
        "## 6. Hedef Kitle",
        "",
        _md_table(analysis.rating_distribution(df)),
        "",
        _md_table(analysis.rating_by_country(df)),
        "",
        "## 7. Süre",
        "",
        _md_table(analysis.movie_duration_stats(df)),
        "",
        _md_table(analysis.duration_by_genre(df)),
        "",
        _md_table(analysis.season_distribution(df)),
        "",
        "## 8. Yönetmenler ve Oyuncular",
        "",
        _md_table(analysis.top_people(df, "director")),
        "",
        _md_table(analysis.top_people(df, "cast")),
        "",
        "## 9. 🇹🇷 Türkiye Odağı",
        "",
        "| Metrik | Değer |",
        "| --- | --- |",
        f"| İçerik | {tr['icerik']} ({tr['film']} film, {tr['dizi']} dizi) |",
        f"| Katalog payı | %{tr['katalog_payi_yuzde']} |",
        f"| Ülkeler arası sıra | {tr['ulke_sirasi']}. |",
        f"| En çok eklendiği yıl | {tr['en_cok_eklenen_yil']} |",
        f"| Medyan film süresi | {tr['medyan_film_suresi']:.0f} dk |",
        f"| En sık türler | {fmt_dict(tr['en_sik_turler'])} |",
        f"| En sık yönetmenler | {fmt_dict(tr['en_sik_yonetmenler'])} |",
        f"| En sık oyuncular | {fmt_dict(tr['en_sik_oyuncular'])} |",
        "",
        "## 10. Açıklamalarda En Sık Geçen Kelimeler",
        "",
        _md_table(analysis.description_keywords(df, n=15), index=False),
        "",
    ]
    return "\n".join(lines)


def write_report(df: pd.DataFrame, cleaning_info: dict, path: Path = config.REPORT_PATH) -> Path:
    export_tables(build_tables(df))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(build_report(df, cleaning_info), encoding="utf-8")
    return path
