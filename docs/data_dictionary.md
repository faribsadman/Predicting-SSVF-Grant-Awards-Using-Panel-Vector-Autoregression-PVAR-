# Data Dictionary

This file describes the major variables used in the SSVF forecasting and Panel VAR project.

| Variable | Description | Use in Project |
|---|---|---|
| `State` | State or territory name | Panel/entity identifier |
| `Year` | Observation year | Time identifier |
| `ssvf_award_total` | Raw total SSVF award amount | Original target variable |
| `ssvf_award_raw` | Preserved raw award amount | Audit / traceability |
| `ssvf_award_clean` | Cleaned award target after handling suspicious zero values | Main prediction target |
| `suspicious_zero_award` | Flag for zero award records that may represent extraction/missingness issues | Data quality flag |
| `Homeless Veterans` | Total PIT homeless veteran count | Need indicator and PVAR variable |
| `Sheltered Total Homeless Veterans` | Sheltered homeless veteran count | Supplementary need variable |
| `Unsheltered Homeless Veterans` | Unsheltered homeless veteran count | Supplementary need variable |
| `Veteran Population*` | Estimated veteran population | State size / population context |
| `Total Expenditure` | Total VA expenditure for the entity/year | Spending context and PVAR variable |
| `Medical Care` | VA medical care expenditure | Spending feature |
| `Number of CoCs` | Number of Continuum of Care entities | Service infrastructure feature |
| `log_ssvf_award_clean` | Log-transformed cleaned award variable | Stabilized modeling feature |
| `log_Homeless_Veterans` | Log-transformed homeless veteran count | Stabilized modeling feature |
| `log_Total_Expenditure` | Log-transformed total expenditure | Stabilized modeling feature |
| `ssvf_award_clean_lag1` | One-year lag of cleaned SSVF award | Forecasting feature |
| `ssvf_award_clean_lag2` | Two-year lag of cleaned SSVF award | Forecasting feature |
| `award_lag2_avg` | Average of one-year and two-year lagged award values | Historical baseline feature |

## Notes

- Dollar variables are highly skewed, so log transformations are useful for PVAR stability.
- Suspicious zero award values should be flagged instead of blindly treated as true zero funding.
- Lagged features are created after sorting by `State` and `Year` to prevent temporal leakage.
