from datetime import datetime

import pytest

from tests.cinema_ticket_reservation import DuplicateSeatError, InvalidScreeningError


@pytest.mark.parametrize("seats", [
    [(1, 1), (1, 1)],
    [(1, 1), (1, 2), (1, 1)],
    [(2, 3), (2, 3), (2, 3)],
])
def test_make_reservation_with_duplicate_seats_raises(cinema, screening, seats):
    with pytest.raises(DuplicateSeatError):
        cinema.make_reservation(
            screening_id=screening.screening_id,
            customer_name="Jan Kowalski",
            seats=seats,
        )

    assert len(screening.available_seats()) == 3 * 8


@pytest.mark.parametrize(
    "title",
    ["", " ", "     ", "\t", "\n", " \t\n "],
    ids=["empty", "one_space", "many_spaces", "tab", "newline", "mixed_whitespace"],
)
def test_add_screening_with_blank_title_raises(cinema, room, title):
    with pytest.raises(InvalidScreeningError, match="pusty"):
        cinema.add_screening(
            movie_title=title,
            room=room,
            start_time=datetime(2026, 12, 1, 18, 0),
            price=20.0,
        )

    assert cinema.list_screenings() == []