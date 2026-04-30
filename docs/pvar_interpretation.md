# Panel VAR Interpretation

## Why Panel VAR?

This project uses Panel VAR because the data has a panel structure: many states and territories observed over a limited number of years.

A separate VAR model for each state would be unstable because each entity has too few annual observations. Panel VAR solves this by pooling information across entities while still modeling lagged relationships over time.

---

## Variables Used in the PVAR System

The main PVAR model uses three log-transformed variables:

| Variable | Meaning |
|---|---|
| `log_ssvf_award_total` | Log of cleaned SSVF award total |
| `log_Homeless.Veterans` | Log of homeless veteran count |
| `log_Total.Expenditure` | Log of total VA expenditure |

Logs are used because the raw variables are highly skewed and measured on very different scales.

---

## Why Fixed Effects?

States and territories differ in persistent ways, such as population size, veteran population, housing costs, service infrastructure, and reporting patterns.

Fixed effects help control for these time-invariant differences so the model focuses more on within-entity changes over time.

---

## Main Coefficient Interpretation

The updated PVAR framing uses this coefficient summary:

| Lagged Variable | SSVF Funding Response | Homeless Veterans Response | VA Spending Response |
|---|---:|---:|---:|
| Lagged SSVF Funding | 0.09 ** | -0.04 | -0.03 *** |
| Lagged Homeless Veterans | -0.03 | 0.28 *** | -0.07 *** |
| Lagged Total Expenditure | 0.32 *** | -0.62 *** | 0.95 *** |

## Key Interpretation

1. **SSVF awards show moderate persistence.**  
   The positive lagged SSVF coefficient means award levels tend to carry over to some extent from one year to the next.

2. **Homeless veteran counts are persistent.**  
   States or territories with higher homeless veteran counts tend to remain higher in the next period.

3. **VA spending is highly persistent.**  
   The large positive spending coefficient is expected because government expenditure patterns generally change gradually.

4. **Lagged expenditure is positively associated with future SSVF awards.**  
   This suggests that broader VA spending context is dynamically connected to future SSVF funding.

5. **The model is not causal.**  
   These results are dynamic associations. They do not prove that increasing funding directly causes homelessness to decrease.

---

## Impulse Response Function Interpretation

Impulse Response Functions show how a one-time shock to one variable affects the system over future horizons.

For this project, IRFs help answer questions like:

- What happens to homeless veteran counts after a one-time shock to SSVF funding?
- What happens to SSVF awards after a shock to VA expenditure?
- Do effects last, grow, or fade over time?

Main IRF interpretation:

- Effects are strongest in the first few horizons.
- Effects generally fade over time.
- The system appears to stabilize rather than explode.
- Funding, homelessness, and expenditure context are dynamically connected.

---

## Forecast Error Variance Decomposition Interpretation

Forecast Error Variance Decomposition explains how much of each variable's forecast uncertainty comes from shocks to itself versus shocks to other variables.

Main FEVD interpretation:

- Own-variable shocks explain most short-run variation.
- Cross-variable relationships become more meaningful over longer horizons.
- SSVF awards, homelessness need, and expenditure context interact over time, but persistence remains important.

---

## Safe Presentation Language

Use this wording:

> The Panel VAR results suggest dynamic associations among SSVF funding, homeless veteran counts, and VA expenditure context over time.

Avoid this wording:

> The model proves that SSVF funding causes homelessness to decrease.

---

## Final PVAR Summary

The PVAR model is the strongest technical part of the project because it goes beyond point prediction. It explains how the system behaves over time and provides interpretable outputs through coefficients, IRFs, and FEVD.
