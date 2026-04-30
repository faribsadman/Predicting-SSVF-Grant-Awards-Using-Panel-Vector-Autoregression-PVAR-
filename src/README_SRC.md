# Submission-Ready `src/` Folder for SSVF PVAR Project

Copy this `src/` folder into your GitHub repository root.

Recommended repository root folders:

```text
ssvf-pvar-forecasting/
├── data/raw/ssvf_Zero.csv
├── data/processed/
├── results/
├── images/
├── models/
└── src/
```

## Run Order

From the repository root:

```bash
python src/preprocessing.py
python src/generate_eda.py
python src/train_models.py
```

Then run the PVAR model in R:

```bash
Rscript src/pvar_model.R
```

Or run the Python pipeline together:

```bash
python src/run_all.py
```

## Main Project Framing

- Historical baselines and Lagged XGBoost are used as forecasting benchmarks.
- Fixed Effects Panel VAR is the main advanced model.
- PVAR is used to explain dynamic relationships among SSVF funding, homeless veteran counts, and VA spending context.
- IRF and FEVD are the main interpretation outputs.

## Important Note

The PVAR results show dynamic associations, not causal effects. Do not claim that SSVF awards directly cause homelessness to decrease.
