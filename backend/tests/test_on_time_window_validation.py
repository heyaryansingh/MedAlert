"""Tests that calculate_adherence_rate rejects a negative on-time window."""

from datetime import datetime

import pytest

from backend.utils.medication_scheduler import (
    MealTiming,
    ScheduledDose,
    calculate_adherence_rate,
)


def test_negative_on_time_window_raises():
    t = datetime(2026, 1, 1, 8, 0)
    dose = ScheduledDose("Aspirin", t, "100mg", MealTiming.NO_RESTRICTION, taken=True, taken_at=t)
    with pytest.raises(ValueError):
        calculate_adherence_rate([dose], on_time_window_minutes=-5, current_time=t)
