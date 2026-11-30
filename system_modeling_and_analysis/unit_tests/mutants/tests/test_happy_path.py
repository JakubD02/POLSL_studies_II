from datetime import datetime

from tests.conftest import room


def test_check_if_seat_exists(room):
    result = room.seat_exists(row=2, seat=5)

    assert result is True


def test_seat_is_free_return_true(screening):
    result = screening.is_seat_free(row=2, seat=3)

    assert result is True


def test_seat_is_not_free_return_false(screening):
    screening.reserve_seat(row=2, seat=3)
    result = screening.is_seat_free(row=2, seat=3)

    assert result is False


def test_available_seat(screening):
    screening.reserve_seat(row=2, seat=3)
    available_seats = screening.available_seats()

    assert (2, 3) not in available_seats
    assert len(available_seats) == 3 * 8 - 1


def test_cancel_seat(screening):
    screening.reserve_seat(row=2, seat=3)
    screening.cancel_seat(row=2, seat=3)
    available_seats = screening.available_seats()

    assert (2, 3) in available_seats


def test_calculate_price(make_reservation):
    assert make_reservation.total_price() == 60 


def test_check_get_screening(cinema, screening):
    result = cinema.get_screening(screening.screening_id)

    assert result is screening


def test_check_list_screenings(cinema, room, screening):
    second = cinema.add_screening(
        movie_title="Second movie",
        room=room,
        start_time=datetime(2026, 12, 1, 21, 0),
        price=25.0,
    )
    result = cinema.list_screenings()

    assert result == [screening, second]


def test_check_cancel_reservation(make_reservation, screening, cinema):
    cinema.cancel_reservation(make_reservation.reservation_id)

    for row, seat in make_reservation.seats:
        assert screening.is_seat_free(row, seat) is True
    assert len(screening.available_seats()) == 3 * 8