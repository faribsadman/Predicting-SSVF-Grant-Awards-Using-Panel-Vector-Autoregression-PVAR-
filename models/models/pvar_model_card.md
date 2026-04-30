# Model Card: Fixed Effects Panel VAR

## Model Purpose

Fixed Effects Panel VAR is the main advanced model in this project. It is used to analyze dynamic relationships among SSVF funding, homeless veteran counts, and VA expenditure context across states/territories over time.

## Why Panel VAR?

The dataset has many entities but a limited number of years per entity. A separate VAR for each state would be unstable because each state has too few observations. Panel VAR pools information across entities while preserving lagged time dynamics.

## Endogenous Variables

The main PVAR system uses log-transformed variables:

- `log_ssvf_award_total`
- `log_Homeless.Veterans`
- `log_Total.Expenditure`

## Specification

- Model type: Fixed Effects Panel VAR
- Lag order: 1
- Transformation: natural log
- Entity fixed effects: yes
- Panel identifiers: `State`, `Year`

General form:

```text
Y_it = A1Y_i,t-1 + entity fixed effects + error_it
```

## Interpretation Outputs

The PVAR workflow produces:

- Coefficient table
- Orthogonal impulse response functions
- Generalized impulse response functions where applicable
- Forecast error variance decomposition

## Main Interpretation

The latest project results suggest:

- SSVF awards show moderate persistence.
- Homeless veteran counts show persistence.
- VA spending context is highly persistent.
- Lagged VA expenditure is positively associated with future SSVF funding.
- IRF effects tend to be strongest in early horizons and fade over time.

## Causal Warning

The PVAR model shows dynamic associations, not causal effects. It should not be used to claim that SSVF funding directly causes homelessness to increase or decrease.

## Reproducibility

Run:

```bash
Rscript src/pvar_model.R
```

The R script generates PVAR coefficients, IRFs, and FEVD outputs.
