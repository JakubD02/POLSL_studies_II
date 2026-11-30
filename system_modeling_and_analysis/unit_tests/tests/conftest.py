from datetime import datetime

from tests.cinema_ticket_reservation import CinemaSystem, Room
import pytest

@pytest.fixture
def room():
    return Room(name="Room 1", rows=3, seats_per_row=8)


@pytest.fixture
def cinema():
    return CinemaSystem()


@pytest.fixture
def screening(cinema, room):
    return cinema.add_screening(
        movie_title="Test movie",
        room=room,
        start_time=datetime(2026, 12, 1, 18, 0),
        price=20.0,
    )


@pytest.fixture
def make_reservation(cinema, screening):
    return cinema.make_reservation(
        screening_id=screening.screening_id,
        customer_name="Jan Kowalski",
        seats=[(1, 1), (1, 2), (1, 3)],
    )