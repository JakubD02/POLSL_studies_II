
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Set, Tuple
 
 
class SeatAlreadyTakenError(Exception):
    pass
 
 
class SeatDoesNotExistError(Exception):
    pass
 
 
class ScreeningNotFoundError(Exception):
    pass


class InvalidScreeningError(ValueError):
    pass


class InvalidCustomerError(ValueError):
    pass


class InvalidRoomError(ValueError):
    pass


class ReservationNotFoundError(Exception):
    pass


class DuplicateSeatError(ValueError):
    pass


@dataclass
class Room:
    name: str
    rows: int
    seats_per_row: int

    def __post_init__(self) -> None:
        if self.rows < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 rzadek siedzen!")
        if self.seats_per_row < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 siedzenie w rzedzie!")
 
    def seat_exists(self, row: int, seat: int) -> bool:
        return 1 <= row <= self.rows and 1 <= seat <= self.seats_per_row
 
    def all_seats(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(1, self.rows + 1) for s in range(1, self.seats_per_row + 1)]
 
 
@dataclass
class Screening:
    screening_id: int
    movie_title: str
    room: Room
    start_time: datetime
    price: float
    reserved_seats: Set[Tuple[int, int]] = field(default_factory=set)

    def __post_init__(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")
   

    def is_seat_free(self, row: int, seat: int) -> bool:
        return self.room.seat_exists(row, seat) and (row, seat) not in self.reserved_seats
 
    def available_seats(self) -> List[Tuple[int, int]]:
        return [seat for seat in self.room.all_seats() if seat not in self.reserved_seats]
 
    def reserve_seat(self, row: int, seat: int) -> None:
        if not self.room.seat_exists(row, seat):
            raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {self.room.name}.")
        if not self.is_seat_free(row, seat):
            raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
        self.reserved_seats.add((row, seat))
 
    def cancel_seat(self, row: int, seat: int) -> None:
        self.reserved_seats.discard((row, seat))
 
 
@dataclass
class Reservation:
    reservation_id: int
    screening: Screening
    customer_name: str
    seats: List[Tuple[int, int]]

    def __post_init__(self) -> None:
        if not self.customer_name.strip():
            raise InvalidCustomerError(f"Dane rezerwujacego nie moga byc puste")
 
    def total_price(self) -> float:
        return self.screening.price * len(self.seats)
 
 
class CinemaSystem:
         
    def __init__(self) -> None:
        self._screenings: Dict[int, Screening] = {}
        self._reservations: Dict[int, Reservation] = {}
        self._next_screening_id = 1
        self._next_reservation_id = 1
 
    def add_screening(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
        screening = Screening(
            screening_id=self._next_screening_id,
            movie_title=movie_title,
            room=room,
            start_time=start_time,
            price=price,
        )
        self._screenings[screening.screening_id] = screening
        self._next_screening_id += 1
        return screening
 
    def get_screening(self, screening_id: int) -> Screening:
        if screening_id not in self._screenings:
            raise ScreeningNotFoundError(f"Seans o ID {screening_id} nie istnieje.")
        return self._screenings[screening_id]
 
    def list_screenings(self) -> List[Screening]:
        return list(self._screenings.values())
 
    def make_reservation(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("Lista miejsc zawiera duplikaty.")
 
        for row, seat in seats:
            if not screening.room.seat_exists(row, seat):
                raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {screening.room.name}.")
            if not screening.is_seat_free(row, seat):
                raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
 
        reservation = Reservation(
            reservation_id=self._next_reservation_id,
            screening=screening,
            customer_name=customer_name,
            seats=seats,
        )

        for row, seat in seats:
            screening.reserve_seat(row, seat)

        self._reservations[reservation.reservation_id] = reservation
        self._next_reservation_id += 1
        return reservation
 
    def cancel_reservation(self, reservation_id: int) -> None:
        reservation = self._reservations.pop(reservation_id, None)
        if reservation is None:
            raise ReservationNotFoundError(f"Rezerwacja o id {reservation_id} nie istnieje.")
        for row, seat in reservation.seats:
            reservation.screening.cancel_seat(row, seat)
 
 
if __name__ == "__main__":
    cinema = CinemaSystem()
    room1 = Room(name="Sala 1", rows=5, seats_per_row=8)
 
    screening = cinema.add_screening(
        movie_title="Diuna: Część Trzecia",
        room=room1,
        start_time=datetime(2026, 9, 1, 18, 30),
        price=25.0, 
    )
 
    reservation = cinema.make_reservation(
        screening_id=screening.screening_id,
        customer_name="Jan Kowalski",
        seats=[(1, 1), (1, 2)],
    )
 
    print(f"Zarezerwowano bilety dla {reservation.customer_name}")
    print(f"Miejsca: {reservation.seats}")
    print(f"Do zapłaty: {reservation.total_price()} zł")


 