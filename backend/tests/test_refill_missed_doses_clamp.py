from datetime import datetime, timedelta

from utils.refill_predictor import MedicationSupply, RefillPredictor


def test_missed_doses_ignores_surplus_supply():
    supply = MedicationSupply(
        medication_id="m1", medication_name="X", current_quantity=100,
        daily_dose=1, days_supply=30,
        last_refill_date=datetime.now() - timedelta(days=5),
        refill_history=[], adherence_rate=0.5,
    )
    issue = RefillPredictor().detect_adherence_issues(supply)
    assert issue["missed_doses_estimate"] == 5
