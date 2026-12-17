# A/B Testing with Python: a hands-on tutorial

Learn A/B testing (online controlled experiments) from hypothesis to ship decision: **power analysis and sample size, sample ratio mismatch, two-proportion z-test, confidence intervals, Welch's t-test, bootstrap, peeking and multiple comparisons**, finishing with a real mobile game experiment.

Seven Jupyter notebooks, each with a blank version to practise on and a completed version with explanations.

**Read first:** [LEARNINGS.md](LEARNINGS.md), a short guide to everything below.

## Results at a glance

### Real experiment: Cookie Cats
Moving the game's first gate from level 30 to level 40 lowered 7-day retention from 19.02% to 18.20% (p = 0.0016, 90,189 players). **Decision: keep level 30.** [Decision memo](reports/cookie_cats_memo.md)

![Difference in 1-day and 7-day retention with 95% confidence intervals](images/cookie_cats_retention.png)

### Simulated experiment: a new checkout page
Conversion rose from 10.0% to 11.6% (p = 0.0006). The lift is clearly above zero, but not clearly above the +1 point the business wants.

![Conversion lift with its 95% confidence interval against the zero and +1 point lines](images/checkout_result.png)

### Why sample size is decided first
![Users needed per group against the minimum detectable effect](images/sample_size.png)

### Why you should not stop early
![False positive rate rising with the number of daily looks](images/peeking.png)

## Lessons

| # | Topic | Practise | Completed |
|---|---|---|---|
| 1 | Hypothesis, primary and guardrail metrics | [lesson](lessons/01_hypothesis_and_metrics.ipynb) | [solution](solutions/01_hypothesis_and_metrics.ipynb) |
| 2 | Sample size and statistical power | [lesson](lessons/02_sample_size_and_power.ipynb) | [solution](solutions/02_sample_size_and_power.ipynb) |
| 3 | Duplicates, sample ratio mismatch, A/A test | [lesson](lessons/03_validity_checks.ipynb) | [solution](solutions/03_validity_checks.ipynb) |
| 4 | Conversion rate: z-test and confidence interval | [lesson](lessons/04_conversion_rate.ipynb) | [solution](solutions/04_conversion_rate.ipynb) |
| 5 | Revenue per user: Welch's t-test and bootstrap | [lesson](lessons/05_revenue_per_user.ipynb) | [solution](solutions/05_revenue_per_user.ipynb) |
| 6 | Peeking, multiple comparisons, segments | [lesson](lessons/06_pitfalls.ipynb) | [solution](solutions/06_pitfalls.ipynb) |
| 7 | Capstone: Cookie Cats | [lesson](lessons/07_capstone_cookie_cats.ipynb) | [solution](solutions/07_capstone_cookie_cats.ipynb) |

## Quick start (Windows, PowerShell)

```powershell
git clone https://github.com/DhruvShah-Dev/ab-testing-learning.git
cd ab-testing-learning
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
```

On macOS or Linux, use `.venv/bin/python` instead.

1. Open a notebook in `lessons/` in VS Code and pick the `.venv` interpreter as its kernel.
2. Replace each `None  # TODO` with your code and run the cell. It prints `PASS`, a hint, or `Not done yet`.
3. Compare with `solutions/` after trying. (`src/checks.py` and `src/simulate.py` also give away answers.)

## Data
- **Lessons 1-6:** simulated by [src/simulate.py](src/simulate.py), so the true effect is known. Included in the repo.
- **Lesson 7:** download `cookie_cats.csv` from [Mobile Games A/B Testing on Kaggle](https://www.kaggle.com/datasets/yufengsui/mobile-games-ab-testing) and save it as `data/raw/cookie_cats.csv`. It is not included here.

## Project layout
```
lessons/    blank exercises        src/      data generator, answer checks, charts
solutions/  completed notebooks    tests/    automated tests
reports/    decision memos         images/   charts
data/       simulated and raw data
```

## Development
```powershell
.\.venv\Scripts\python -m pytest
.\.venv\Scripts\python -m src.simulate      # regenerate simulated data
.\.venv\Scripts\python -m src.make_charts   # redraw the charts
```
