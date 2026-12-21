"""
Ham veriyi okuma ve şema doğrulama.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from src import config


class DataValidationError(ValueError):
    """Veri beklenen şemaya uymadığında fırlatılır."""


def load_raw(path: str | Path = config.RAW_DATA_PATH) -> pd.DataFrame:
    """Ham Netflix CSV'sini okur ve şemayı doğrular."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"Veri dosyası bulunamadı: {path}\n"
            "Kaggle'dan 'Netflix Movies and TV Shows' veri setini indirip "
            "data/raw/netflix_titles.csv olarak kaydedin.")
    df = pd.read_csv(path, dtype={"release_year": "Int64"})
    validate_schema(df)
    return df


def validate_schema(df: pd.DataFrame) -> None:
    """Zorunlu sütunları, benzersiz kimliği ve içerik türlerini kontrol eder."""
    missing = [c for c in config.EXPECTED_COLUMNS if c not in df.columns]
    if missing:
        raise DataValidationError(f"Eksik sütun(lar): {missing}")
    if df["show_id"].duplicated().any():
        raise DataValidationError("show_id sütununda tekrar eden değerler var.")
    unknown = set(df["type"].dropna()) - set(config.CONTENT_TYPES)
    if unknown:
        raise DataValidationError(f"Bilinmeyen içerik türü: {unknown}")


def data_quality_report(df: pd.DataFrame) -> pd.DataFrame:
    """Her sütun için eksik değer sayısı, oranı ve benzersiz değer sayısı."""
    report = pd.DataFrame({
        "eksik": df.isna().sum(),
        "eksik_yuzde": (df.isna().mean() * 100).round(2),
        "benzersiz": df.nunique(),
        "ornek": df.apply(lambda s: s.dropna().iloc[0] if s.notna().any() else None),
    })
    report.index.name = "sutun"
    return report
