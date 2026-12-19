# GlucoCare AI model card

Research prototype for retrospective analysis and synthetic demonstration. No clinical validation or intended care use.

## Inputs and training

Both models use CGM in mg/dL at minutes −25, −20, −15, −10, −5 and 0, oldest first. D1NAMO excluded before windowing. Suspect identities and repeated traces quarantined. No identity features. Historical measurements determine the current state. Future observations define outcomes only.

* REG uses DiaData V1.1 with upstream filling, 52,732,340 training windows from 1,280 participants and 900 LightGBM trees. Target is glucose exactly 30 minutes later. Native text export preserves the original fitted model.
* HIPO v2 Full uses V3.0 raw without imputation. FIT contained 674,190 positives among 30,670,184 windows from 775 participants. Class weighting and AP-based early stopping used a separate 32-person monitoring cohort (1,411,634 windows), with a 1,500-round limit.
* HIPO targets a new onset below 70 within the next six steps. A gap resets state to UNKNOWN. Only eligible AT_RISK windows can warn. ACTIVE_LOW and RECOVERING suppress new warnings until sustained recovery at or above 70 for 15 minutes. A 5–10 minute warning counts in the broader outcome.
* TUNING supplied the alarm policy and disjoint participants for logistic calibration on clipped log-odds and calibration assessment. The frozen raw cutoff 0.80 maps to calibrated probability ≥0.33398628772172295. Cooldown lasts 60 elapsed minutes across gaps. No refitting during packaging.

## Historical evaluation

REG TEST comprised 12,428,273 windows from 323 people. MAE / RMSE in mg/dL were 15.86 / 22.89 versus persistence 19.34 / 27.84. For targets below 70, REG MAE rose to 22.67 versus persistence 16.79, with positive bias of 22.48. Overlapping windows are correlated.

HIPO cohort | People evaluated | Eligible onsets | Recall 5–30 | Recall 15–30 | False alarms / evaluable patient-day | Median lead | Brier | ECE (10 bins)
---|---:|---:|---:|---:|---:|---:|---:|---:
RESERVE | 90 | 13,926 | 82.06% | 46.75% | 0.8624 | 15 min | 0.013454 | 0.001164
TEST | 308 | 43,307 | 82.16% | 46.67% | 0.8166 | 15 min | 0.013702 | 0.002269

Episode recall counts each eligible onset once. Eligibility requires 55 minutes of continuous prehistory. False-alarm exposure uses evaluable time with history and 30-minute follow-up across states. An alarm without an observed onset and incomplete follow-up is unassessable. Calibration metrics describe windows. Figures come from archived retraining_001 reports, with no new TEST run.

## Limits and disclosure risk

TEST had prior use in the project. The estimates lack independent prospective confirmation. Missingness, unknown cross-source identities, different sensor populations and source preprocessing can bias estimates. Simulated alarms do not measure clinical benefit.

* Downloadable weights expose tree structure and leaf statistics. Membership inference, inversion and rare-pattern leakage have not been ruled out. Withhold artifacts pending a documented privacy and rights review.
* Hosted inference exposes fewer details but may allow repeated queries. Presets, no uploads, session-local simulation, disabled usage statistics and loopback binding reduce exposure. They cannot establish provider logging, retention, access control or permission for hosting. Keep the demo local pending review.
