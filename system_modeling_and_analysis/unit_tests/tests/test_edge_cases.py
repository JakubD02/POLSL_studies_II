

from datetime import datetime

import pytest

from tests.cinema_ticket_reservation import InvalidScreeningError, Room


def test_create_room_with_one_row_and_seats():
    room = Room(name="Sala 2", rows=1, seats_per_row=1)

    assert room.all_seats() == [(1, 1)]

def test_first_and_last_seat_exist(room):
    assert room.seat_exists(1, 1) is True
    assert room.seat_exists(3, 8) is True


def test_screening_in_1900(cinema, room):
    cinema.add_screening(
        movie_title="Diuna: Część Trzecia",
        room=room,
        start_time=datetime(1900, 1, 1),
        price=25.0, 
    )


def test_screening_before_1900(cinema, room):
    with pytest.raises(InvalidScreeningError, match="1900"):
        cinema.add_screening(
            movie_title="Shrek",
            room=room,
            start_time=datetime(1899, 12, 31, 23, 59),
            price=25.0,
        )


def test_screening_before_2050(cinema, room):
    screening = cinema.add_screening(
        movie_title="Shrek",
        room=room,
        start_time=datetime(2049, 12, 31, 23, 59),
        price=25.0,
    )

    assert cinema.list_screenings() == [screening]


def test_screening_after_2050(cinema, room):
    with pytest.raises(InvalidScreeningError, match="2050"):
        cinema.add_screening(
            movie_title="Shrek",
            room=room,
            start_time=datetime(2050, 1, 1, 0, 0),
            price=25.0,
        )

def test_smallest_positive_price(cinema, room):
    screening = cinema.add_screening(
        movie_title="Shrek",
        room=room,
        start_time=datetime(2026, 12, 1, 18, 0),
        price=0.01,
    )

    assert screening.price == 0.01

def test_reserving_all_seats(cinema, screening, room):
    cinema.make_reservation(
        screening_id=screening.screening_id,
        customer_name="Jan Kowalski",
        seats=room.all_seats(),
    )

    assert screening.available_seats() == []