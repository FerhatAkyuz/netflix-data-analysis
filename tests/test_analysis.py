"""Analiz fonksiyonları: elle hesaplanabilen küçük veri + gerçek veri üzerinde tutarlılık."""
import pandas as pd
import pytest

from src import analysis, config
from src.cleaning import clean
from src.data_loader import load_raw


# --- Küçük veri ---------------------------------------------------------------
def test_overview(small):
    ov = analysis.overview(small)
    assert ov["toplam_icerik"] == 5 and ov["film"] == 3 and ov["dizi"] == 2
    assert ov["film_orani"] == 60.0
    assert ov["ulke_sayisi"] == 4
    assert ov["medyan_film_suresi"] == 90
    assert ov["tek_sezon_dizi_orani"] == 50.0


def test_additions_by_year(small):
    y = analysis.additions_by_year(small)
    assert y.loc[2020, "toplam"] == 2 and y.loc[2020, "dizi"] == 1
    assert y.loc[2020, "dizi_payi_yuzde"] == 50.0
    assert y["kumulatif"].iloc[-1] == y["toplam"].sum()


def test_top_countries_counts_coproductions(small):
    tc = analysis.top_countries(small)
    assert tc.loc["Turkey", "toplam"] == 2
    assert tc.loc["India", "toplam"] == 1
    assert tc.index[0] == "Turkey"


def test_top_genres_share(small):
    g = analysis.top_genres(small, "Movie")
    assert g.loc["International Movies", "adet"] == 2
    assert g.loc["International Movies", "icerik_yuzde"] == pytest.approx(66.7)


def test_genre_pairs(small):
    pairs = analysis.genre_pairs(small)
    assert {"tur_1": "Dramas", "tur_2": "International Movies", "adet": 1} in \
        pairs.to_dict("records")


def test_rating_distribution(small):
    r = analysis.rating_distribution(small)
    assert r["toplam"].sum() == 5
    assert r.loc["Yetişkin (17+)", "toplam"] == 2
    assert list(r.index) == config.RATING_GROUP_ORDER


def test_country_spotlight(small):
    tr = analysis.country_spotlight(small, "Turkey")
    assert tr["icerik"] == 2 and tr["film"] == 1 and tr["dizi"] == 1
    assert tr["ulke_sirasi"] == 1
    assert analysis.country_spotlight(small, "Narnia") == {"icerik": 0}


def test_top_people(small):
    d = analysis.top_people(small, "director")
    assert d.loc["Ana", "icerik"] == 2


def test_description_keywords_counts_once_per_title():
    df = clean(pd.DataFrame({
        "show_id": ["s1", "s2"], "type": ["Movie", "Movie"], "title": ["a", "b"],
        "director": [None, None], "cast": [None, None], "country": [None, None],
        "date_added": ["May 1, 2020"] * 2, "release_year": pd.array([2020, 2020], "Int64"),
        "rating": ["R", "R"], "duration": ["90 min"] * 2, "listed_in": ["Dramas"] * 2,
        "description": ["Family family FAMILY drama.", "A family of spies."],
    }))
    kw = analysis.description_keywords(df).set_index("kelime")
    assert kw.loc["family", "icerik_sayisi"] == 2
    assert "of" not in kw.index


# --- Gerçek veri ----------------------------------------------------------------
@pytest.fixture(scope="module")
def full():
    if not config.RAW_DATA_PATH.exists():
        pytest.skip("Ham veri bulunamadı")
    return clean(load_raw())


def test_full_dataset_shape(full):
    assert len(full) == 7787
    assert set(full["type"]) == set(config.CONTENT_TYPES)


def test_full_yearly_totals_match(full):
    y = analysis.additions_by_year(full)
    in_range = full["year_added"].notna() & (full["year_added"] <= config.LAST_FULL_YEAR)
    assert y["toplam"].sum() == in_range.sum()


def test_full_lag_distribution_sums_to_100(full):
    lag = analysis.release_vs_added(full)
    assert lag["film_yuzde"].sum() == pytest.approx(100, abs=0.2)
    assert lag["dizi_yuzde"].sum() == pytest.approx(100, abs=0.2)


def test_full_rating_by_country_rows_sum_to_100(full):
    r = analysis.rating_by_country(full)
    assert (r.sum(axis=1).round(0) == 100).all()


def test_full_us_is_top_country(full):
    assert analysis.top_countries(full).index[0] == "United States"
