# Defense Talking Points

## Opening Statement

Our project predicts and interprets 2026 SSVF grant award patterns using a state/territory-year panel dataset. SSVF funding supports veteran homelessness prevention and rapid rehousing, so early planning estimates can help agencies prepare staffing, outreach, case management, and housing-service capacity.

---

## What Problem Are You Solving?

We are solving a planning problem. Agencies need to prepare before future award levels are fully known. Our model provides data-supported estimates and dynamic insights that can support planning conversations.

---

## What Data Did You Use?

We combined three major types of data:

1. SSVF award totals.
2. HUD PIT homeless veteran counts.
3. VA GDX expenditure data.

The final dataset is a state/territory-year panel.

---

## Why Is This a Good Data Science Problem?

It requires data integration, cleaning, forecasting, model comparison, and interpretation. The data is also challenging because it has many entities but only a limited number of years per entity.

---

## Why Panel VAR?

Panel VAR is appropriate because the project has many states/territories but few annual observations per entity. A regular VAR for each state would be unstable. PVAR pools information across states while still modeling lagged dynamic relationships.

---

## What Variables Are in the PVAR?

The main PVAR system uses:

- Log SSVF award total.
- Log homeless veteran count.
- Log total VA expenditure.

These variables represent funding, need, and spending context.

---

## Why Use Logs?

The raw variables are highly skewed and measured on very different scales. Logs make the model more stable and easier to interpret.

---

## What Did the PVAR Show?

The PVAR showed persistence in funding, homelessness, and spending. VA spending was especially persistent, and lagged expenditure was positively associated with future SSVF funding.

---

## What Are IRFs?

Impulse Response Functions show how a one-time shock to one variable affects the others over future horizons. In this project, the IRFs show that effects are strongest in early horizons and generally fade over time.

---

## Is This Causal?

No. PVAR shows dynamic associations, not causal proof. We do not claim that SSVF awards directly cause homelessness to decrease. The model supports forecasting and interpretation, not causal policy evaluation.

---

## Why Include XGBoost?

XGBoost is included as a nonlinear predictive benchmark. It helps compare PVAR against a machine learning model. However, PVAR is the main advanced model because it directly models the dynamic system.

---

## Biggest Limitation

The biggest limitation is small time depth. We have many states and territories, but not many years per entity. That limits model complexity and makes uncertainty estimation important.

---

## Final Recommendation

Use the project as a decision-support tool for early planning. It can help identify expected funding patterns and planning risks, but it should not replace official VA award decisions.
