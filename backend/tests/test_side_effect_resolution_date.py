from datetime import datetime, timedelta

import pytest

from utils.side_effects_tracker import EffectCategory, SeverityLevel, SideEffectsTracker


def _tracker(onset):
    t = SideEffectsTracker()
    e = t.report_side_effect("p1", "med", "10mg", "nausea", list(EffectCategory)[0],
                             SeverityLevel.MILD, "d", onset)
    return t, e


def test_resolution_before_onset_rejected():
    onset = datetime(2024, 1, 10)
    t, e = _tracker(onset)
    with pytest.raises(ValueError):
        t.resolve_side_effect(e.effect_id, onset - timedelta(days=3))
    assert not e.resolved and e.duration_days is None


def test_resolution_after_onset_sets_duration():
    onset = datetime(2024, 1, 10)
    t, e = _tracker(onset)
    t.resolve_side_effect(e.effect_id, onset + timedelta(days=3))
    assert e.resolved and e.duration_days == 3
