import numpy as np
import pandas as pd
import pytest

from src import checks, simulate


def test_simulation_is_reproducible():
    pd.testing.assert_frame_equal(simulate.simulate_checkout(seed=1), simulate.simulate_checkout(seed=1))


def test_committed_data_matches_generator():
    expected = simulate.simulate_checkout()
    saved = checks.load("checkout_experiment")
    assert len(saved) == len(expected)
    np.testing.assert_allclose(saved["revenue"], expected["revenue"])


def test_rates_are_near_truth():
    rates = simulate.simulate_checkout(n_users=400_000).groupby("group")["converted"].mean()
    assert rates["control"] == pytest.approx(simulate.CONTROL_RATE, abs=0.003)
    assert rates["treatment"] == pytest.approx(simulate.TREATMENT_RATE, abs=0.003)


def test_lesson_data_teaches_what_it_claims():
    assert checks._main_test()[0] < 0.05
    assert checks._srm_p(checks.load("checkout_with_issues")) < 0.001
    assert checks._srm_p(checks.load("checkout_experiment")) > 0.001
    assert checks._ztest(*checks._rates(checks.load("aa_test"), "converted"))[0] > 0.05


def test_check_reports_pass_fail_and_not_done():
    assert checks.check("1.1", "B") is True
    assert checks.check("1.1", "a") is False
    assert checks.check("1.1", None) is None
    assert checks.check("4.1", "nonsense") is False


def test_every_exercise_has_a_check():
    import json
    import re
    from pathlib import Path

    for path in Path(checks.ROOT, "lessons").glob("*.ipynb"):
        source = "".join("".join(c["source"]) for c in json.loads(path.read_text(encoding="utf-8"))["cells"])
        for key in re.findall(r'checks\.check\("([\d.]+)"', source):
            assert key in checks.CHECKS, f"{path.name} uses missing check {key}"


def test_missing_cookie_cats_is_not_an_error(monkeypatch, tmp_path):
    monkeypatch.setenv("COOKIE_CATS_PATH", str(tmp_path / "missing.csv"))
    assert checks.load_cookie_cats() is None
    assert checks.check("7.2", 0.1) is None
