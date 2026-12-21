"""
Veri temizleme ve özellik çıkarma.

Ham veride birçok sütun virgülle ayrılmış çoklu değer içerir
(ör. country = "United States, India"). Analizlerde bu değerler
`explode_column` ile satırlara açılır.
"""
from __future__ import annotations

import re

import numpy as np
import pandas as pd

from src import config

_DURATION_RE = re.compile(r"^\s*(\d+)\s*(min|Season|Seasons)\s*$")


def split_list(value) -> list[str]:
    """'A, B , ,C' -> ['A', 'B', 'C']; NaN -> []"""
    if pd.isna(value):
        return []
    return [part.strip() for part in str(value).split(",") if part.strip()]


def parse_duration(value) -> tuple[float, str | None]:
    """'90 min' -> (90, 'min'), '3 Seasons' -> (3, 'season'), geçersiz -> (nan, None)"""
    if pd.isna(value):
        return np.nan, None
    match = _DURATION_RE.match(str(value))
    if not match:
        return np.nan, None
    number, unit = match.groups()
    return float(number), "min" if unit == "min" else "season"


def fix_shifted_ratings(df: pd.DataFrame) -> pd.DataFrame:
    """Bazı satırlarda süre bilgisi yanlışlıkla 'rating' sütununa girilmiştir
    (ör. rating='74 min', duration=NaN). Bu kayıtları düzeltir."""
    out = df.copy()
    mask = out["rating"].astype(str).str.contains(r"\d+\s*min", na=False) & out["duration"].isna()
    out.loc[mask, "duration"] = out.loc[mask, "rating"]
    out.loc[mask, "rating"] = np.nan
    return out


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Ham veriyi analize hazır hale getirir.

    Eklenen sütunlar:
        date_added (datetime), year_added, month_added, added_lag_years,
        duration_value, duration_unit, movie_minutes, show_seasons,
        rating_group, n_countries, primary_country, n_genres, n_cast,
        release_decade
    """
    out = fix_shifted_ratings(df)

    # Metin sütunlarındaki fazladan boşluklar
    for col in ["type", "title", "director", "cast", "country", "rating",
                "duration", "listed_in", "description"]:
        out[col] = out[col].astype("string").str.strip()
    out["country"] = out["country"].str.strip(", ").replace("", pd.NA)

    # Tarihler
    # Bazı tarihler baştaki boşlukla gelir (" August 4, 2017")
    out["date_added"] = pd.to_datetime(out["date_added"].astype("string").str.strip(),
                                       format=config.DATE_ADDED_FORMAT,
                                       errors="coerce")
    out["year_added"] = out["date_added"].dt.year.astype("Int64")
    out["month_added"] = out["date_added"].dt.month.astype("Int64")
    out["release_year"] = out["release_year"].astype("Int64")
    out["added_lag_years"] = (out["year_added"] - out["release_year"]).astype("Int64")
    out["release_decade"] = (out["release_year"] // 10 * 10).astype("Int64")

    # Süre
    parsed = out["duration"].map(parse_duration)
    out["duration_value"] = parsed.map(lambda t: t[0])
    out["duration_unit"] = parsed.map(lambda t: t[1])
    out["movie_minutes"] = out["duration_value"].where(out["duration_unit"] == "min")
    out["show_seasons"] = out["duration_value"].where(out["duration_unit"] == "season")

    # Yaş sınırı grubu
    out["rating_group"] = out["rating"].map(config.RATING_GROUPS).fillna("Derecesiz")

    # Çoklu değerli sütunlardan sayısal özellikler
    out["n_countries"] = out["country"].map(lambda v: len(split_list(v)))
    out["primary_country"] = out["country"].map(
        lambda v: split_list(v)[0] if split_list(v) else pd.NA)
    out["n_genres"] = out["listed_in"].map(lambda v: len(split_list(v)))
    out["n_cast"] = out["cast"].map(lambda v: len(split_list(v)))

    # Mantıksız kayıtlar: eklenme yılı yayın yılından önce olamaz
    out.loc[out["added_lag_years"] < 0, "added_lag_years"] = pd.NA

    return out


def explode_column(df: pd.DataFrame, column: str, new_name: str | None = None) -> pd.DataFrame:
    """Virgülle ayrılmış bir sütunu her değer bir satır olacak şekilde açar."""
    new_name = new_name or column
    out = df.copy()
    out[new_name] = out[column].map(split_list)
    out = out.explode(new_name)
    return out[out[new_name].notna()].reset_index(drop=True)


def cleaning_summary(raw: pd.DataFrame, cleaned: pd.DataFrame) -> dict:
    """Temizleme adımlarının etkisini özetler (README ve rapor için)."""
    shifted = raw["rating"].astype(str).str.contains(r"\d+\s*min", na=False).sum()
    return {
        "satir": len(cleaned),
        "kaydirilmis_rating_duzeltildi": int(shifted),
        "tarihi_olmayan_kayit": int(cleaned["date_added"].isna().sum()),
        "ulkesi_olmayan_kayit": int(cleaned["country"].isna().sum()),
        "yonetmeni_olmayan_kayit": int(cleaned["director"].isna().sum()),
        "negatif_gecikme_temizlendi": int(
            ((cleaned["year_added"] - cleaned["release_year"]) < 0).sum()),
    }
