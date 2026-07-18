import importlib.util
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "ablation.py"
SPEC = importlib.util.spec_from_file_location("bee_ablation", SCRIPT)
ABLATION = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(ABLATION)


def test_specific_test_rate_is_a_bounded_fraction_of_returned_wounds():
    output = {
        "wounds": [
            {"wound_type": "scope_gap", "reality_test": "Run this exact test with a declared threshold across three unseen repositories and record every failure."},
            {"wound_type": "measurement_gap", "reality_test": "Record every failure and compare the result against the declared threshold before making any disposition."},
        ]
    }

    scored = ABLATION.score(output, {"scope_gap"})

    assert scored["specific_test_rate"] == 1.0
    assert 0.0 <= scored["specific_test_rate"] <= 1.0
