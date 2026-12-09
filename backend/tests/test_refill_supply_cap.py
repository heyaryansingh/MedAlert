from datetime import datetime, timedelta

import pytest

from utils.refill_predictor import MedicationSupply, RefillPredictor


def _supply(qty, history_days):
    now = datetime.now()
    return MedicationSupply(
        medication_id="m1", medication_name="X", current_quantity=qty,
        daily_dose=1, days_supply=30,
        last_refill_date=now - timedelta(days=history_days[-1]),
        refill_history=[now - timedelta(days=d) for d in history_days],
        adherence_rate=1.0,
    )


def test_history_cannot_push_refill_past_pills_on_hand():
    # 8 pills left, but a 30-day refill rhythm last filled 5 days ago used to
    # blend to 0.7*8 + 0.3*25 = 13.1 days -> refill 5 days after running out.
    pred = RefillPredictor(buffer_days=0).predict_refill(_supply(8, [65, 35, 5]))
    assert pred.days_until_refill <= 8


def test_consolidated_deliveries_round_up_and_zero_when_nothing_due():
    p = RefillPredictor()
    preds = [p.predict_refill(_supply(0, [65, 35, 5])) for _ in range(5)]
    assert p.calculate_cost_optimization(preds)["recommended_deliveries"] == 2
    empty = p.calculate_cost_optimization([])
    assert empty["recommended_deliveries"] == 0 and empty["potential_savings"] == 0
    with pytest.raises(ValueError):
        p.calculate_cost_optimization(preds, bulk_discount_threshold=0)
