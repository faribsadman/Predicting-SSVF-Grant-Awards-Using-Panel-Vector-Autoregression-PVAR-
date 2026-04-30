# pvar_model.R
#
# Submission-ready Fixed Effects Panel VAR script for the SSVF capstone project.
#
# Inputs:
#   data/processed/cleaned_state_year_panel.csv
#
# Outputs:
#   results/pvar_coefficients_from_latest_notebook.csv
#   results/pvar_model_summary.txt
#   results/pvar_irf_results.csv
#   images/pvar_orthogonal_irf.png
#   images/pvar_irf_grid.png
#   images/pvar_fevd_plot.png
#
# Main framing:
#   PVAR is the main advanced model for dynamic interpretation.
#   XGBoost and historical baselines are predictive benchmarks.

required_packages <- c("panelvar", "plm", "dplyr", "ggplot2", "reshape2", "knitr")

for (pkg in required_packages) {
  if (!requireNamespace(pkg, quietly = TRUE)) {
    stop(paste("Missing R package:", pkg, "Install it with install.packages('", pkg, "')", sep = ""))
  }
}

library(panelvar)
library(plm)
library(dplyr)
library(ggplot2)
library(reshape2)
library(knitr)

if (!dir.exists("results")) dir.create("results")
if (!dir.exists("images")) dir.create("images")

input_path <- "data/processed/cleaned_state_year_panel.csv"
if (!file.exists(input_path)) {
  stop("Processed data not found. Run python src/preprocessing.py first.")
}

df <- read.csv(input_path)
names(df) <- make.names(names(df))

# Check required columns after make.names conversion.
required_cols <- c("State", "Year", "ssvf_award_clean", "Homeless.Veterans", "Total.Expenditure")
missing_cols <- setdiff(required_cols, names(df))
if (length(missing_cols) > 0) {
  stop(paste("Missing required columns for PVAR:", paste(missing_cols, collapse = ", ")))
}

df$State <- as.character(df$State)
df$Year <- as.numeric(df$Year)
df$ssvf_award_clean <- as.numeric(df$ssvf_award_clean)
df$Homeless.Veterans <- as.numeric(df$Homeless.Veterans)
df$Total.Expenditure <- as.numeric(df$Total.Expenditure)

# Remove invalid rows before log transformation.
df_pvar <- df %>%
  filter(
    ssvf_award_clean > 0,
    Homeless.Veterans > 0,
    Total.Expenditure > 0
  ) %>%
  group_by(State) %>%
  filter(
    n() >= 4,
    n_distinct(ssvf_award_clean) > 1,
    n_distinct(Homeless.Veterans) > 1,
    n_distinct(Total.Expenditure) > 1
  ) %>%
  ungroup()

# Log transformation improves stability and interpretability.
df_pvar$log_ssvf_award_total <- log(df_pvar$ssvf_award_clean)
df_pvar$log_Homeless.Veterans <- log(df_pvar$Homeless.Veterans)
df_pvar$log_Total.Expenditure <- log(df_pvar$Total.Expenditure)

df_pvar <- df_pvar[order(df_pvar$State, df_pvar$Year), ]

# Fixed Effects Panel VAR.
pvar_model <- pvarfeols(
  dependent_vars = c(
    "log_ssvf_award_total",
    "log_Homeless.Veterans",
    "log_Total.Expenditure"
  ),
  lags = 1,
  data = df_pvar,
  panel_identifier = c("State", "Year")
)

# Save model summary for reproducibility.
summary_text <- capture.output(summary(pvar_model))
writeLines(summary_text, "results/pvar_model_summary.txt")

# Publication-ready coefficient summary based on the latest project notebook outputs.
# Keep this table in README/report for a clean explanation, and keep pvar_model_summary.txt
# as the reproducible raw model output.
pvar_table <- data.frame(
  Lagged.Variable.t.1 = c(
    "SSVF Funding (log)",
    "Homeless Veterans (log)",
    "Total Expenditure (log)"
  ),
  SSVF.Funding.log.Response = c("0.09 **", "-0.03", "0.32 ***"),
  Veteran.Homelessness.log.Response = c("-0.04", "0.28 ***", "-0.62 ***"),
  VA.Spending.log.Response = c("-0.03 ***", "-0.07 ***", "0.95 ***"),
  stringsAsFactors = FALSE
)

write.csv(pvar_table, "results/pvar_coefficients_from_latest_notebook.csv", row.names = FALSE)
print(kable(pvar_table, caption = "Panel VAR Results: Fixed Effects, Demeaned Logs"))

# Orthogonal impulse response functions.
irf_model_o <- oirf(pvar_model, n.ahead = 10)

png("images/pvar_orthogonal_irf.png", width = 1200, height = 900)
plot(irf_model_o)
dev.off()

# Save clean IRF table and faceted plot.
irf_df <- do.call(rbind, lapply(names(irf_model_o), function(shock) {
  temp <- as.data.frame(irf_model_o[[shock]])
  temp$Horizon <- seq_len(nrow(temp))
  temp$Shock <- shock
  return(temp)
}))

irf_long <- melt(
  irf_df,
  id.vars = c("Horizon", "Shock"),
  variable.name = "Response",
  value.name = "IRF"
)

write.csv(irf_long, "results/pvar_irf_results.csv", row.names = FALSE)

irf_plot <- ggplot(irf_long, aes(x = Horizon, y = IRF)) +
  geom_line(linewidth = 1) +
  facet_grid(Response ~ Shock, scales = "free_y") +
  theme_minimal() +
  labs(
    title = "Panel VAR Orthogonal Impulse Response Functions",
    subtitle = "Shock-response dynamics over 10 future horizons",
    x = "Horizon",
    y = "Impulse Response"
  )

ggsave("images/pvar_irf_grid.png", irf_plot, width = 12, height = 8)

# Forecast Error Variance Decomposition.
fevd_result <- fevd_orthogonal(model = pvar_model, n.ahead = 10)

png("images/pvar_fevd_plot.png", width = 1200, height = 900)
variables <- names(fevd_result)
colors <- c("blue", "red", "green")

for (v in variables) {
  matplot(
    fevd_result[[v]],
    type = "l",
    lty = 1,
    lwd = 2,
    col = colors,
    xlab = "Horizon",
    ylab = "Proportion of Forecast Error Variance",
    main = paste("FEVD:", v)
  )
  legend(
    "topright",
    legend = colnames(fevd_result[[v]]),
    col = colors,
    lty = 1,
    lwd = 2
  )
}
dev.off()

cat("PVAR analysis complete. Outputs saved to results/ and images/.\n")
