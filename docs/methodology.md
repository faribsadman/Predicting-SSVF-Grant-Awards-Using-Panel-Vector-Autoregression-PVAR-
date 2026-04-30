# Methodology

## Project Title

**Predicting 2026 Veteran SSVF Grant Awards Using Panel VAR**

## Problem Statement

The Supportive Services for Veteran Families (SSVF) program funds rapid rehousing and homelessness-prevention services for veterans and their families. Service providers and policy stakeholders need early planning estimates so they can prepare staffing, outreach, case management, housing partnerships, and budget capacity before future award levels are finalized.

This project builds a state/territory-year forecasting and interpretation pipeline using historical SSVF award totals, PIT homeless veteran counts, and VA GDX expenditure data.

The project is designed as a decision-support tool, not as a replacement for official VA funding decisions.

---

## Data Unit

The unit of observation is a **state/territory-year**.

Each row represents one state or territory in one year, with variables describing SSVF award totals, homeless veteran need, veteran population, and VA expenditure context.

---

## Data Sources

| Source | Purpose |
|---|---|
| VA SSVF award reports / grant award files | Historical SSVF award totals |
| HUD PIT homeless veteran counts | Homeless veteran need indicators |
| VA Geographic Distribution of VA Expenditures (GDX) | State-level VA spending context |

---

## Target Variable

The primary target variable is:

```text
ssvf_award_total
```

This represents the total SSVF award amount for a state/territory in a given year.

A cleaned target is also created during preprocessing:

```text
ssvf_award_clean
```

This version flags and handles suspicious zero award values that may reflect extraction or missingness issues.

---

## Preprocessing Steps

The raw project data came from multiple public sources with different formats. The preprocessing workflow included:

1. Standardizing state and territory identifiers.
2. Sorting data by state and year.
3. Preserving the original award target as `ssvf_award_raw`.
4. Flagging suspicious zero award records.
5. Creating a cleaned award target using interpolation and year-level fallback values.
6. Creating log-transformed variables for skewed dollar and count variables.
7. Creating lagged features for forecasting models.
8. Exporting a processed state/territory-year panel for modeling.

---

## Validation Design

Because the project goal is forecasting future SSVF awards, the model should use **time-aware validation** rather than a random train/test split.

Recommended final validation framing:

| Split | Years |
|---|---|
| Training | Earlier years through 2020 |
| Testing | Later years such as 2021–2022 |
| Forecasting | 2026 |

This approach better matches the real-world task: training on the past to predict the future.

---

## Models Used

The project includes multiple models to satisfy the baseline and advanced-model requirements.

### 1. Historical Baseline

Predicts future awards using recent award history.

Purpose:

- Provides a transparent benchmark.
- Tests whether complex models improve beyond persistence.
- Helps prevent overclaiming from advanced models.

### 2. Two-Year Average Baseline

Uses the average of the previous two award values.

Purpose:

- Smooths year-to-year changes.
- Captures persistence in funding patterns.

### 3. Lagged XGBoost

Uses lagged award, homelessness, and expenditure features to predict future awards.

Purpose:

- Captures nonlinear relationships.
- Provides a machine learning benchmark.
- Supports feature importance interpretation.

### 4. Fixed Effects Panel VAR

The main advanced model.

Purpose:

- Models dynamic relationships across SSVF awards, homeless veteran counts, and VA expenditures.
- Fits the large-N/small-T structure better than separate state-level VAR models.
- Provides interpretable outputs through coefficients, impulse response functions, and forecast error variance decomposition.

---

## Main Advanced Model: Panel VAR

The core PVAR system uses log-transformed variables:

```text
log_ssvf_award_total
log_Homeless.Veterans
log_Total.Expenditure
```

General model form:

```text
Y_it = A1Y_i,t-1 + entity fixed effects + error_it
```

where `Y_it` is the vector of variables for entity `i` in year `t`.

Panel VAR is appropriate because the project has many states/territories but relatively few annual observations for each entity.

---

## Model Evaluation

Predictive models are evaluated using:

| Metric | Why It Matters |
|---|---|
| RMSE | Penalizes large dollar errors strongly |
| MAE | Easier to interpret as average dollar error |
| R² | Shows explained variance, but must be interpreted carefully |
| SMAPE | Helps compare percentage-style error across different state sizes |

Because large states can dominate RMSE, subgroup evaluation by award size is recommended.

---

## Final Recommendation

The final project should be described as:

> A state/territory-year forecasting and interpretation pipeline for SSVF award planning. Historical baselines and Lagged XGBoost provide prediction benchmarks, while Fixed Effects Panel VAR is the main advanced model for understanding dynamic relationships among SSVF funding, homeless veteran counts, and VA spending context.
