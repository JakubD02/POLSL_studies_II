from datetime import datetime

from tests.cinema_ticket_reservation import Room


def test_check_if_not_seat_exists(room):
    result = room.seat_exists(row=100, seat=100)

    assert result is False


def test_seat_is_free_if_not_exists(screening):
    result = screening.is_seat_free(row=100, seat=100)

    assert result is False


def test_seat_is_zero(screening):
    result = screening.is_seat_free(row=0, seat=0)

    assert result is False

