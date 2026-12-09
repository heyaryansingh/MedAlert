import pytest

from utils.emergency_contact import EmergencyContactManager


def test_plus_signs_do_not_count_as_digits():
    with pytest.raises(ValueError):
        EmergencyContactManager().add_contact("X", "++++++++++")


def test_international_number_accepted():
    EmergencyContactManager().add_contact("X", "+1 555 010 0001")
