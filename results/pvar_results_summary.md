# PVAR Results Summary

## Main Advanced Model

The main advanced model is a Fixed Effects Panel VAR using log-transformed variables:

- log SSVF award total
- log homeless veteran count
- log total VA expenditure

This model is emphasized because the project has a large-N, small-T panel structure: many states/territories but a limited number of annual observations per entity.

## Main Coefficient Interpretation

The log-transformed PVAR results suggest that:

- SSVF funding has moderate persistence across years.
- Homeless veteran counts are persistent over time.
- VA total expenditure is highly persistent.
- Lagged VA expenditure is positively associated with future SSVF funding.
- Relationships should be interpreted as dynamic associations, not causal effects.

## IRF Interpretation

Impulse Response Functions show how a one-time shock to one variable affects the rest of the system over future horizons. The main pattern is that responses are strongest in the first few horizons and then fade, suggesting the system stabilizes over time.

## FEVD Interpretation

Forecast Error Variance Decomposition shows that own-variable shocks explain most short-run variation, while cross-variable effects become more meaningful over later horizons.

## Use in Final Project

Use the historical baselines and Lagged XGBoost for forecast benchmarking. Use PVAR as the primary dynamic interpretation model.
