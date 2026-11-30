"""Non-finite doses must raise instead of hanging (inf) or returning an empty schedule (NaN)."""

import math

import pytest

from utils.taper_schedule import (
    estimate_taper_duration,
    generate_custom_taper,
    generate_linear_taper,
    generate_percentage_taper,
)

BAD = [math.inf, math.nan]


@pytest.mark.parametrize("bad", BAD)
def test_nonfinite_doses_rejected(bad):
    with pytest.raises(ValueError):
        generate_linear_taper(starting_dose_mg=bad)
    with pytest.raises(ValueError):
        generate_linear_taper(starting_dose_mg=40.0, step_reduction_mg=bad)
    with pytest.raises(ValueError):
        generate_percentage_taper(starting_dose_mg=bad)
    with pytest.raises(ValueError):
        generate_custom_taper("prednisone", [(bad, 7), (0.0, 7)])
    with pytest.raises(ValueError):
        estimate_taper_duration(bad, 0.0, 10.0, 7)


def test_finite_schedules_still_work():
    s = generate_linear_taper(starting_dose_mg=20.0, step_reduction_mg=5.0)
    assert [st.dose_mg for st in s.steps] == [20.0, 15.0, 10.0, 5.0, 0.0]
    assert estimate_taper_duration(10.0, 0.0, 50.0, 7) > 0
