# Experiment decision memo: Cookie Cats gate position

**Recommendation:** don't ship. Keep the first gate at level 30.

## What we tested
Moving the first gate from level 30 (control) to level 40 (treatment).
H0: retention is the same for both positions. H1: it differs.
90,189 players who installed the game while the test was running. Dates are not in the data.

## Metrics
7-day retention (used for the decision) and 1-day retention. No smallest worthwhile effect was recorded with the data.

## Data checks
- No duplicate players and no missing values.
- 44,700 control and 45,489 treatment. Sample ratio p = 0.0086: not an alarm at the 0.001 level, but worth confirming how players were assigned.
- One player with 49,854 rounds. Removing them does not change the retention results.

## Results
| Metric | gate_30 | gate_40 | Difference in points (95% CI) | p-value |
|---|---|---|---|---|
| 1-day retention | 44.82% | 44.23% | -0.59 (-1.24 to +0.06) | 0.074 |
| 7-day retention | 19.02% | 18.20% | -0.82 (-1.33 to -0.31) | 0.0016 |

## Risks and limits
- 63% of players played fewer than 30 rounds and could not have reached either gate, so the effect on players who do reach it is probably larger than measured.
- No revenue data, so we cannot say what the gate position does to purchases.
- The test compares levels 30 and 40 only. It says nothing about level 20 or 50.

## Next step
Keep level 30. If the team still wants to change the gate, run a new test with revenue as a second metric and a sample size set in advance.
