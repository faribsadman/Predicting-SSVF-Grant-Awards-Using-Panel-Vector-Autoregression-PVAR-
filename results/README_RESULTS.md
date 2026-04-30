# Results Folder

This folder contains the submission-ready result files for the SSVF Panel VAR forecasting project.

## Files

| File | Purpose |
|---|---|
| `data_audit.csv` | Basic audit of the uploaded SSVF panel dataset |
| `model_comparison.csv` | Final model comparison table for the GitHub README/report |
| `forecast_2026_by_state.csv` | 2026 planning forecast output copied into a submission-ready name |
| `pvar_coefficients_from_latest_notebook.csv` | Clean PVAR coefficient summary from the latest notebook |
| `pvar_results_summary.md` | Plain-English interpretation of PVAR, IRF, and FEVD results |
| `subgroup_metrics.csv` | Subgroup evaluation notes for large/mid/small entities |
| `test_predictions_baseline.csv` | Time-aware test predictions for transparent baseline models |

## Recommended Final Results Story

The two-year lag average baseline is the strongest transparent forecasting benchmark. Lagged XGBoost is included as the advanced nonlinear prediction benchmark. Fixed Effects Panel VAR is the main advanced dynamic panel model and is used for interpretation through coefficients, impulse response functions, and forecast error variance decomposition.

## Important Note

PVAR results should be described as dynamic associations, not causal effects. The forecasts should be used as planning support, not official budget authority.
