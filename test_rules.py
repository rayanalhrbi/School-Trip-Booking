import pytest

from rules import booking_status, can_book


LIMIT_CASES = [
    (44, 3, "booked"),       # TC1: last seat
    (45, 3, "waiting_list"), # TC2: full bus
]

SPECIAL_CASES = [
    (False, 47, "held"),      # TC3: before 48 hours
    (False, 48, "cancelled"), # TC4: exactly 48 hours
]


@pytest.mark.parametrize("booked_seats, days_before_trip, expected", LIMIT_CASES)
def test_limits(booked_seats: int, days_before_trip: int, expected: str) -> None:
    result = can_book(booked_seats, days_before_trip)
    assert result == expected


@pytest.mark.parametrize("has_consent, hours_since_booking, expected", SPECIAL_CASES)
def test_special_rule(has_consent: bool, hours_since_booking: int, expected: str) -> None:
    result = booking_status(has_consent, hours_since_booking)
    assert result == expected
