"""Answer checks for the lessons. Reading this file spoils the answers.

Usage in a notebook:  checks.check("2.1", my_answer)
"""
import math
import os
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
SIM = ROOT / "data" / "simulated"
COOKIE_CATS = ROOT / "data" / "raw" / "cookie_cats.csv"


def load(name):
    """Load a simulated dataset, e.g. load("checkout_experiment")."""
    return pd.read_csv(SIM / f"{name}.csv", parse_dates=["date"])


def load_cookie_cats():
    """Return the Cookie Cats data, or None if it has not been downloaded."""
    path = Path(os.environ.get("COOKIE_CATS_PATH", COOKIE_CATS))
    if not path.exists():
        print(f"Cookie Cats data not found. Download it to {COOKIE_CATS} (see README).")
        return None
    return pd.read_csv(path)


def _rates(df, column, groups=("control", "treatment"), by="group"):
    a = df.loc[df[by] == groups[0], column]
    b = df.loc[df[by] == groups[1], column]
    return a, b


def _ztest(a, b):
    """Two-proportion z-test p-value (pooled) and 95% CI of b - a (unpooled)."""
    pa, pb, na, nb = a.mean(), b.mean(), len(a), len(b)
    pooled = (a.sum() + b.sum()) / (na + nb)
    se0 = math.sqrt(pooled * (1 - pooled) * (1 / na + 1 / nb))
    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)
    diff = pb - pa
    return 2 * stats.norm.sf(abs(diff / se0)), (diff - 1.96 * se, diff + 1.96 * se)


def _sample_size(p1, p2, alpha=0.05, power=0.8):
    z = stats.norm.ppf(1 - alpha / 2) + stats.norm.ppf(power)
    return z**2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2


def _srm_p(df):
    counts = df.drop_duplicates("user_id")["group"].value_counts()
    return stats.chisquare(counts.values).pvalue


def _bootstrap_ci():
    rng = np.random.default_rng(0)
    a, b = _rates(load("checkout_experiment"), "revenue")
    diffs = [rng.choice(b.values, len(b)).mean() - rng.choice(a.values, len(a)).mean()
             for _ in range(4000)]
    return tuple(np.percentile(diffs, [2.5, 97.5]))


def _segment_p(device):
    df = load("checkout_experiment")
    return _ztest(*_rates(df[df["device"] == device], "converted"))[0]


def _cookie(column):
    df = load_cookie_cats()
    if df is None:
        return None
    a, b = _rates(df, column, ("gate_30", "gate_40"), by="version")
    return _ztest(a.astype(int), b.astype(int)) + (b.mean() - a.mean(),)


def _cookie_decision():
    result = _cookie("retention_7")
    if result is None:
        return None
    low, high = result[1]
    if high < 0:
        return "keep_gate_30"
    if low > 0:
        return "move_to_gate_40"
    return "inconclusive"


def _main_test():
    return _ztest(*_rates(load("checkout_experiment"), "converted"))


def _exp(column):
    return _rates(load("checkout_experiment"), column)


def _close(expected, abs_tol=0.0005, rel_tol=0.0):
    def compare(answer):
        want = expected()
        if want is None:
            return None
        got = np.asarray(answer, dtype=float)
        want = np.asarray(want, dtype=float)
        return got.shape == want.shape and bool(
            np.all(np.abs(got - want) <= np.maximum(abs_tol, rel_tol * np.abs(want))))
    return compare


def _same(expected):
    def compare(answer):
        want = expected()
        if want is None:
            return None
        if isinstance(answer, str):
            answer = answer.strip().lower()
        return bool(answer == want)
    return compare


# key: (comparison, hint shown when wrong)
CHECKS = {
    "0.1": (_same(lambda: "b"), "Think about what could differ between the groups if people chose, or were chosen, some other way."),
    "0.2": (_same(lambda: "c"), "If luck alone often gives a gap this big, can a gap this big prove anything on its own?"),
    "0.3": (_same(lambda: "b"), "Compare the grey and blue histograms in experiment 3."),
    "0.4": (_same(lambda: "b"), "Were the two groups alike in every way except the homepage?"),
    "1.1": (_same(lambda: "b"), "H0 is the 'nothing changed' statement. It is about the whole population, not the sample."),
    "1.2": (_same(lambda: "c"), "Pick the metric the change is meant to move, measured per randomized unit."),
    "1.3": (_same(lambda: "a"), "A guardrail is something you must not damage while improving the primary metric."),
    "1.4": (_same(lambda: "b"), "One person should always see the same version."),
    "2.1": (_close(lambda: _sample_size(0.10, 0.115), rel_tol=0.03), "Use alpha=0.05, power=0.80, two-sided. The answer is users PER GROUP."),
    "2.2": (_same(lambda: math.ceil(2 * math.ceil(_sample_size(0.10, 0.115)) / 1500)), "Both groups share the daily traffic. Round up to whole days."),
    "2.3": (_same(lambda: 14), "Cover complete weeks so weekdays and weekends are both represented."),
    "2.4": (_close(lambda: _sample_size(0.10, 0.1075), rel_tol=0.03), "Same calculation with half the lift. Notice how much n grows."),
    "3.1": (_same(lambda: int(load("checkout_with_issues")["user_id"].duplicated().sum())), "Count rows whose user_id already appeared."),
    "3.2": (_close(lambda: _srm_p(load("checkout_with_issues")), abs_tol=1e-6, rel_tol=0.01), "Remove duplicates, then chi-square test the group counts against 50/50."),
    "3.3": (_same(lambda: "mobile"), "Compare group counts within each device."),
    "3.4": (_close(lambda: _ztest(*_rates(load("aa_test"), "converted"))[0]), "Two-proportion z-test on 'converted' in the A/A data."),
    "4.1": (_close(lambda: [s.mean() for s in _exp("converted")]), "Give [control_rate, treatment_rate] as fractions."),
    "4.2": (_close(lambda: _main_test()[0]), "Use a two-sided two-proportion z-test with the pooled variance."),
    "4.3": (_close(lambda: _main_test()[1]), "[low, high] of treatment minus control, unpooled standard error, z=1.96."),
    "4.4": (_same(lambda: _main_test()[0] < 0.05), "Compare the p-value with alpha = 0.05. Answer True or False."),
    "4.5": (_same(lambda: bool(_main_test()[1][0] >= 0.01)), "The business needs at least +1 point. Is the WHOLE interval above it?"),
    "5.1": (_close(lambda: [s.mean() for s in _exp("revenue")], abs_tol=0.01), "Mean revenue per user, including users who bought nothing."),
    "5.2": (_close(lambda: stats.ttest_ind(*_exp("revenue"), equal_var=False).pvalue), "Welch's t-test does not assume equal variances."),
    "5.3": (_close(_bootstrap_ci, abs_tol=0.15), "Resample each group with replacement, take the difference in means, repeat, use the 2.5 and 97.5 percentiles."),
    "6.1": (lambda a: 0.15 <= float(a) <= 0.30, "Fraction of A/A experiments that EVER had p < 0.05 across the daily looks."),
    "6.2": (_close(lambda: 1 - 0.95**10), "1 minus the chance that none of 10 independent tests is a false positive."),
    "6.3": (_close(lambda: 0.005, abs_tol=1e-9), "Bonferroni divides alpha by the number of tests."),
    "6.4": (_close(lambda: [_segment_p("desktop"), _segment_p("mobile")]), "[desktop_p, mobile_p] from separate z-tests."),
    "7.1": (_same(lambda: (lambda d: None if d is None else int(d["userid"].duplicated().sum()))(load_cookie_cats())), "Count repeated userid values."),
    "7.2": (_close(lambda: (lambda r: None if r is None else r[2])(_cookie("retention_1"))), "gate_40 retention minus gate_30 retention, 1-day."),
    "7.3": (_close(lambda: (lambda r: None if r is None else r[0])(_cookie("retention_1"))), "Two-proportion z-test on retention_1."),
    "7.4": (_close(lambda: (lambda r: None if r is None else r[1])(_cookie("retention_7"))), "[low, high] of gate_40 minus gate_30, 7-day."),
    "7.5": (_same(_cookie_decision), "Base it on 7-day retention: keep_gate_30, move_to_gate_40 or inconclusive."),
}


def check(key, answer):
    """Print PASS, a hint, or 'not done'. Returns True, False or None."""
    compare, hint = CHECKS[key]
    if answer is None or answer is Ellipsis:
        print(f"[{key}] Not done yet.")
        return None
    try:
        ok = compare(answer)
    except (TypeError, ValueError):
        ok = False
    if ok is None:
        print(f"[{key}] Cannot check without the data file.")
        return None
    print(f"[{key}] PASS" if ok else f"[{key}] Not quite. Hint: {hint}")
    return ok
