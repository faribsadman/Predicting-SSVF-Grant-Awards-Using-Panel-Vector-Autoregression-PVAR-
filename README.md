# Predicting 2026 Veteran SSVF Grant Awards Using Panel VAR

## Business Problem / Motivation

The Supportive Services for Veteran Families (SSVF) program funds rapid rehousing and homelessness-prevention services for veterans and their families. These awards help service providers plan staffing, outreach, case management, housing partnerships, and budget capacity.

The challenge is that agencies often need to plan before future award levels are fully known. This project uses historical award, homelessness, and VA expenditure data to build a state/territory-level forecasting and interpretation pipeline for 2026 SSVF award planning.

The goal is not to replace official VA funding decisions. The goal is to create a data-supported decision-support tool that helps identify expected funding patterns, planning risks, and dynamic relationships across time.



## Project Overview

This project combines multiple public datasets into a state/territory-year panel and uses both predictive and time-series methods to analyze SSVF award patterns.

The project includes three modeling layers:

1. **Historical Forecasting Baseline**  
   A simple benchmark based on recent award history.

2. **Lagged XGBoost Benchmark**  
   A nonlinear machine learning model using lagged award, homelessness, and expenditure features.

3. **Fixed Effects Panel VAR (PVAR)**  
   The main advanced model, used to study dynamic relationships among SSVF funding, homeless veteran counts, and VA spending context.

Panel VAR is emphasized because the dataset has many states/territories but only a limited number of years per entity. This makes regular state-by-state time-series modeling unstable, while PVAR can pool information across entities and still preserve time dynamics.



## Data Sources

| Source | Purpose | Link |
|---|---|---|
| VA SSVF award reports / grant award files | Historical SSVF award totals | https://department.va.gov/homeless/supportive-services-for-veteran-families/ |
| HUD Point-in-Time homeless counts | Homeless veteran need indicators | https://www.huduser.gov/portal/datasets/ahar.html |
| VA Geographic Distribution of VA Expenditures (GDX) | State-level VA spending context | https://www.va.gov/vetdata/expenditures.asp |



## Final Dataset

The working dataset is a state/territory-year panel.

Key variables include:

| Variable | Description |
|---|---|
| `State` | State or territory entity |
| `Year` | Observation year |
| `ssvf_award_total` | Total SSVF award amount for the entity-year |
| `Homeless Veterans` | PIT homeless veteran count |
| `Sheltered Total Homeless Veterans` | Sheltered homeless veteran count |
| `Unsheltered Homeless Veterans` | Unsheltered homeless veteran count |
| `Veteran Population*` | Estimated veteran population |
| `Total Expenditure` | VA GDX total expenditure |
| `Medical Care` | VA medical care expenditure |
| `Number of CoCs` | Number of Continuum of Care entities |



## Data Preprocessing

The preprocessing stage was a major part of the project because the raw data came from multiple sources with different formats.

Main preprocessing steps:

- Standardized state and territory identifiers.
- Aggregated SSVF award records into state/territory-year totals.
- Merged SSVF awards with PIT homeless veteran counts and VA GDX expenditure data.
- Checked for missing values and suspicious zero award records.
- Created lagged variables for forecasting models.
- Applied log transformations for Panel VAR stability.
- Removed rows with invalid values before log-based modeling.
- Prepared clean exports for modeling, visualization, and dashboard use.

A key data-quality issue was that some zero award values may reflect extraction or missingness problems rather than true zero-award cases. These values were flagged and handled carefully before final modeling.


## Exploratory Data Analysis

EDA showed several important patterns:

- SSVF awards are highly right-skewed.
- Large states such as California, Texas, and Florida dominate award totals and absolute-error metrics.
- Award history is highly persistent over time.
- Homeless veteran counts and VA expenditure variables also show strong state-level differences.
- Scale differences between dollar variables and count variables make log transformation important for time-series modeling.

Visualizations included:

- Award distribution plots.
- State-level award trends.
- Top states by award total and homeless veteran counts.
- Correlation and feature relationship charts.



## Modeling Approach

### 1. Historical Baseline

The historical baseline predicts future awards using recent award history.

This model is important because federal award amounts often show persistence from year to year. A strong baseline also prevents overclaiming from more complex models.

### 2. Lagged XGBoost

XGBoost was used as a nonlinear machine learning benchmark.

Features included lagged values of:

- SSVF award totals
- Homeless veteran counts
- VA expenditure measures
- State-level need and scale variables

XGBoost helps test whether nonlinear relationships improve prediction beyond simple historical baselines.

### 3. Fixed Effects Panel VAR

Panel VAR is the main advanced modeling method in this project.

A standard VAR model is not ideal because each state/territory has a short time series. Panel VAR is more appropriate because it pools information across entities while still modeling lagged relationships among the main variables.

The main PVAR system uses:

- `log_ssvf_award_total`
- `log_Homeless.Veterans`
- `log_Total.Expenditure`

General model form:

```text
Y_it = A1Y_i,t-1 + entity fixed effects + error_it
```

where `Y_it` represents the vector of SSVF awards, homeless veteran counts, and VA expenditure context for entity `i` in year `t`.

---

## Panel VAR Results

The log-transformed Fixed Effects PVAR produced more stable and interpretable results than the raw-scale version.

### Main PVAR Coefficient Summary

| Lagged Variable | SSVF Funding Response | Homeless Veterans Response | VA Spending Response |
|---|---:|---:|---:|
| Lagged SSVF Funding | Positive, moderate persistence | Small dynamic relationship | Small spending relationship |
| Lagged Homeless Veterans | Limited direct funding response | Positive persistence | Small spending relationship |
| Lagged Total Expenditure | Positive association with future funding | Negative dynamic association | Strong persistence |

### Interpretation

The PVAR results suggest:

- SSVF awards show persistence over time.
- Homeless veteran counts also show persistence.
- VA spending context is highly persistent.
- Lagged VA expenditure is positively associated with future SSVF funding.
- These relationships should be interpreted as dynamic associations, not causal effects.



## Impulse Response Function Analysis

Impulse Response Functions (IRFs) were used to examine how a one-time shock to one variable affects the others over future horizons.

Key IRF insights:

- Responses are strongest in the first few horizons.
- Effects generally fade over time.
- The system appears to stabilize rather than explode.
- SSVF funding, homelessness, and expenditure context are dynamically connected.

IRFs are useful because they make the PVAR model more interpretable for non-technical audiences.



## Forecast Error Variance Decomposition

Forecast Error Variance Decomposition (FEVD) was used to examine how much of each variable's forecast error variance is explained by shocks to itself and shocks to other variables.

Key FEVD insights:

- Own-variable shocks explain most short-run variation.
- Cross-variable relationships become more meaningful over longer horizons.
- SSVF awards, homelessness need, and expenditure context interact over time, but persistence remains important.



## Model Comparison

| Model | Role | Strength | Limitation |
|---|---|---|---|
| Historical Baseline | Forecast benchmark | Simple, transparent, strong when awards are persistent | Does not use need or spending variables |
| Lagged XGBoost | Predictive ML benchmark | Captures nonlinear patterns and feature interactions | Can overfit if validation is not time-aware |
| State-Level VAR | Time-series experiment | Models dynamics directly | Too few years per state/territory |
| Fixed Effects PVAR | Main advanced model | Best match for large-N/small-T panel data; interpretable through IRF and FEVD | Requires careful specification and uncertainty estimation |



## Model Interpretation

The project uses two interpretation approaches:

1. **XGBoost Feature Importance / SHAP-Style Interpretation**  
   Used to understand which lagged and state-level features drive machine learning predictions.

2. **Panel VAR Interpretation**  
   Uses coefficient tables, IRFs, and FEVD to explain dynamic relationships among funding, homelessness, and spending.

The PVAR interpretation is the main technical strength of the project because it explains how key variables interact over time instead of only producing a point forecast.



## Key Insights

- Recent award history is highly predictive.
- Panel VAR is more appropriate than separate state-level VAR because the dataset has many entities but few years per entity.
- Log transformation improves PVAR stability and interpretability.
- IRF results suggest that shocks are strongest in the short run and fade over later horizons.
- Forecasts should be used for planning support, not as final budget authority.
- Large states can dominate error metrics, so subgroup evaluation is important.



## Practical Impact

A forecasting dashboard based on this project could help decision-makers:

- Identify states likely to need higher planning capacity.
- Prepare staffing and provider contracts earlier.
- Create budget buffers for high-need states.
- Support planning memos with data-backed assumptions.
- Monitor yearly changes in award patterns and homelessness need.



## Limitations

Important limitations include:

- Small number of years per state/territory.
- Possible extraction errors from SSVF award files.
- Suspicious zero award values.
- Outlier dominance from large states.
- Award year and fiscal year alignment assumptions.
- PVAR results show associations, not causal effects.
- Bootstrapped IRF confidence intervals are future work.



## Conclusion

This project builds a reproducible state/territory-year forecasting and interpretation pipeline for SSVF award planning. Simple baselines and Lagged XGBoost provide predictive benchmarks, while Fixed Effects Panel VAR serves as the main advanced model for analyzing dynamic relationships between SSVF funding, homeless veteran counts, and VA spending context.

The final recommendation is to use the model as a decision-support tool for early planning, not as a replacement for official VA funding decisions.



## Future Work

Future improvements include:

- Finalize GMM-based Panel VAR.
- Add bootstrapped IRF confidence intervals.
- Add uncertainty intervals for 2026 forecasts.
- Validate forecasts against future released award data.
- Improve automated PDF/spreadsheet extraction.
- Add subgroup error reporting for large, medium, and small states.
- Expand the dashboard with downloadable state-level forecast outputs.



## How to Run

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run Python Preprocessing and Baseline Models

```bash
python src/preprocessing.py
python src/baseline_models.py
python src/xgboost_model.py
```

### 3. Run Panel VAR in R

Open R or RStudio and run:

```r
source("src/pvar_model.R")
```

Required R packages:

```r
install.packages(c("panelvar", "plm", "dplyr", "ggplot2", "reshape2", "knitr"))
```



## Repository Structure

```text
ssvf-pvar-forecasting/
├── README.md
├── requirements.txt
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   ├── 01_data_preprocessing.ipynb
│   ├── 02_eda_and_baselines.ipynb
│   └── 03_panel_var_modeling.ipynb
├── src/
│   ├── preprocessing.py
│   ├── baseline_models.py
│   ├── xgboost_model.py
│   └── pvar_model.R
├── results/
│   ├── model_comparison.csv
│   ├── pvar_coefficients.csv
│   ├── pvar_irf_results.csv
│   ├── pvar_fevd_results.csv
│   └── forecast_2026_by_state.csv
├── images/
│   ├── award_distribution.png
│   ├── state_award_trends.png
│   ├── pvar_irf_grid.png
│   ├── pvar_fevd_plot.png
│   └── xgboost_feature_importance.png
└── docs/
    ├── final_project_summary.md
    ├── data_dictionary.md
    ├── defense_talking_points.md
    └── github_submission_checklist.md
```



## Requirements

Main Python packages:

```text
pandas
numpy
matplotlib
scikit-learn
xgboost
shap
statsmodels
jupyter
notebook
streamlit
plotly
```

Main R packages:

```text
panelvar
plm
dplyr
ggplot2
reshape2
knitr
```



