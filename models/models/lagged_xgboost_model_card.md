# Model Card: Lagged XGBoost Benchmark

## Model Purpose

Lagged XGBoost is used as the advanced nonlinear predictive benchmark for the SSVF forecasting project. It is not the main interpretability model; that role belongs to Panel VAR. XGBoost is included to test whether nonlinear relationships improve forecasting beyond simple historical baselines.

## Prediction Target

`ssvf_award_clean`: cleaned SSVF award total for each state/territory-year.

## Input Features

The model uses lagged features, including:

- SSVF award lag 1 and lag 2
- Two-year award average
- Homeless veteran count lag 1 and lag 2
- Total VA expenditure lag 1 and lag 2
- Medical care expenditure lag 1 and lag 2
- Veteran population lag 1 and lag 2
- Number of CoCs lag 1 and lag 2
- State/territory indicator

## Validation Design

The model uses time-aware validation rather than a random split.

- Training years: earlier years through 2020
- Test years: 2021 onward

This is more defensible because the project goal is forecasting future awards.

## Strengths

- Handles nonlinear patterns.
- Works well with tabular data.
- Provides feature importance for interpretation.
- Acts as a strong benchmark against simple baselines.

## Limitations

- Can overfit small panel datasets.
- Does not naturally explain dynamic feedback across variables.
- Should not be interpreted causally.
- Less aligned with panel time dynamics than PVAR.

## Reproducibility

Run:

```bash
python src/train_models.py
```

This generates model comparison metrics, predictions, feature importance, and 2026 planning forecast outputs.
