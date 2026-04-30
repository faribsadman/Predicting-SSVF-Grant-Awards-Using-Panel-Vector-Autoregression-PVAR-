"""
preprocessing.py

Submission-ready preprocessing script for the SSVF Panel VAR capstone project.

Inputs:
    data/raw/ssvf_Zero.csv

Outputs:
    data/processed/cleaned_state_year_panel.csv
    results/data_audit.csv

Purpose:
    - Standardize the state/territory-year panel.
    - Flag suspicious zero SSVF awards.
    - Create a cleaned award target for modeling.
    - Create log variables and lag features for XGBoost and PVAR.
"""

from __future__ import annotations

from pathlib import Path
import re
import numpy as np
import pandas as pd

RAW_PATH = Path("data/raw/ssvf_Zero.csv")
PROCESSED_PATH = Path("data/processed/cleaned_state_year_panel.csv")
AUDIT_PATH = Path("results/data_audit.csv")

REQUIRED_COLUMNS = [
    "State",
    "Year",
    "ssvf_award_total",
    "Homeless Veterans",
    "Total Expenditure",
]

LAG_COLUMNS = [
    "ssvf_award_clean",
    "Homeless Veterans",
    "Total Expenditure",
    "Medical Care",
    "Veteran Population*",
    "Number of CoCs",
]

LOG_COLUMNS = [
    "ssvf_award_clean",
    "ssvf_award_total",
    "Homeless Veterans",
    "Total Expenditure",
    "Medical Care",
    "Veteran Population*",
    "Number of CoCs",
]


def clean_column_name(name: str) -> str:
    """Convert a raw column name to a safe snake_case-style name fragment."""
    return re.sub(r"[^A-Za-z0-9]+", "_", name).strip("_")


def check_required_columns(df: pd.DataFrame) -> None:
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")


def load_raw_data(path: Path = RAW_PATH) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(
            f"Could not find {path}. Place ssvf_Zero.csv in data/raw/ before running."
        )
    df = pd.read_csv(path)
    check_required_columns(df)
    df["State"] = df["State"].astype(str).str.strip()
    df["Year"] = pd.to_numeric(df["Year"], errors="coerce").astype("Int64")
    df = df.dropna(subset=["State", "Year"])
    df["Year"] = df["Year"].astype(int)
    return df.sort_values(["State", "Year"]).reset_index(drop=True)


def coerce_numeric_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    for col in df.columns:
        if col not in ["State"]:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def clean_award_target(df: pd.DataFrame) -> pd.DataFrame:
    """
    Preserve the raw award target, flag suspicious zeros, and create a cleaned target.

    In this project, zero SSVF award totals are suspicious because they may reflect
    extraction/missingness artifacts rather than true zero-award observations.
    The script does not delete them; it flags them and creates a modeling target
    using within-state interpolation plus year-level fallback.
    """
    df = df.copy()
    df["ssvf_award_raw"] = df["ssvf_award_total"]
    df["suspicious_zero_award"] = ((df["ssvf_award_total"] == 0) | df["ssvf_award_total"].isna()).astype(int)

    df["ssvf_award_clean"] = df["ssvf_award_total"].replace(0, np.nan)

    # Prefer within-entity interpolation because the data are a panel.
    df["ssvf_award_clean"] = (
        df.groupby("State", group_keys=False)["ssvf_award_clean"]
        .apply(lambda s: s.interpolate(method="linear", limit_direction="both"))
    )

    # Fallbacks for entities/years with too little history.
    year_median = df.groupby("Year")["ssvf_award_clean"].transform("median")
    df["ssvf_award_clean"] = df["ssvf_award_clean"].fillna(year_median)
    df["ssvf_award_clean"] = df["ssvf_award_clean"].fillna(df["ssvf_award_clean"].median())

    return df


def create_log_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    for col in LOG_COLUMNS:
        if col in df.columns:
            safe_values = pd.to_numeric(df[col], errors="coerce").clip(lower=0)
            df[f"log_{clean_column_name(col)}"] = np.log1p(safe_values)
    return df


def create_lag_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy().sort_values(["State", "Year"])
    for col in LAG_COLUMNS:
        if col in df.columns:
            base = clean_column_name(col)
            for lag in [1, 2]:
                df[f"{base}_lag{lag}"] = df.groupby("State")[col].shift(lag)

    if {"ssvf_award_clean_lag1", "ssvf_award_clean_lag2"}.issubset(df.columns):
        df["award_lag2_avg"] = df[["ssvf_award_clean_lag1", "ssvf_award_clean_lag2"]].mean(axis=1)

    return df


def save_audit(df: pd.DataFrame) -> None:
    Path("results").mkdir(parents=True, exist_ok=True)

    audit_rows = [
        ("rows", df.shape[0]),
        ("columns", df.shape[1]),
        ("unique_entities", df["State"].nunique()),
        ("min_year", int(df["Year"].min())),
        ("max_year", int(df["Year"].max())),
        ("suspicious_zero_award_rows", int(df["suspicious_zero_award"].sum())),
        ("missing_clean_award_rows", int(df["ssvf_award_clean"].isna().sum())),
    ]

    audit = pd.DataFrame(audit_rows, columns=["metric", "value"])
    audit.to_csv(AUDIT_PATH, index=False)


def main() -> None:
    Path("data/processed").mkdir(parents=True, exist_ok=True)
    Path("results").mkdir(parents=True, exist_ok=True)

    df = load_raw_data()
    df = coerce_numeric_columns(df)
    df = clean_award_target(df)
    df = create_log_features(df)
    df = create_lag_features(df)

    df.to_csv(PROCESSED_PATH, index=False)
    save_audit(df)

    print(f"Saved processed dataset: {PROCESSED_PATH}")
    print(f"Saved data audit: {AUDIT_PATH}")
    print(f"Rows: {df.shape[0]} | Columns: {df.shape[1]} | Entities: {df['State'].nunique()}")


if __name__ == "__main__":
    main()
