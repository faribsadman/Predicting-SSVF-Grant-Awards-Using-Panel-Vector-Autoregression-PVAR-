"""
train_models.py

Submission-ready forecasting benchmark script for the SSVF PVAR project.

Inputs:
    data/processed/cleaned_state_year_panel.csv

Outputs:
    results/model_comparison.csv
    results/test_predictions.csv
    results/subgroup_metrics.csv
    results/forecast_2026_by_state.csv
    results/xgboost_feature_importance.csv
    images/model_comparison_rmse.png
    images/xgboost_feature_importance.png

Modeling strategy:
    - Historical last-year baseline
    - Two-year average baseline
    - Lagged XGBoost benchmark

PVAR is handled separately in src/pvar_model.R because it is an R workflow.
"""

from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

try:
    from xgboost import XGBRegressor
    XGB_AVAILABLE = True
except ImportError:
    from sklearn.ensemble import RandomForestRegressor
    XGB_AVAILABLE = False

DATA_PATH = Path("data/processed/cleaned_state_year_panel.csv")
RESULTS_DIR = Path("results")
IMAGES_DIR = Path("images")
MODELS_DIR = Path("models")

TARGET = "ssvf_award_clean"
TRAIN_END_YEAR = 2020
TEST_START_YEAR = 2021
FORECAST_YEAR = 2026

NUMERIC_FEATURES = [
    "Year",
    "ssvf_award_clean_lag1",
    "ssvf_award_clean_lag2",
    "award_lag2_avg",
    "Homeless_Veterans_lag1",
    "Homeless_Veterans_lag2",
    "Total_Expenditure_lag1",
    "Total_Expenditure_lag2",
    "Medical_Care_lag1",
    "Medical_Care_lag2",
    "Veteran_Population_lag1",
    "Veteran_Population_lag2",
    "Number_of_CoCs_lag1",
    "Number_of_CoCs_lag2",
]

CATEGORICAL_FEATURES = ["State"]


def load_data() -> pd.DataFrame:
    if not DATA_PATH.exists():
        raise FileNotFoundError("Run python src/preprocessing.py before train_models.py")
    return pd.read_csv(DATA_PATH)


def evaluate_model(name: str, role: str, y_true: np.ndarray, y_pred: np.ndarray) -> dict:
    rmse = float(np.sqrt(mean_squared_error(y_true, y_pred)))
    mae = float(mean_absolute_error(y_true, y_pred))
    r2 = float(r2_score(y_true, y_pred))
    denom = (np.abs(y_true) + np.abs(y_pred)) / 2
    smape = float(np.mean(np.where(denom == 0, 0, np.abs(y_true - y_pred) / denom)) * 100)
    return {
        "model": name,
        "role": role,
        "train_years": f"<= {TRAIN_END_YEAR}",
        "test_years": f">= {TEST_START_YEAR}",
        "rmse": rmse,
        "mae": mae,
        "r2": r2,
        "smape_percent": smape,
    }


def build_model_pipeline() -> Pipeline:
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", Pipeline([("imputer", SimpleImputer(strategy="median"))]), NUMERIC_FEATURES),
            ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
        ]
    )

    if XGB_AVAILABLE:
        model = XGBRegressor(
            n_estimators=250,
            max_depth=3,
            learning_rate=0.04,
            subsample=0.85,
            colsample_bytree=0.85,
            objective="reg:squarederror",
            random_state=42,
            reg_lambda=1.0,
        )
    else:
        model = RandomForestRegressor(
            n_estimators=250,
            max_depth=6,
            random_state=42,
            n_jobs=-1,
        )

    return Pipeline([("preprocessor", preprocessor), ("model", model)])


def add_size_group(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    entity_avg = df.groupby("State")[TARGET].transform("mean")
    df["entity_size_group"] = pd.qcut(entity_avg, q=3, labels=["small", "medium", "large"], duplicates="drop")
    return df


def save_model_comparison_plot(metrics_df: pd.DataFrame) -> None:
    plt.figure(figsize=(9, 5))
    plot_df = metrics_df.sort_values("rmse")
    plt.barh(plot_df["model"], plot_df["rmse"])
    plt.title("Model Comparison by RMSE")
    plt.xlabel("RMSE")
    plt.ylabel("Model")
    plt.tight_layout()
    plt.savefig(IMAGES_DIR / "model_comparison_rmse.png", dpi=200)
    plt.close()


def save_feature_importance(pipe: Pipeline) -> None:
    model = pipe.named_steps["model"]
    if not hasattr(model, "feature_importances_"):
        return

    feature_names = pipe.named_steps["preprocessor"].get_feature_names_out()
    importances = model.feature_importances_
    importance_df = pd.DataFrame({"feature": feature_names, "importance": importances})
    importance_df = importance_df.sort_values("importance", ascending=False)
    importance_df.to_csv(RESULTS_DIR / "xgboost_feature_importance.csv", index=False)

    top_imp = importance_df.head(15).sort_values("importance")
    plt.figure(figsize=(10, 6))
    plt.barh(top_imp["feature"], top_imp["importance"])
    plt.title("Lagged Model Feature Importance")
    plt.xlabel("Importance")
    plt.tight_layout()
    plt.savefig(IMAGES_DIR / "xgboost_feature_importance.png", dpi=200)
    plt.close()


def create_2026_forecast(df: pd.DataFrame, pipe: Pipeline) -> pd.DataFrame:
    """
    Create a simple planning forecast for 2026 using the latest available entity rows.

    Because the uploaded historical dataset ends before 2026, the model uses the
    most recent available entity-year as lag1 and the prior year as lag2. This is
    a planning estimate, not an official VA award prediction.
    """
    latest_rows = []
    for state, group in df.sort_values("Year").groupby("State"):
        g = group.sort_values("Year")
        if len(g) < 2:
            continue
        lag1 = g.iloc[-1]
        lag2 = g.iloc[-2]
        row = {"State": state, "Year": FORECAST_YEAR}
        row["ssvf_award_clean_lag1"] = lag1[TARGET]
        row["ssvf_award_clean_lag2"] = lag2[TARGET]
        row["award_lag2_avg"] = np.nanmean([lag1[TARGET], lag2[TARGET]])

        source_map = {
            "Homeless_Veterans": "Homeless Veterans",
            "Total_Expenditure": "Total Expenditure",
            "Medical_Care": "Medical Care",
            "Veteran_Population": "Veteran Population*",
            "Number_of_CoCs": "Number of CoCs",
        }
        for safe, raw in source_map.items():
            if raw in g.columns:
                row[f"{safe}_lag1"] = lag1[raw]
                row[f"{safe}_lag2"] = lag2[raw]
        latest_rows.append(row)

    forecast_df = pd.DataFrame(latest_rows)
    X_forecast = forecast_df[NUMERIC_FEATURES + CATEGORICAL_FEATURES]
    forecast_df["historical_last_year_forecast"] = forecast_df["ssvf_award_clean_lag1"]
    forecast_df["two_year_average_forecast"] = forecast_df["award_lag2_avg"]
    forecast_df["lagged_xgboost_forecast"] = pipe.predict(X_forecast)
    forecast_df["final_planning_forecast"] = forecast_df[
        ["two_year_average_forecast", "lagged_xgboost_forecast"]
    ].mean(axis=1)
    forecast_df["forecast_note"] = "Planning estimate using latest available lag features; not official VA funding."
    return forecast_df.sort_values("final_planning_forecast", ascending=False)


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    MODELS_DIR.mkdir(parents=True, exist_ok=True)

    df = load_data()
    df = add_size_group(df)

    # Require lagged target values for fair forecasting benchmarks.
    model_df = df.dropna(subset=["ssvf_award_clean_lag1", "ssvf_award_clean_lag2"]).copy()

    train = model_df[model_df["Year"] <= TRAIN_END_YEAR].copy()
    test = model_df[model_df["Year"] >= TEST_START_YEAR].copy()

    if train.empty or test.empty:
        raise ValueError("Train or test set is empty. Check year range and lag features.")

    feature_cols = NUMERIC_FEATURES + CATEGORICAL_FEATURES
    X_train = train[feature_cols]
    y_train = train[TARGET].values
    X_test = test[feature_cols]
    y_test = test[TARGET].values

    metrics = []

    pred_last = X_test["ssvf_award_clean_lag1"].values
    metrics.append(evaluate_model("Historical last-year baseline", "Transparent baseline", y_test, pred_last))

    pred_avg = X_test["award_lag2_avg"].values
    metrics.append(evaluate_model("Two-year average baseline", "Persistence baseline", y_test, pred_avg))

    pipe = build_model_pipeline()
    pipe.fit(X_train, y_train)
    pred_ml = pipe.predict(X_test)
    ml_name = "Lagged XGBoost" if XGB_AVAILABLE else "Lagged Random Forest fallback"
    metrics.append(evaluate_model(ml_name, "Advanced nonlinear benchmark", y_test, pred_ml))

    metrics_df = pd.DataFrame(metrics).sort_values("rmse")
    metrics_df.to_csv(RESULTS_DIR / "model_comparison.csv", index=False)

    predictions = test[["State", "Year", "ssvf_award_raw", TARGET, "suspicious_zero_award", "entity_size_group"]].copy()
    predictions["historical_last_year_prediction"] = pred_last
    predictions["two_year_average_prediction"] = pred_avg
    predictions["lagged_ml_prediction"] = pred_ml
    predictions.to_csv(RESULTS_DIR / "test_predictions.csv", index=False)

    subgroup_rows = []
    for group_name, group in predictions.groupby("entity_size_group"):
        y_g = group[TARGET].values
        pred_g = group["lagged_ml_prediction"].values
        subgroup_rows.append(evaluate_model(f"Lagged ML - {group_name}", "Subgroup error check", y_g, pred_g))
    pd.DataFrame(subgroup_rows).to_csv(RESULTS_DIR / "subgroup_metrics.csv", index=False)

    save_model_comparison_plot(metrics_df)
    save_feature_importance(pipe)

    forecast_df = create_2026_forecast(df, pipe)
    forecast_df.to_csv(RESULTS_DIR / "forecast_2026_by_state.csv", index=False)

    print("Saved model outputs to results/")
    print("Saved model figures to images/")
    print(metrics_df.to_string(index=False))


if __name__ == "__main__":
    main()
