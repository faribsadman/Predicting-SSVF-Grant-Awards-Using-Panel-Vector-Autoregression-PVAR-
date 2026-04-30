"""
generate_eda.py

Creates submission-ready EDA figures for the SSVF PVAR project.

Inputs:
    data/processed/cleaned_state_year_panel.csv

Outputs:
    images/award_distribution_raw.png
    images/suspicious_zero_awards_by_year.png
    images/top10_award_entities.png
    images/top5_award_trends.png
"""

from __future__ import annotations

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

DATA_PATH = Path("data/processed/cleaned_state_year_panel.csv")
IMAGE_DIR = Path("images")


def require_processed_data() -> pd.DataFrame:
    if not DATA_PATH.exists():
        raise FileNotFoundError("Run python src/preprocessing.py before generate_eda.py")
    return pd.read_csv(DATA_PATH)


def save_award_distribution(df: pd.DataFrame) -> None:
    plt.figure(figsize=(9, 5))
    df["ssvf_award_clean"].hist(bins=30)
    plt.title("Distribution of Cleaned SSVF Award Totals")
    plt.xlabel("SSVF Award Total")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(IMAGE_DIR / "award_distribution_raw.png", dpi=200)
    plt.close()


def save_suspicious_zero_chart(df: pd.DataFrame) -> None:
    if "suspicious_zero_award" not in df.columns:
        return
    by_year = df.groupby("Year")["suspicious_zero_award"].sum()
    plt.figure(figsize=(9, 5))
    by_year.plot(kind="bar")
    plt.title("Suspicious Zero SSVF Award Rows by Year")
    plt.xlabel("Year")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(IMAGE_DIR / "suspicious_zero_awards_by_year.png", dpi=200)
    plt.close()


def save_top10_awards(df: pd.DataFrame) -> None:
    top = df.groupby("State")["ssvf_award_clean"].mean().sort_values(ascending=False).head(10)
    plt.figure(figsize=(9, 5))
    top.sort_values().plot(kind="barh")
    plt.title("Top 10 Entities by Average Cleaned SSVF Award")
    plt.xlabel("Average SSVF Award")
    plt.ylabel("State/Territory")
    plt.tight_layout()
    plt.savefig(IMAGE_DIR / "top10_award_entities.png", dpi=200)
    plt.close()


def save_top5_trends(df: pd.DataFrame) -> None:
    top_states = df.groupby("State")["ssvf_award_clean"].mean().sort_values(ascending=False).head(5).index
    plot_df = df[df["State"].isin(top_states)]
    plt.figure(figsize=(10, 6))
    for state, group in plot_df.groupby("State"):
        group = group.sort_values("Year")
        plt.plot(group["Year"], group["ssvf_award_clean"], marker="o", label=state)
    plt.title("Top 5 Entities: SSVF Award Trends")
    plt.xlabel("Year")
    plt.ylabel("Cleaned SSVF Award")
    plt.legend()
    plt.tight_layout()
    plt.savefig(IMAGE_DIR / "top5_award_trends.png", dpi=200)
    plt.close()


def main() -> None:
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    df = require_processed_data()
    save_award_distribution(df)
    save_suspicious_zero_chart(df)
    save_top10_awards(df)
    save_top5_trends(df)
    print(f"Saved EDA images to {IMAGE_DIR}")


if __name__ == "__main__":
    main()
