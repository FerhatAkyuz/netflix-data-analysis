import pandas as pd
import pytest

from src.cleaning import clean


def make_raw(rows: list[dict]) -> pd.DataFrame:
    """Testler için ham veri biçiminde küçük bir DataFrame üretir."""
    defaults = {
        "director": None, "cast": None, "country": None, "date_added": "January 1, 2020",
        "release_year": 2020, "rating": "TV-MA", "listed_in": "Dramas",
        "description": "A story.",
    }
    data = []
    for i, r in enumerate(rows, start=1):
        row = {"show_id": f"s{i}", "title": f"Title {i}", **defaults, **r}
        data.append(row)
    df = pd.DataFrame(data)
    df["release_year"] = df["release_year"].astype("Int64")
    return df


@pytest.fixture
def small_raw() -> pd.DataFrame:
    return make_raw([
        {"type": "Movie", "duration": "90 min", "country": "United States, India",
         "listed_in": "Dramas, International Movies", "date_added": "March 5, 2019",
         "release_year": 2010, "rating": "R", "director": "Ana", "cast": "X, Y"},
        {"type": "Movie", "duration": "120 min", "country": "Turkey",
         "listed_in": "Comedies, International Movies", "date_added": " July 1, 2020",
         "release_year": 2020, "rating": "TV-14", "director": "Ana", "cast": "X"},
        {"type": "TV Show", "duration": "1 Season", "country": "Turkey",
         "listed_in": "International TV Shows, TV Dramas", "date_added": "July 9, 2020",
         "release_year": 2020, "rating": "TV-MA"},
        {"type": "TV Show", "duration": "3 Seasons", "country": "Japan",
         "listed_in": "Anime Series", "date_added": "January 1, 2018",
         "release_year": 2015, "rating": "TV-Y7"},
        {"type": "Movie", "duration": "75 min", "country": None,
         "listed_in": "Documentaries", "date_added": None,
         "release_year": 2019, "rating": "PG"},
    ])


@pytest.fixture
def small(small_raw) -> pd.DataFrame:
    return clean(small_raw)
