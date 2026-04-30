# GitHub Submission Checklist

Use this checklist before final submission.

## Required by Assignment

- [x] Clean repository structure.
- [x] README.md included.
- [x] Business problem explained.
- [x] Project overview included.
- [x] Data sources listed with links.
- [x] Data preprocessing explained.
- [x] EDA section included.
- [x] At least two models included.
- [x] Baseline model included.
- [x] Advanced model included.
- [x] PVAR emphasized as main advanced model.
- [x] Model comparison included.
- [x] Evaluation metrics included.
- [x] Model interpretation included.
- [x] PVAR coefficient interpretation included.
- [x] IRF explanation included.
- [x] FEVD explanation included.
- [x] Key insights included.
- [x] Conclusion included.
- [x] Future work included.
- [x] How-to-run instructions included.
- [x] Repository structure explanation included.
- [x] requirements.txt included.

---

## Files to Upload

Recommended final files:

```text
README.md
requirements.txt
.gitignore
app.py
data/raw/ssvf_Zero.csv
notebooks/Cap_Code_10_latest_original.ipynb
src/preprocessing.py
src/generate_eda.py
src/train_models.py
src/pvar_model.R
src/run_all.py
docs/methodology.md
docs/pvar_interpretation.md
docs/data_dictionary.md
docs/defense_talking_points.md
docs/github_submission_checklist.md
```

---

## Run Before Submitting

```bash
python src/preprocessing.py
python src/generate_eda.py
python src/train_models.py
Rscript src/pvar_model.R
```

---

## Final Quality Check

- [ ] README opens cleanly on GitHub.
- [ ] No informal comments are visible in public-facing notebooks.
- [ ] No failed cells remain in the cleaned notebook.
- [ ] The year range is consistent across README, report, and slides.
- [ ] The dataset is described as state/territory-year if territories are included.
- [ ] PVAR is described as dynamic association, not causality.
- [ ] XGBoost is described as a benchmark, not the main final model.
- [ ] Forecasts are described as decision-support estimates.
- [ ] Images render correctly.
- [ ] Results CSVs are included.

---

## Best Final Project Description

Use this as your GitHub repo description:

> Forecasting and interpreting Veteran SSVF award patterns using a state/territory-year panel dataset. Historical baselines and Lagged XGBoost provide predictive benchmarks, while Fixed Effects Panel VAR is used as the main advanced model to analyze dynamic relationships among SSVF funding, homelessness, and VA spending over time.
