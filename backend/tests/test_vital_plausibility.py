"""validate_vital_signs rejects physically impossible readings instead of alerting on them."""

import pytest

from backend.utils.vital_validation import validate_vital_signs


@pytest.mark.parametrize(
    "kwargs",
    [
        {"blood_pressure_systolic": 80, "blood_pressure_diastolic": 120},  # swapped fields
        {"blood_pressure_systolic": 90, "blood_pressure_diastolic": 90},
        {"oxygen_saturation": 101},
        {"heart_rate": 0},
        {"temperature": -1.0},
    ],
)
def test_impossible_readings_raise(kwargs):
    with pytest.raises(ValueError):
        validate_vital_signs(**kwargs)


def test_plausible_critical_reading_still_alerts():
    result = validate_vital_signs(heart_rate=30, blood_pressure_systolic=120, blood_pressure_diastolic=80)
    assert result.is_critical
