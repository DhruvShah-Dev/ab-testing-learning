# A/B testing cheat sheet

A one-page review of everything the course covers. It's best read **after** the lessons, or before an interview. Each section links to a notebook with the code and results. Unfamiliar word? See the [glossary](GLOSSARY.md). Completely new? Start with [Lesson 0](lessons/00_what_is_ab_testing.ipynb).

An **A/B test** shows the current version (control) to one random group and a new version (treatment) to another. Because chance alone decides who is in which group, a difference larger than chance explains can be credited to the change.

## The workflow
1. Write the hypothesis and metrics.
2. Calculate the sample size.
3. Run the test without stopping early.
4. Check that the data can be trusted.
5. Measure the effect and its uncertainty.
6. Decide, and write it down.

## 1. Plan before you look ([notebook](solutions/01_hypothesis_and_metrics.ipynb))
- State a **null hypothesis**: the change makes no difference.
- Pick **one primary metric** that decides the test.
- Add **guardrail metrics**, things that must not get worse.
- Randomize **users**, not page views, so each person sees one version.

## 2. Size the test ([notebook](solutions/02_sample_size_and_power.ipynb))
- **alpha** (0.05) is the false alarm rate you accept when nothing has changed.
- **Power** (0.80) is the chance of detecting an effect of the size you planned for.
- To detect a lift from 10% to 11.5% you need 6,690 users per group. For half that lift you need 25,946.
- Run whole weeks.

![Users per group against the effect to detect](images/sample_size.png)

## 3. Check the data ([notebook](solutions/03_validity_checks.ipynb))
- Remove duplicate users.
- Test for **sample ratio mismatch**: are the groups as large as the split promised? In our broken dataset, 9,990 against 9,327 (p = 0.000002) exposed lost mobile users.
- If the split is wrong, fix the cause and rerun. Trimming the bigger group does not repair it.

## 4. Read the result ([notebook](solutions/04_conversion_rate.ipynb))
- A **p-value** is the chance of a difference at least this large if there were no real effect. It is not the chance that the change works.
- A **95% confidence interval** gives the plausible size of the effect.
- Our checkout: +1.5 points, interval +0.7 to +2.4, p = 0.0006. Clearly better than nothing, not clearly better than the +1 point target.

![Conversion lift and confidence interval](images/checkout_result.png)

## 5. Money metrics ([notebook](solutions/05_revenue_per_user.ipynb))
- Average over every user, including those who bought nothing.
- Revenue is skewed and noisy. Use Welch's t-test and cross-check with a bootstrap.

## 6. Common traps ([notebook](solutions/06_pitfalls.ipynb))
| Trap | What happens | What to do |
|---|---|---|
| Peeking | Daily checks turn a 5% false alarm rate into about 20% | Fix the sample size, or use sequential testing |
| Many metrics | 10 tests give a 40% chance of a false positive | Correct for it, for example with Bonferroni |
| Segment digging | Small slices give unstable results | Treat them as ideas to test next |

![False positive rate rising with daily looks](images/peeking.png)

## 7. A real experiment ([notebook](solutions/07_capstone_cookie_cats.ipynb), [memo](reports/cookie_cats_memo.md))
The mobile game Cookie Cats moved its first gate from level 30 to 40. 7-day retention fell from 19.02% to 18.20% (p = 0.0016). **Decision: keep level 30.**

![Retention differences with confidence intervals](images/cookie_cats_retention.png)

Lessons from real data: one player can have 49,854 rounds, most players never reach the feature being tested, and you must not filter on behaviour the change itself can affect.

## Before you trust any A/B test, ask
- Was the sample size decided in advance?
- Do the group sizes match the planned split?
- Is the primary metric the one chosen beforehand?
- How big is the effect, and how wide is the interval?
- Is it big enough to matter?
