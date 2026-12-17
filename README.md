# Learning A/B testing

A hands-on project: seven notebooks that take an A/B test from hypothesis to ship decision. Lessons 1-6 use simulated data from an online shop testing a new checkout page. Lesson 7 applies the same steps to the Cookie Cats mobile game experiment.

**Start here:** [LEARNINGS.md](LEARNINGS.md) is a short guide to everything the project covers.

| Folder | Use it to |
|---|---|
| `lessons/` | Practise: blank exercises with checks |
| `solutions/` | Learn or teach: completed notebooks with results, charts and explanations |
| `reports/` | See a finished decision memo |

## Setup (Windows, PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
```

In VS Code, open a notebook in `lessons/` and pick the `.venv` interpreter as its kernel.

## How to work
1. Open the notebook in `lessons/`.
2. Read the explanation, then replace each `None  # TODO` with your code.
3. Run the cell. It prints `PASS`, a hint, or `Not done yet`.
4. Compare with `solutions/` only after trying. (`src/checks.py` and `src/simulate.py` also give away answers.)

## Lessons

1. Hypothesis and metrics
2. Sample size and power
3. Validity checks: duplicates, sample ratio mismatch, A/A test
4. Conversion rate: z-test and confidence interval
5. Revenue per user: Welch t-test and bootstrap
6. Pitfalls: peeking, multiple comparisons, segments
7. Capstone: Cookie Cats and a decision memo

## Cookie Cats data (lesson 7)
Download `cookie_cats.csv` from [Mobile Games A/B Testing on Kaggle](https://www.kaggle.com/datasets/yufengsui/mobile-games-ab-testing) (free account) and save it as `data/raw/cookie_cats.csv`. It is not included in this repository.

## Checks
```powershell
.\.venv\Scripts\python -m pytest
.\.venv\Scripts\python -m src.simulate   # regenerate the simulated data
```
