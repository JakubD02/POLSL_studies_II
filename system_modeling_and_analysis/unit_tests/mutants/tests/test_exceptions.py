from datetime import datetime

import pytest

from tests.cinema_ticket_reservation import (
    InvalidCustomerError,
    InvalidRoomError,
    InvalidScreeningError,
    ReservationNotFoundError,
    Room,
    ScreeningNotFoundError,
)


def test_get_screening_with_invalid_id_raises(cinema, screening):
    with pytest.raises(ScreeningNotFoundError, match="nie istnieje"):
        cinema.get_screening(100)


def test_add_screening_with_empty_title_raises(cinema, room):
    with pytest.raises(InvalidScreeningError, match="Tytul"):
        cinema.add_screening(
            movie_title="",
            room=room,
            start_time=datetime(2026, 12, 1, 18, 0),
            price=20.0,
        )

    assert cinema.list_screenings() == []


def test_add_screening_with_negative_price_raises(cinema, room):
    with pytest.raises(InvalidScreeningError, match="ujemna"):
        cinema.add_screening(
            movie_title="Shrek",
            room=room,
            start_time=datetime(2026, 9, 1, 18, 30),
            price=-5.0,
        )

    assert cinema.list_screenings() == []


def test_add_screening_with_zero_price_raises(cinema, room):
    with pytest.raises(InvalidScreeningError, match="zeru"):
        cinema.add_screening(
            movie_title="Shrek",
            room=room,
            start_time=datetime(2026, 9, 1, 18, 30),
            price=0.0,
        )

    assert cinema.list_screenings() == []


def test_create_room_with_zero_rows_raises():
    with pytest.raises(InvalidRoomError, match="rzadek siedzen"):
        Room(name="Sala 1", rows=0, seats_per_row=5)


def test_create_room_with_zero_seats_per_row_raises():
    with pytest.raises(InvalidRoomError, match="siedzenie w rzedzie"):
        Room(name="Sala 1", rows=5, seats_per_row=0)


def test_create_room_with_negative_rows_raises():
    with pytest.raises(InvalidRoomError, match="rzadek siedzen"):
        Room(name="Sala 1", rows=-5, seats_per_row=5)


def test_create_room_with_negative_seats_per_row_raises():
    with pytest.raises(InvalidRoomError, match="siedzenie w rzedzie"):
        Room(name="Sala 1", rows=5, seats_per_row=-5)


def test_add_screening_with_year_before_1900_raises(cinema, room):
    with pytest.raises(InvalidScreeningError, match="1900"):
        cinema.add_screening(
            movie_title="Shrek",
            room=room,
            start_time=datetime(1899, 9, 1, 18, 30),
            price=25.0,
        )

    assert cinema.list_screenings() == []


def test_add_screening_with_year_after_2050_raises(cinema, room):
    with pytest.raises(InvalidScreeningError, match="2050"):
        cinema.add_screening(
            movie_title="Shrek",
            room=room,
            start_time=datetime(2051, 9, 1, 18, 30),
            price=25.0,
        )

    assert cinema.list_screenings() == []


def test_cancel_same_reservation_twice_raises(cinema, make_reservation):
    cinema.cancel_reservation(make_reservation.reservation_id)

    with pytest.raises(ReservationNotFoundError, match="Rezerwacja"):
        cinema.cancel_reservation(make_reservation.reservation_id)


def test_cancel_nonexistent_reservation_raises(cinema):
    with pytest.raises(ReservationNotFoundError, match="Rezerwacja"):
        cinema.cancel_reservation(100)


def test_make_reservation_with_empty_customer_name_raises(cinema, screening):
    with pytest.raises(InvalidCustomerError, match="rezerwujacego"):
        cinema.make_reservation(
            screening_id=screening.screening_id,
            customer_name="   ",
            seats=[(1, 1), (1, 2)],
        )

    assert screening.is_seat_free(1, 1) is True
    assert screening.is_seat_free(1, 2) is True