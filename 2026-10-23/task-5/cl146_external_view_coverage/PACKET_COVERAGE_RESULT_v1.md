# Packet: reading a coverage simulation and deciding what to do with it

You are asked for an independent opinion. Everything you need is in this packet. Please answer the questions in section 6 directly. No option below is marked as preferred by the authors.

## 1. Study setting (brief)

- An audit of a frozen trajectory predictor on a driving dataset. The confirmatory quantities are four mean gains (in mm of prediction error), each a mean over vehicle-days: windows are averaged within a recording, recordings within a vehicle-day, vehicle-days equally weighted.
- The sealed confirmation split has 243 vehicle-days (one recording each) in 5 city strata (141, 40, 22, 21, 19). They involve only 27 distinct vehicle-ID tokens and 86 calendar dates, so vehicle-days are crossed by token and by date. Tokens come from file names and are not verified to be physical vehicles. No confirmation outcome has been looked at.
- Registered interval: city-stratified, vehicle-day-level studentized bootstrap, 10,000 replicates, four intervals at 98.75% each (Bonferroni, family level 5%).
- Registered target ("B"): fix the predictor, the policy, the vehicle–date–city composition and the systematic effects that come with it. Day d's observed gain is Y_d = mu_d + eps_d, with mu_d fixed (absorbing vehicle, date, city effects and their interactions) and eps_d the residual from which scenes happened to be recorded that day. The target is the average of mu_d over the days.

## 2. Governance facts

- "Formal population inference" is closed by default in the protocol. A rule required that any route to open it be frozen before predictor training; that did not happen, so it is closed.
- With the door closed, the registered plan is to report the single-shot point estimates, compare them with 0 and a pre-set margin as "exceeded / did not exceed", avoid "significant", confidence intervals and p-values, and label any bootstrap band shown as a "nominal resampling band".
- A bounded, metadata-only simulation was approved as an attempt to see whether opening could be justified. Its design, scenario grid and reading rule were written and externally timestamped before it ran. The rule said: the run yields a tolerance statement only and does not by itself open the door.
- A further standing rule: the method used to open the door may not be chosen after looking at a planned development-set dependence diagnostic (not yet run). The decision whether to apply for opening is due before the confirmation split is unsealed.

## 3. The simulation

- Real confirmation incidence structure (243 days, 27 tokens, 86 dates, 5 strata). Residual variance 1 (coverage is scale-free).
- mu_d fixed within a cell. h = Var(mu)/Var(eps): h = 0 means all mu_d equal; for h > 0, mu_d is the sum of city, token, date and day components of equal variance.
- eps = sqrt(rho_date)·Z_date + sqrt(rho_veh)·Z_token + sqrt(1 − rho_date − rho_veh)·e_d, with Z shared by days on the same date / with the same token. e_d is normal, t(3) scaled to unit variance, a "rare large gain" mixture (3% of days shifted by +8 sd, centred and rescaled), or "sparse" (25% of days active).
- Four correlated parameters per data set (60% shared, 40% specific in every component). Family non-coverage = any of the four intervals misses the cell's target. 2,000 data sets per cell; Monte Carlo SE about 0.005 near 5%.
- Pre-set review line: 0.05 + 3·sqrt(0.05·0.95/2000) = 0.0646.
- A comparison method was run on the same data, declared in advance as a comparison only: additive two-way cluster variance V = V_token + V_date − V_day (each with G/(G−1)), unstratified mean, interval mean ± t(26; 0.99375)·sqrt(V).

## 4. Results

"SE ratio" = mean estimated SE ÷ Monte Carlo SD of the estimate (average over the four parameters); below 1 means the SE is too small. "Width ratio" = comparison width ÷ registered width.

| Cell | e | rho_date | rho_veh | h | Registered: family non-coverage | SE ratio | Mean width | Comparison: family non-coverage | Width ratio |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | normal | 0.00 | 0.00 | 0 | 0.0400 | 1.00 | 0.322 | 0.0660 | 1.03 |
| 2 | normal | 0.00 | 0.00 | 1 | 0.0040 | 1.39 | 0.449 | 0.0000 | 2.61 |
| 3 | normal | 0.00 | 0.00 | 4 | 0.0000 | 2.15 | 0.703 | 0.0000 | 3.23 |
| 4 | t3 | 0.00 | 0.00 | 0 | 0.0340 | 1.00 | 0.323 | 0.0580 | 1.01 |
| 5 | rare | 0.00 | 0.00 | 0 | 0.0495 | 0.97 | 0.336 | 0.0765 | 0.99 |
| 6 | sparse | 0.00 | 0.00 | 0 | 0.0255 | 1.01 | 0.321 | 0.0665 | 1.03 |
| 7 | normal | 0.05 | 0.00 | 0 | 0.0610 | 0.95 | 0.322 | 0.0505 | 1.10 |
| 8 | normal | 0.10 | 0.00 | 0 | 0.0755 | 0.90 | 0.322 | 0.0495 | 1.16 |
| 9 | normal | 0.20 | 0.00 | 0 | 0.1300 | 0.80 | 0.322 | 0.0495 | 1.28 |
| 10 | normal | 0.40 | 0.00 | 0 | 0.2330 | 0.70 | 0.320 | 0.0455 | 1.49 |
| 11 | normal | 0.20 | 0.00 | 1 | 0.0215 | 1.09 | 0.448 | 0.0000 | 2.66 |
| 12 | normal | 0.00 | 0.02 | 0 | 0.0940 | 0.87 | 0.322 | 0.0685 | 1.16 |
| 13 | normal | 0.00 | 0.05 | 0 | 0.1620 | 0.76 | 0.321 | 0.0675 | 1.34 |
| 14 | normal | 0.00 | 0.10 | 0 | 0.2880 | 0.65 | 0.320 | 0.0650 | 1.59 |
| 15 | normal | 0.00 | 0.20 | 0 | 0.4745 | 0.52 | 0.317 | 0.0610 | 2.00 |
| 16 | normal | 0.00 | 0.10 | 1 | 0.0785 | 0.89 | 0.446 | 0.0000 | 2.75 |
| 17 | normal | 0.10 | 0.05 | 0 | 0.2030 | 0.72 | 0.321 | 0.0495 | 1.45 |
| 18 | normal | 0.20 | 0.10 | 0 | 0.3575 | 0.58 | 0.319 | 0.0645 | 1.77 |
| 19 | t3 | 0.20 | 0.00 | 0 | 0.1480 | 0.80 | 0.322 | 0.0530 | 1.27 |
| 20 | rare | 0.20 | 0.00 | 0 | 0.1165 | 0.81 | 0.327 | 0.0450 | 1.26 |

Reading under the pre-set rule:
- Step 1 (cells 1–6, independent residuals): the registered interval is at or below the line in all six.
- Step 2: along rho_date (cells 7–10) the largest value not above the line is 0.05; along rho_veh (cells 12–15) the smallest value tested, 0.02, is already above the line.
- No rerun, no change of grid, seeds or thresholds.

## 5. Options that have been mentioned (not exhaustive, none preferred)

- (a) Keep formal inference closed; report point estimates and the nominal band as planned.
- (b) As (a), and attach to the nominal band an explicit tolerance statement derived from this simulation.
- (c) As (a), and show the comparison method's band next to the registered band as a second nominal band.
- (d) Apply to open formal inference with the registered interval.
- (e) Apply to open formal inference with the comparison method or another method.
- (f) Something else.

## 6. Questions

1. What do these results establish, and what do they not establish? Is anything in the design or the table misleading or easy to over-read?
2. Should the authors apply to open formal inference? If so with which method and on what argument; if not, is that conclusion final or contingent on something obtainable?
3. Is it advisable to show a second band from the comparison method? What would it add, what risks does it carry (for example, readers or authors choosing between two bands), and how should it be labelled if shown?
4. If a tolerance statement is attached to the nominal band, how should it be worded so that it is accurate given how the grid was built (h = 0 as the worst case, equicorrelated normal components, the specific values tested, Monte Carlo error)?
5. The authors' working belief is that, from the day-level gains alone, a fixed token-level component of mu_d (harmless for target B) cannot be told apart from residual correlation among days sharing a token (harmful). Is that correct? Is there any analysis of development or confirmation data, or any additional information, that could bear on which of the two is present?
6. Anything in this situation you think is being overlooked.
