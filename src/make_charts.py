"""Draw the charts used in the README.  Run from the project root:  python -m src.make_charts"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from src import checks

OUT = checks.ROOT / "images"
BLUE, MUTED, GRID = "#2a78d6", "#8a8a85", "#e6e6e3"


def _axes(title, height=4):
    fig, ax = plt.subplots(figsize=(8, height))
    ax.set_title(title, loc="left", pad=12)
    ax.spines[["top", "right"]].set_visible(False)
    return fig, ax


def _save(fig, name):
    fig.savefig(OUT / name, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def sample_size():
    effects = np.linspace(0.005, 0.03, 200)
    fig, ax = _axes("Smaller effects need far more users (baseline 10%)")
    ax.plot(effects * 100, [checks._sample_size(0.10, 0.10 + e) for e in effects], color=BLUE, lw=2)
    for effect in (0.0075, 0.015):
        n = checks._sample_size(0.10, 0.10 + effect)
        ax.plot(effect * 100, n, "o", color=BLUE, ms=8)
        ax.annotate(f"+{effect * 100:g} points: {n:,.0f} per group", (effect * 100, n),
                    xytext=(8, 6), textcoords="offset points")
    ax.set_xlabel("Minimum detectable effect (percentage points)")
    ax.set_ylabel("Users per group")
    ax.yaxis.set_major_formatter("{x:,.0f}")
    ax.grid(axis="y", color=GRID)
    _save(fig, "sample_size.png")


def peeking(looks=14, n_exp=20_000, per_day=700):
    rng = np.random.default_rng(5)
    a, b = (rng.binomial(per_day, 0.10, (n_exp, looks)).cumsum(axis=1) for _ in range(2))
    n = per_day * np.arange(1, looks + 1)
    pooled = (a + b) / (2 * n)
    z = (b - a) / n / np.sqrt(pooled * (1 - pooled) * 2 / n)
    rate = np.logical_or.accumulate(np.abs(z) > 1.96, axis=1).mean(axis=0) * 100
    fig, ax = _axes("Peeking: chance of a false 'winner' when nothing changed")
    days = np.arange(1, looks + 1)
    ax.plot(days, rate, "o-", color=BLUE, lw=2, ms=6)
    ax.axhline(5, color=MUTED, ls="--", lw=1)
    ax.text(looks, 6, "the 5% you intended", ha="right", color="#52514e")
    ax.annotate(f"{rate[-1]:.0f}%", (looks, rate[-1]), xytext=(0, 9), textcoords="offset points", ha="center")
    ax.set_xlabel("Days checked so far (stop at the first p < 0.05)")
    ax.set_ylabel("False positive rate (%)")
    ax.set_ylim(0, rate[-1] + 5)
    ax.set_xticks(days)
    ax.grid(axis="y", color=GRID)
    _save(fig, "peeking.png")


def _intervals(rows, title, xlabel, name, lines):
    fig, ax = _axes(title, height=1.4 + 0.7 * len(rows))
    for y, (label, diff, low, high) in enumerate(reversed(rows)):
        ax.plot([low, high], [y, y], color=BLUE, lw=2)
        ax.plot(diff, y, "o", color=BLUE, ms=9)
        ax.annotate(f"{diff:+.2f}  ({low:+.2f} to {high:+.2f})", (diff, y),
                    xytext=(0, 9), textcoords="offset points", ha="center")
    for x, text in lines:
        ax.axvline(x, color=MUTED, ls="--", lw=1)
        ax.text(x, len(rows) - 0.35, f" {text}", color="#52514e")
    ax.set_yticks(range(len(rows)), [r[0] for r in reversed(rows)])
    ax.set_ylim(-0.5, len(rows) - 0.1)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel(xlabel)
    _save(fig, name)


def checkout_result():
    a, b = checks._exp("converted")
    low, high = checks._ztest(a, b)[1]
    _intervals([("Conversion", (b.mean() - a.mean()) * 100, low * 100, high * 100)],
               "New checkout page: conversion lift (simulated data)",
               "Treatment minus control, percentage points (95% CI)",
               "checkout_result.png", [(0, "no effect"), (1, "worth shipping")])


def cookie_cats_result():
    if checks.load_cookie_cats() is None:
        return
    rows = []
    for label, column in (("1-day retention", "retention_1"), ("7-day retention", "retention_7")):
        _, (low, high), diff = checks._cookie(column)
        rows.append((label, diff * 100, low * 100, high * 100))
    _intervals(rows, "Cookie Cats: moving the gate from level 30 to 40",
               "gate_40 minus gate_30, percentage points (95% CI)",
               "cookie_cats_retention.png", [(0, "no effect")])


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for chart in (sample_size, peeking, checkout_result, cookie_cats_result):
        chart()
    print(f"Charts written to {OUT}")
