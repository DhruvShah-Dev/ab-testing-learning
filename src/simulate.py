"""Generate the checkout-page experiment data with a known true effect.

Run from the project root:  python -m src.simulate
Spoiler: the true conversion rates are written below. Finish lessons 1-4 first.
"""
from pathlib import Path

import numpy as np
import pandas as pd

OUT_DIR = Path(__file__).resolve().parents[1] / "data" / "simulated"

CONTROL_RATE = 0.100
TREATMENT_RATE = 0.115


def simulate_checkout(n_users=20_000, control_rate=CONTROL_RATE,
                      treatment_rate=TREATMENT_RATE, days=14, seed=42):
    """One row per user: random 50/50 assignment, conversion and revenue."""
    rng = np.random.default_rng(seed)
    group = rng.choice(["control", "treatment"], size=n_users)
    device = rng.choice(["mobile", "desktop"], size=n_users, p=[0.6, 0.4])
    rate = np.where(group == "treatment", treatment_rate, control_rate)
    converted = (rng.random(n_users) < rate).astype(int)
    # Order values are right-skewed, like real revenue.
    order_value = rng.lognormal(mean=3.7, sigma=0.8, size=n_users).round(2)
    day = rng.integers(0, days, size=n_users)
    return pd.DataFrame({
        "user_id": np.arange(1, n_users + 1),
        "date": pd.Timestamp("2026-03-02") + pd.to_timedelta(day, unit="D"),
        "group": group,
        "device": device,
        "converted": converted,
        "revenue": converted * order_value,
    })


def add_data_issues(df, seed=7):
    """Break a clean experiment: lose some treatment users and duplicate rows."""
    rng = np.random.default_rng(seed)
    lost = (df["group"] == "treatment") & (df["device"] == "mobile") & (rng.random(len(df)) < 0.12)
    kept = df[~lost]
    duplicates = kept.sample(n=150, random_state=seed)
    return pd.concat([kept, duplicates]).sort_values("user_id").reset_index(drop=True)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    clean = simulate_checkout()
    clean.to_csv(OUT_DIR / "checkout_experiment.csv", index=False)
    add_data_issues(simulate_checkout(seed=11)).to_csv(OUT_DIR / "checkout_with_issues.csv", index=False)
    simulate_checkout(treatment_rate=CONTROL_RATE, seed=3).to_csv(OUT_DIR / "aa_test.csv", index=False)
    print(f"Wrote 3 files to {OUT_DIR}")


if __name__ == "__main__":
    main()
