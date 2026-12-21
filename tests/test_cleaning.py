"""Veri yükleme, doğrulama ve temizleme testleri."""
import numpy as np
import pandas as pd
import pytest

from src.cleaning import (clean, explode_column, fix_shifted_ratings, parse_duration,
                          split_list)
from src.data_loader import DataValidationError, data_quality_report, validate_schema
from tests.conftest import make_raw


@pytest.mark.parametrize("value,expected", [
    ("A, B ,C", ["A", "B", "C"]), ("A,,B, ", ["A", "B"]), (np.nan, []), ("Solo", ["Solo"]),
])
def test_split_list(value, expected):
    assert split_list(value) == expected


@pytest.mark.parametrize("value,expected", [
    ("90 min", (90.0, "min")), ("1 Season", (1.0, "season")),
    ("4 Seasons", (4.0, "season")), (" 45 min ", (45.0, "min")),
])
def test_parse_duration(value, expected):
    assert parse_duration(value) == expected


@pytest.mark.parametrize("value", [np.nan, "two hours", "90"])
def test_parse_duration_invalid(value):
    number, unit = parse_duration(value)
    assert np.isnan(number) and unit is None


def test_fix_shifted_ratings():
    raw = make_raw([{"type": "Movie", "duration": None, "rating": "74 min"}])
    fixed = fix_shifted_ratings(raw)
    assert fixed.loc[0, "duration"] == "74 min" and pd.isna(fixed.loc[0, "rating"])


def test_validate_schema_errors(small_raw):
    with pytest.raises(DataValidationError, match="Eksik"):
        validate_schema(small_raw.drop(columns="rating"))
    dup = pd.concat([small_raw, small_raw.head(1)])
    with pytest.raises(DataValidationError, match="tekrar"):
        validate_schema(dup)
    bad = small_raw.assign(type="Podcast")
    with pytest.raises(DataValidationError, match="Bilinmeyen"):
        validate_schema(bad)


def test_data_quality_report(small_raw):
    q = data_quality_report(small_raw)
    assert q.loc["country", "eksik"] == 1
    assert q.loc["show_id", "benzersiz"] == len(small_raw)


def test_clean_dates_and_durations(small):
    assert small.loc[1, "date_added"] == pd.Timestamp("2020-07-01")  # baştaki boşluk
    assert pd.isna(small.loc[4, "date_added"])
    assert small.loc[0, "added_lag_years"] == 9
    assert small.loc[0, "movie_minutes"] == 90 and pd.isna(small.loc[0, "show_seasons"])
    assert small.loc[3, "show_seasons"] == 3 and pd.isna(small.loc[3, "movie_minutes"])
    assert small.loc[0, "release_decade"] == 2010


def test_clean_derived_columns(small):
    assert small.loc[0, "n_countries"] == 2
    assert small.loc[0, "primary_country"] == "United States"
    assert small.loc[4, "n_countries"] == 0
    assert small.loc[0, "rating_group"] == "Yetişkin (17+)"
    assert small.loc[3, "rating_group"] == "Çocuk"
    assert small.loc[0, "n_cast"] == 2


def test_negative_lag_removed():
    raw = make_raw([{"type": "Movie", "duration": "90 min", "date_added": "May 1, 2018",
                     "release_year": 2019}])
    assert pd.isna(clean(raw).loc[0, "added_lag_years"])


def test_clean_does_not_modify_input(small_raw):
    before = small_raw.copy()
    clean(small_raw)
    pd.testing.assert_frame_equal(small_raw, before)


def test_explode_column(small):
    ex = explode_column(small, "country")
    assert len(ex) == 5  # 2 + 1 + 1 + 1, ülkesi olmayan satır düşer
    assert set(ex["country"]) == {"United States", "India", "Turkey", "Japan"}
