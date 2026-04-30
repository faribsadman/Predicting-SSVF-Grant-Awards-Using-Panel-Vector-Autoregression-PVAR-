# Models Folder

This folder contains the submission-ready model documentation and lightweight model artifacts for the SSVF Panel VAR forecasting project.

The project intentionally keeps the GitHub `models/` folder lightweight. The trained machine learning model can be regenerated from the reproducible scripts in `src/`, while the Panel VAR specification and coefficient summary are documented here for review.

## Included Files

| File | Purpose |
|---|---|
| `model_registry.csv` | Summary of all models used in the project |
| `feature_schema.json` | Final features used by the lagged forecasting models |
| `baseline_model_definition.json` | Definitions for historical baseline models |
| `lagged_xgboost_model_card.md` | Model card for the Lagged XGBoost benchmark |
| `pvar_model_card.md` | Model card for the Fixed Effects Panel VAR model |
| `pvar_specification.json` | Reproducible PVAR model specification |
| `pvar_coefficients_from_latest_notebook.csv` | Main PVAR coefficient summary from the latest notebook |
| `model_artifact_note.md` | Explains how to regenerate binary model artifacts |

## How to Regenerate Model Outputs

From the root of the repository, run:

```bash
python src/preprocessing.py
python src/generate_eda.py
python src/train_models.py
Rscript src/pvar_model.R
```

The Python scripts generate predictive benchmark outputs. The R script generates PVAR coefficient, IRF, and FEVD outputs.
