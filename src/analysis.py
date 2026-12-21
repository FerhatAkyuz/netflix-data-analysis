"""
Netflix kataloğu analizleri.

Tüm fonksiyonlar `cleaning.clean()` çıktısını alır, DataFrame veya sözlük
döndürür ve dosya yazmaz.
"""
from __future__ import annotations

from collections import Counter
from itertools import combinations

import pandas as pd

from src import config
from src.cleaning import explode_column, split_list


# ---------------------------------------------------------------------------
# Genel bakış
# ---------------------------------------------------------------------------
def overview(df: pd.DataFrame) -> dict:
    movies = df[df["type"] == "Movie"]
    shows = df[df["type"] == "TV Show"]
    return {
        "toplam_icerik": int(len(df)),
        "film": int(len(movies)),
        "dizi": int(len(shows)),
        "film_orani": round(len(movies) / len(df) * 100, 1),
        "ulke_sayisi": int(explode_column(df, "country")["country"].nunique()),
        "tur_sayisi": int(explode_column(df, "listed_in", "genre")["genre"].nunique()),
        "ilk_eklenme": df["date_added"].min().date().isoformat(),
        "son_eklenme": df["date_added"].max().date().isoformat(),
        "en_eski_yapim": int(df["release_year"].min()),
        "ortalama_film_suresi": round(float(movies["movie_minutes"].mean()), 1),
        "medyan_film_suresi": float(movies["movie_minutes"].median()),
        "tek_sezon_dizi_orani": round(float((shows["show_seasons"] == 1).mean() * 100), 1),
        "medyan_eklenme_gecikmesi": float(df["added_lag_years"].median()),
    }


# ---------------------------------------------------------------------------
# Zaman analizleri
# ---------------------------------------------------------------------------
def additions_by_year(df: pd.DataFrame, last_full_year: int = config.LAST_FULL_YEAR) -> pd.DataFrame:
    """Yıllara göre kataloğa eklenen film/dizi sayısı ve dizi payı."""
    d = df[df["year_added"].notna() & (df["year_added"] <= last_full_year)]
    out = d.pivot_table(index="year_added", columns="type", values="show_id",
                        aggfunc="count", fill_value=0)
    out = out.reindex(columns=config.CONTENT_TYPES, fill_value=0)
    out.columns = ["film", "dizi"]
    out["toplam"] = out["film"] + out["dizi"]
    out["dizi_payi_yuzde"] = (out["dizi"] / out["toplam"] * 100).round(1)
    out["yillik_degisim_yuzde"] = (out["toplam"].pct_change() * 100).round(1)
    out["kumulatif"] = out["toplam"].cumsum()
    out.index = out.index.astype(int)
    out.index.name = "yil"
    return out


def additions_by_month(df: pd.DataFrame) -> pd.DataFrame:
    """Aylara göre eklenen içerik (tüm yılların toplamı): mevsimsellik."""
    d = df[df["month_added"].notna()]
    out = d.groupby("month_added").agg(toplam=("show_id", "count"))
    out["pay_yuzde"] = (out["toplam"] / out["toplam"].sum() * 100).round(2)
    out.index = [config.MONTH_NAMES_TR[int(m) - 1] for m in out.index]
    out.index.name = "ay"
    return out


def release_vs_added(df: pd.DataFrame) -> pd.DataFrame:
    """Yapım yılı ile Netflix'e eklenme yılı arasındaki gecikmenin dağılımı."""
    bins = [-1, 0, 1, 5, 10, 20, 200]
    labels = ["Aynı yıl", "1 yıl", "2-5 yıl", "6-10 yıl", "11-20 yıl", "20+ yıl"]
    d = df[df["added_lag_years"].notna()].copy()
    d["gecikme"] = pd.cut(d["added_lag_years"].astype(int), bins=bins, labels=labels)
    out = d.pivot_table(index="gecikme", columns="type", values="show_id",
                        aggfunc="count", fill_value=0, observed=False)
    out = out.reindex(columns=config.CONTENT_TYPES, fill_value=0)
    out.columns = ["film", "dizi"]
    for col in ["film", "dizi"]:
        out[f"{col}_yuzde"] = (out[col] / out[col].sum() * 100).round(1)
    return out


def originals_trend(df: pd.DataFrame) -> pd.DataFrame:
    """Yayın yılı = eklenme yılı olan içeriklerin payı (yeni/orijinal içerik eğilimi)."""
    d = df[df["year_added"].between(2015, config.LAST_FULL_YEAR)]
    out = d.groupby("year_added").apply(
        lambda g: pd.Series({
            "toplam": len(g),
            "ayni_yil": int((g["added_lag_years"] == 0).sum()),
        }), include_groups=False)
    out["ayni_yil_yuzde"] = (out["ayni_yil"] / out["toplam"] * 100).round(1)
    out.index = out.index.astype(int)
    out.index.name = "yil"
    return out


# ---------------------------------------------------------------------------
# Ülke analizleri
# ---------------------------------------------------------------------------
def top_countries(df: pd.DataFrame, n: int = 15) -> pd.DataFrame:
    """En çok içerik üreten ülkeler (ortak yapımlar her ülkeye sayılır)."""
    ex = explode_column(df, "country")
    out = ex.pivot_table(index="country", columns="type", values="show_id",
                         aggfunc="count", fill_value=0)
    out = out.reindex(columns=config.CONTENT_TYPES, fill_value=0)
    out.columns = ["film", "dizi"]
    out["toplam"] = out["film"] + out["dizi"]
    out["dizi_payi_yuzde"] = (out["dizi"] / out["toplam"] * 100).round(1)
    out = out.sort_values("toplam", ascending=False).head(n)
    out.index.name = "ulke"
    return out


def country_growth(df: pd.DataFrame, countries: list[str] | None = None,
                   start: int = 2016) -> pd.DataFrame:
    """Seçili ülkelerin yıllara göre eklenen içerik sayısı."""
    ex = explode_column(df, "country")
    ex = ex[ex["year_added"].between(start, config.LAST_FULL_YEAR)]
    if countries is None:
        countries = top_countries(df, 6).index.tolist()
    ex = ex[ex["country"].isin(countries)]
    out = ex.pivot_table(index="year_added", columns="country", values="show_id",
                         aggfunc="count", fill_value=0)[countries]
    out.index = out.index.astype(int)
    out.index.name = "yil"
    return out


def coproduction_stats(df: pd.DataFrame) -> dict:
    d = df[df["n_countries"] > 0]
    return {
        "ortak_yapim_sayisi": int((d["n_countries"] > 1).sum()),
        "ortak_yapim_yuzde": round(float((d["n_countries"] > 1).mean() * 100), 1),
        "en_cok_ulkeli_yapim": d.loc[d["n_countries"].idxmax(), "title"],
        "en_cok_ulke_sayisi": int(d["n_countries"].max()),
    }


# ---------------------------------------------------------------------------
# Tür (genre) analizleri
# ---------------------------------------------------------------------------
def top_genres(df: pd.DataFrame, content_type: str | None = None, n: int = 15) -> pd.DataFrame:
    d = df if content_type is None else df[df["type"] == content_type]
    ex = explode_column(d, "listed_in", "genre")
    out = ex["genre"].value_counts().head(n).to_frame("adet")
    out["icerik_yuzde"] = (out["adet"] / len(d) * 100).round(1)
    out.index.name = "tur"
    return out


def genre_pairs(df: pd.DataFrame, n: int = 15) -> pd.DataFrame:
    """En sık birlikte görülen tür çiftleri."""
    counter: Counter = Counter()
    for genres in df["listed_in"].map(split_list):
        for pair in combinations(sorted(set(genres)), 2):
            counter[pair] += 1
    rows = [{"tur_1": a, "tur_2": b, "adet": c} for (a, b), c in counter.most_common(n)]
    return pd.DataFrame(rows)


def genre_trends(df: pd.DataFrame, genres: list[str] | None = None,
                 start: int = 2016) -> pd.DataFrame:
    """Seçili türlerin yıllık eklenen içerikteki payı (%)."""
    d = df[df["year_added"].between(start, config.LAST_FULL_YEAR)]
    ex = explode_column(d, "listed_in", "genre")
    if genres is None:
        genres = top_genres(df, n=6).index.tolist()
    totals = d.groupby("year_added").size()
    counts = ex[ex["genre"].isin(genres)].pivot_table(
        index="year_added", columns="genre", values="show_id", aggfunc="count", fill_value=0)
    out = (counts.div(totals, axis=0) * 100).round(1)[genres]
    out.index = out.index.astype(int)
    out.index.name = "yil"
    return out


# ---------------------------------------------------------------------------
# Yaş sınırı ve süre
# ---------------------------------------------------------------------------
def rating_distribution(df: pd.DataFrame) -> pd.DataFrame:
    out = df.pivot_table(index="rating_group", columns="type", values="show_id",
                         aggfunc="count", fill_value=0)
    out = out.reindex(index=config.RATING_GROUP_ORDER, columns=config.CONTENT_TYPES,
                      fill_value=0)
    out.columns = ["film", "dizi"]
    out["toplam"] = out["film"] + out["dizi"]
    out["pay_yuzde"] = (out["toplam"] / out["toplam"].sum() * 100).round(1)
    out.index.name = "yas_grubu"
    return out


def rating_by_country(df: pd.DataFrame, countries: list[str] | None = None) -> pd.DataFrame:
    """Ülkelere göre yaş grubu dağılımı (satır yüzdesi)."""
    ex = explode_column(df, "country")
    if countries is None:
        countries = top_countries(df, 8).index.tolist()
    ex = ex[ex["country"].isin(countries)]
    out = pd.crosstab(ex["country"], ex["rating_group"], normalize="index") * 100
    out = out.reindex(index=countries, columns=config.RATING_GROUP_ORDER, fill_value=0)
    out.index.name = "ulke"
    return out.round(1)


def movie_duration_stats(df: pd.DataFrame) -> pd.DataFrame:
    """Yapım on yıllarına göre film süresi istatistikleri."""
    movies = df[(df["type"] == "Movie") & df["movie_minutes"].notna()]
    out = movies.groupby("release_decade")["movie_minutes"].agg(
        ["count", "mean", "median", "min", "max"])
    out.columns = ["film_sayisi", "ortalama_dk", "medyan_dk", "min_dk", "max_dk"]
    out = out[out["film_sayisi"] >= 10]
    out.index = [f"{int(d)}'ler" for d in out.index]
    out.index.name = "on_yil"
    return out.round(1)


def duration_by_genre(df: pd.DataFrame, n: int = 12) -> pd.DataFrame:
    """Film türlerine göre medyan süre."""
    movies = df[(df["type"] == "Movie") & df["movie_minutes"].notna()]
    ex = explode_column(movies, "listed_in", "genre")
    out = ex.groupby("genre")["movie_minutes"].agg(["count", "median", "mean"])
    out.columns = ["film_sayisi", "medyan_dk", "ortalama_dk"]
    out = out[out["film_sayisi"] >= 50].sort_values("medyan_dk", ascending=False).head(n)
    out.index.name = "tur"
    return out.round(1)


def season_distribution(df: pd.DataFrame) -> pd.DataFrame:
    shows = df[(df["type"] == "TV Show") & df["show_seasons"].notna()]
    s = shows["show_seasons"].astype(int).clip(upper=6)
    out = s.value_counts().sort_index().to_frame("dizi_sayisi")
    out.index = [f"{i}" if i < 6 else "6+" for i in out.index]
    out["pay_yuzde"] = (out["dizi_sayisi"] / out["dizi_sayisi"].sum() * 100).round(1)
    out.index.name = "sezon"
    return out


# ---------------------------------------------------------------------------
# Kişiler
# ---------------------------------------------------------------------------
def top_people(df: pd.DataFrame, column: str, n: int = 10,
               content_type: str | None = None) -> pd.DataFrame:
    """En çok içeriği olan yönetmen / oyuncular."""
    d = df if content_type is None else df[df["type"] == content_type]
    ex = explode_column(d, column, "kisi")
    out = ex.groupby("kisi").agg(
        icerik=("show_id", "nunique"),
        ana_ulke=("primary_country", lambda s: s.mode().iloc[0] if s.notna().any() else None))
    out = out.sort_values("icerik", ascending=False).head(n)
    return out


# ---------------------------------------------------------------------------
# Türkiye odağı
# ---------------------------------------------------------------------------
def country_spotlight(df: pd.DataFrame, country: str = "Turkey") -> dict:
    """Bir ülkenin Netflix kataloğundaki profili."""
    mask = df["country"].map(lambda v: country in split_list(v))
    d = df[mask]
    if d.empty:
        return {"icerik": 0}
    genres = explode_column(d, "listed_in", "genre")["genre"].value_counts().head(5)
    rank = top_countries(df, 200).index.get_loc(country) + 1
    return {
        "icerik": int(len(d)),
        "film": int((d["type"] == "Movie").sum()),
        "dizi": int((d["type"] == "TV Show").sum()),
        "katalog_payi_yuzde": round(len(d) / len(df) * 100, 2),
        "ulke_sirasi": int(rank),
        "en_cok_eklenen_yil": int(d["year_added"].mode().iloc[0]),
        "medyan_film_suresi": float(d["movie_minutes"].median()),
        "en_sik_turler": genres.to_dict(),
        "en_sik_yonetmenler": explode_column(d, "director")["director"]
        .value_counts().head(5).to_dict(),
        "en_sik_oyuncular": explode_column(d, "cast")["cast"].value_counts().head(5).to_dict(),
        "yillara_gore": {int(k): int(v) for k, v in d[d["year_added"] <= config.LAST_FULL_YEAR]
                         ["year_added"].value_counts().sort_index().items()},
    }


# ---------------------------------------------------------------------------
# Metin analizi
# ---------------------------------------------------------------------------
def description_keywords(df: pd.DataFrame, content_type: str | None = None,
                         n: int = 20, min_len: int = 4) -> pd.DataFrame:
    """Açıklama metinlerinde en sık geçen anlamlı kelimeler."""
    d = df if content_type is None else df[df["type"] == content_type]
    words = (d["description"].dropna().str.lower()
             .str.replace(r"[^a-z\s]", " ", regex=True).str.split())
    counter: Counter = Counter(
        w for ws in words for w in set(ws)
        if len(w) >= min_len and w not in config.STOPWORDS)
    out = pd.DataFrame(counter.most_common(n), columns=["kelime", "icerik_sayisi"])
    out["icerik_yuzde"] = (out["icerik_sayisi"] / len(d) * 100).round(1)
    return out
