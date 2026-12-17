# A/B Testing from Zero

**A free, hands-on course on how companies decide whether a change actually worked.** No statistics background needed.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DhruvShah-Dev/ab-testing-learning/blob/main/lessons/00_what_is_ab_testing.ipynb) ← start Lesson 0 in your browser, with nothing to install.

## What is an A/B test?

A shop wonders whether a new checkout page sells more. Instead of guessing, it shows the old page to a random half of visitors and the new page to the other half, at the same time. Because chance decides who sees what, the two groups are alike in every way except the page, so a difference in sales that is too big to be luck can be credited to the page.

That is an A/B test. Nearly every product you use online runs them, and they're a common topic in data analyst and data scientist interviews.

## Who this is for

- **No statistics background needed.** Every idea is explained in plain English first, with a worked example, before you write any code.
- **Basic Python helps** (variables, lists, calling a function). Lessons 0 and 1 need almost none. Later lessons use pandas, and every exercise has a click-to-reveal hint.
- **Time:** about 4 to 5 hours in total, in short lessons you can do one at a time.

## What you'll be able to do

- Plan a fair test before collecting any data *(hypotheses, primary and guardrail metrics)*
- Work out how many users a test needs, and for how long *(sample size and statistical power)*
- Spot broken data before it fools you *(duplicates, sample ratio mismatch, A/A tests)*
- Tell a real improvement from random luck, and say how big it is *(two-proportion z-test, p-values, confidence intervals)*
- Analyse money metrics, which are messier than clicks *(Welch's t-test, bootstrap)*
- Avoid the traps that catch experienced teams *(peeking, multiple comparisons, segment digging)*
- Analyse a real experiment end to end and write a decision memo *(Cookie Cats, 90,189 players)*

New words are collected in the [glossary](GLOSSARY.md).

## Lessons

Do them in order. Each lesson has a version to practise on and a completed version with explanations.

| # | Lesson | Time | Practise | Completed |
|---|---|---|---|---|
| 0 | What is an A/B test? (no maths) | 15 min | [notebook](lessons/00_what_is_ab_testing.ipynb) · [Colab](https://colab.research.google.com/github/DhruvShah-Dev/ab-testing-learning/blob/main/lessons/00_what_is_ab_testing.ipynb) | [solution](solutions/00_what_is_ab_testing.ipynb) |
| 1 | Planning a test: hypothesis and metrics | 20 min | [notebook](lessons/01_hypothesis_and_metrics.ipynb) · [Colab](https://colab.research.google.com/github/DhruvShah-Dev/ab-testing-learning/blob/main/lessons/01_hypothesis_and_metrics.ipynb) | [solution](solutions/01_hypothesis_and_metrics.ipynb) |
| 2 | How many users do you need? | 30 min | [notebook](lessons/02_sample_size_and_power.ipynb) · [Colab](https://colab.research.google.com/github/DhruvShah-Dev/ab-testing-learning/blob/main/lessons/02_sample_size_and_power.ipynb) | [solution](solutions/02_sample_size_and_power.ipynb) |
| 3 | Can you trust the data? | 30 min | [notebook](lessons/03_validity_checks.ipynb) · [Colab](https://colab.research.google.com/github/DhruvShah-Dev/ab-testing-learning/blob/main/lessons/03_validity_checks.ipynb) | [solution](solutions/03_validity_checks.ipynb) |
| 4 | Did it work? Conversion rates | 30 min | [notebook](lessons/04_conversion_rate.ipynb) · [Colab](https://colab.research.google.com/github/DhruvShah-Dev/ab-testing-learning/blob/main/lessons/04_conversion_rate.ipynb) | [solution](solutions/04_conversion_rate.ipynb) |
| 5 | Money metrics: revenue per user | 30 min | [notebook](lessons/05_revenue_per_user.ipynb) · [Colab](https://colab.research.google.com/github/DhruvShah-Dev/ab-testing-learning/blob/main/lessons/05_revenue_per_user.ipynb) | [solution](solutions/05_revenue_per_user.ipynb) |
| 6 | How experiments mislead | 40 min | [notebook](lessons/06_pitfalls.ipynb) · [Colab](https://colab.research.google.com/github/DhruvShah-Dev/ab-testing-learning/blob/main/lessons/06_pitfalls.ipynb) | [solution](solutions/06_pitfalls.ipynb) |
| 7 | Capstone: a real mobile game experiment | 60 min | [notebook](lessons/07_capstone_cookie_cats.ipynb) · [Colab](https://colab.research.google.com/github/DhruvShah-Dev/ab-testing-learning/blob/main/lessons/07_capstone_cookie_cats.ipynb) | [solution](solutions/07_capstone_cookie_cats.ipynb) |

**Every lesson follows the same pattern:**
1. **Why this matters:** the real-world mistake the lesson prevents.
2. **Worked example:** the idea on small, simple numbers, ready to run.
3. **Exercises:** replace `None  # TODO` with your answer and run the cell. It prints `PASS`, a hint, or `Not done yet`. Stuck? Each exercise has a **💡 click-for-a-hint** box.
4. **Solution:** compare with the completed notebook *after* you've tried.

## Getting started

### Option A: in your browser (easiest)
Click any **Colab** link above. Google Colab runs the notebook for free; you only need a Google account. Run the first cell and it downloads everything else.

### Option B: on your own computer
You need [Python 3](https://www.python.org/downloads/) (a recent version) and [Git](https://git-scm.com/downloads).

**Windows (PowerShell)**
```powershell
git clone https://github.com/DhruvShah-Dev/ab-testing-learning.git
cd ab-testing-learning
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\jupyter notebook
```

**macOS or Linux (Terminal)**
```bash
git clone https://github.com/DhruvShah-Dev/ab-testing-learning.git
cd ab-testing-learning
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/jupyter notebook
```

The last line opens Jupyter in your browser. Open the `lessons` folder and start with Lesson 0. (Prefer VS Code? Open a notebook and pick the `.venv` interpreter as its kernel.)

### New to Jupyter notebooks?
- A notebook is a page of **cells**. Grey cells hold code; the rest is text.
- Click a code cell and press **Shift+Enter** to run it. The result appears below it.
- Run cells **from top to bottom**. If you get a strange error, choose *Restart and run all* from the menu.
- You can't break anything: to start over, download the notebook again.

## What the course finds

**Why sample size is decided first.** Halving the effect you want to detect needs about four times the users.

![Users needed per group against the minimum detectable effect](images/sample_size.png)

**Why you should never stop early.** Checking an experiment every day and stopping at the first "win" makes a false alarm about 4 times more likely (roughly 1 in 5 tests instead of 1 in 20).

![False positive rate rising with the number of daily looks](images/peeking.png)

**A simulated checkout page.** Conversion rose from 10.0% to 11.6% (p = 0.0006). The new page is clearly better than nothing, but not clearly better than the +1 point the business wanted. "Statistically significant" and "worth shipping" are different questions.

![Conversion lift with its 95% confidence interval against the zero and +1 point lines](images/checkout_result.png)

**A real experiment: Cookie Cats.** The mobile game moved its first gate from level 30 to level 40. 7-day retention fell from 19.02% to 18.20% (p = 0.0016, 90,189 players). **Decision: keep level 30.** Read the [decision memo](reports/cookie_cats_memo.md).

![Difference in 1-day and 7-day retention with 95% confidence intervals](images/cookie_cats_retention.png)

## The data

- **Lessons 0 to 6** use simulated data made by [src/simulate.py](src/simulate.py), so the true effect is known and you can check whether the methods find it. It's included in the repo.
- **Lesson 7** uses real data that you download yourself (about 2 minutes):
  1. Go to [Mobile Games A/B Testing on Kaggle](https://www.kaggle.com/datasets/yufengsui/mobile-games-ab-testing) and sign in (a free account is needed).
  2. Click **Download** and unzip it if needed. You need `cookie_cats.csv`.
  3. On your computer, save it as `data/raw/cookie_cats.csv`. In Colab, Lesson 7 has a cell that uploads it for you.

## Also in this repo

- [GLOSSARY.md](GLOSSARY.md): every term in plain English.
- [CHEATSHEET.md](CHEATSHEET.md): the whole course on one page. Good for review or interview prep.
- [reports/decision_memo_template.md](reports/decision_memo_template.md): a template for writing up any A/B test.

## What to learn next

Once you've finished, these are the natural next topics:
- **Sequential testing:** methods that let you check results early without inflating false positives.
- **CUPED / variance reduction:** using data from before the test to detect smaller effects with the same users.
- **Bayesian A/B testing:** answers in the form "there's a 92% chance B is better".
- **Book:** *Trustworthy Online Controlled Experiments* by Kohavi, Tang and Xu, the standard reference from people who ran experiments at Microsoft, Google and LinkedIn.

## Project layout
```
lessons/    practice notebooks         src/      data generator, answer checks, charts
solutions/  completed notebooks        tests/    automated tests
reports/    decision memos             images/   charts
data/       simulated and raw data
```

Note: `src/checks.py` and `src/simulate.py` contain the answers, so avoid opening them until you've finished.

## Development
```bash
python -m pytest              # run the tests
python -m src.simulate        # regenerate the simulated data
python -m src.make_charts     # redraw the charts
```
