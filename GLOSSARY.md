# Glossary

Every term used in the lessons, in plain English. The lesson where each one is introduced is in brackets.

## The basics

| Term | Meaning |
|---|---|
| **A/B test** | Randomly show some people the current version (A) and others a new version (B) at the same time, then compare how they behave. Also called an *online controlled experiment*. (Lesson 0) |
| **Control** | The group that sees the current version. The baseline you compare against. (Lesson 0) |
| **Treatment** | The group that sees the new version. (Lesson 0) |
| **Random assignment** | Letting chance decide who sees which version, so the groups are alike in every way except the change. (Lesson 0) |
| **Conversion rate** | The share of people who do the thing you want, such as buying. 120 buyers out of 1,000 visitors is a 12% conversion rate. (Lesson 0) |
| **Percentage point** | The plain difference between two percentages. Going from 10% to 11.5% is +1.5 percentage points (but a 15% relative increase). (Lesson 0) |
| **Noise** | The random wobble that makes two groups differ even when nothing is different between them. (Lesson 0) |
| **Statistically significant** | The gap is bigger than noise would usually produce, conventionally a p-value below 0.05. It says the effect is probably real, not that it is big or important. (Lesson 0) |

## Planning a test

| Term | Meaning |
|---|---|
| **Hypothesis** | The claim the test checks. (Lesson 1) |
| **Null hypothesis (H0)** | The "nothing changed" claim: the new version makes no difference. The test looks for evidence against it. (Lesson 1) |
| **Alternative hypothesis (H1)** | The claim that the new version does make a difference. (Lesson 1) |
| **Primary metric** | The one number, chosen before the test, that decides whether to ship. (Lesson 1) |
| **Guardrail metric** | A number that must not get worse, such as revenue or page speed, even if the primary metric improves. (Lesson 1) |
| **Randomization unit** | What gets assigned to a group, usually a user, so each person always sees the same version. (Lesson 1) |
| **Baseline** | The current value of the metric, for example a 10% conversion rate today. (Lesson 2) |
| **Minimum detectable effect (MDE)** | The smallest change worth detecting. Smaller MDEs need many more users. (Lesson 2) |
| **Alpha (α)** | The false alarm rate you accept: how often you would wrongly "find" an effect when there is none. Usually 0.05 (5%). (Lesson 2) |
| **Power** | The chance of detecting an effect of the size you planned for, if it is real. Usually 0.80 (80%). (Lesson 2) |
| **Sample size** | How many users each group needs, calculated before the test starts. (Lesson 2) |

## Checking the data

| Term | Meaning |
|---|---|
| **Duplicate** | The same user appearing more than once. Must be removed before analysis. (Lesson 3) |
| **Sample ratio mismatch (SRM)** | The groups are not the size the split promised, such as 9,990 against 9,327 in a 50/50 test. A sign that assignment or tracking is broken. (Lesson 3) |
| **Chi-square test** | The test used to check for SRM. A p-value below 0.001 is the usual alarm. (Lesson 3) |
| **A/A test** | Both groups see the same version. Useful for checking your setup and for seeing what noise looks like. (Lesson 3) |

## Reading the result

| Term | Meaning |
|---|---|
| **p-value** | If there were truly no effect, how often luck alone would give a gap at least this big. It is **not** the chance that the change works. (Lesson 4) |
| **Confidence interval (CI)** | The range of effect sizes that fit the data. A 95% CI of +0.7 to +2.4 points means the true lift is probably somewhere in that range. (Lesson 4) |
| **Two-proportion z-test** | The standard test for comparing two rates, such as conversion rates. (Lesson 4) |
| **Lift** | How much the treatment changed the metric compared with control. (Lesson 4) |
| **Revenue per user** | Total revenue divided by *all* users in the group, including those who bought nothing. (Lesson 5) |
| **Skewed data** | Data where most values are small (often zero) and a few are very large, like revenue. (Lesson 5) |
| **Welch's t-test** | A test for comparing two averages that does not assume both groups are equally spread out. (Lesson 5) |
| **Bootstrap** | Resampling your own data many times to see how much an answer could move. Gives a confidence interval without a formula. (Lesson 5) |

## Common traps

| Term | Meaning |
|---|---|
| **False positive** | Concluding there is an effect when there is none. (Lesson 6) |
| **Peeking** | Checking results repeatedly and stopping as soon as they look significant. It makes false positives far more likely. (Lesson 6) |
| **Sequential testing** | Methods designed to allow repeated looks at the data safely. (Lesson 6) |
| **Multiple comparisons** | Testing many metrics or groups at once, which raises the chance that at least one "wins" by luck. (Lesson 6) |
| **Bonferroni correction** | A simple fix for multiple comparisons: divide alpha by the number of tests. (Lesson 6) |
| **Segment** | A slice of users, such as mobile users only. Segment results are noisier and best treated as ideas for the next test. (Lesson 6) |

## The capstone

| Term | Meaning |
|---|---|
| **Retention** | The share of users who come back after a set time, such as 1 day or 7 days after installing. (Lesson 7) |
| **Gate** | In the Cookie Cats game, a point where players must wait or pay to continue. (Lesson 7) |
| **Decision memo** | A short write-up of what was tested, what was found and what to do next. (Lesson 7) |
