import pytest

from rules import booking_status, can_book


# TC1: last available seat can be booked
LIMIT_CASES = [
    (44, 3, "booked"),
    # TC2: booking closes less than 3 days before the trip
    (10, 2, "closed"),
]

# TC3: no consent just before 48 hours is still held
SPECIAL_CASES = [
    (False, 47, "held"),
    # TC4: no consent after 48 hours is cancelled
    (False, 49, "cancelled"),
]


@pytest.mark.parametrize("booked_seats, days_before_trip, expected", LIMIT_CASES)
def test_limits(booked_seats: int, days_before_trip: int, expected: str) -> None:
    result = can_book(booked_seats, days_before_trip)
    assert result == expected


@pytest.mark.parametrize("has_consent, hours_since_booking, expected", SPECIAL_CASES)
def test_special_rule(has_consent: bool, hours_since_booking: int, expected: str) -> None:
    result = booking_status(has_consent, hours_since_booking)
    assert result == expected
