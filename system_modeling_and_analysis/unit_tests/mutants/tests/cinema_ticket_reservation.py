
from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Set, Tuple


from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict
 
 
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
mutants_xǁRoomǁ__post_init____mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁRoomǁseat_exists__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁRoomǁall_seats__mutmut: MutantDict = {}  # type: ignore # mutmut generated


@dataclass
class Room:
    name: str
    rows: int
    seats_per_row: int

    @_mutmut_mutated(mutants_xǁRoomǁ__post_init____mutmut)
    def __post_init__(self) -> None:
        if self.rows < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 rzadek siedzen!")
        if self.seats_per_row < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 siedzenie w rzedzie!")

    def xǁRoomǁ__post_init____mutmut_orig(self) -> None:
        if self.rows < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 rzadek siedzen!")
        if self.seats_per_row < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 siedzenie w rzedzie!")

    def xǁRoomǁ__post_init____mutmut_1(self) -> None:
        if self.rows <= 1:
            raise InvalidRoomError("Musi byc co najmniej 1 rzadek siedzen!")
        if self.seats_per_row < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 siedzenie w rzedzie!")

    def xǁRoomǁ__post_init____mutmut_2(self) -> None:
        if self.rows < 2:
            raise InvalidRoomError("Musi byc co najmniej 1 rzadek siedzen!")
        if self.seats_per_row < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 siedzenie w rzedzie!")

    def xǁRoomǁ__post_init____mutmut_3(self) -> None:
        if self.rows < 1:
            raise InvalidRoomError(None)
        if self.seats_per_row < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 siedzenie w rzedzie!")

    def xǁRoomǁ__post_init____mutmut_4(self) -> None:
        if self.rows < 1:
            raise InvalidRoomError("XXMusi byc co najmniej 1 rzadek siedzen!XX")
        if self.seats_per_row < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 siedzenie w rzedzie!")

    def xǁRoomǁ__post_init____mutmut_5(self) -> None:
        if self.rows < 1:
            raise InvalidRoomError("musi byc co najmniej 1 rzadek siedzen!")
        if self.seats_per_row < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 siedzenie w rzedzie!")

    def xǁRoomǁ__post_init____mutmut_6(self) -> None:
        if self.rows < 1:
            raise InvalidRoomError("MUSI BYC CO NAJMNIEJ 1 RZADEK SIEDZEN!")
        if self.seats_per_row < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 siedzenie w rzedzie!")

    def xǁRoomǁ__post_init____mutmut_7(self) -> None:
        if self.rows < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 rzadek siedzen!")
        if self.seats_per_row <= 1:
            raise InvalidRoomError("Musi byc co najmniej 1 siedzenie w rzedzie!")

    def xǁRoomǁ__post_init____mutmut_8(self) -> None:
        if self.rows < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 rzadek siedzen!")
        if self.seats_per_row < 2:
            raise InvalidRoomError("Musi byc co najmniej 1 siedzenie w rzedzie!")

    def xǁRoomǁ__post_init____mutmut_9(self) -> None:
        if self.rows < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 rzadek siedzen!")
        if self.seats_per_row < 1:
            raise InvalidRoomError(None)

    def xǁRoomǁ__post_init____mutmut_10(self) -> None:
        if self.rows < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 rzadek siedzen!")
        if self.seats_per_row < 1:
            raise InvalidRoomError("XXMusi byc co najmniej 1 siedzenie w rzedzie!XX")

    def xǁRoomǁ__post_init____mutmut_11(self) -> None:
        if self.rows < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 rzadek siedzen!")
        if self.seats_per_row < 1:
            raise InvalidRoomError("musi byc co najmniej 1 siedzenie w rzedzie!")

    def xǁRoomǁ__post_init____mutmut_12(self) -> None:
        if self.rows < 1:
            raise InvalidRoomError("Musi byc co najmniej 1 rzadek siedzen!")
        if self.seats_per_row < 1:
            raise InvalidRoomError("MUSI BYC CO NAJMNIEJ 1 SIEDZENIE W RZEDZIE!")
 
    @_mutmut_mutated(mutants_xǁRoomǁseat_exists__mutmut)
    def seat_exists(self, row: int, seat: int) -> bool:
        return 1 <= row <= self.rows and 1 <= seat <= self.seats_per_row
 
    def xǁRoomǁseat_exists__mutmut_orig(self, row: int, seat: int) -> bool:
        return 1 <= row <= self.rows and 1 <= seat <= self.seats_per_row
 
    def xǁRoomǁseat_exists__mutmut_1(self, row: int, seat: int) -> bool:
        return 1 <= row <= self.rows or 1 <= seat <= self.seats_per_row
 
    def xǁRoomǁseat_exists__mutmut_2(self, row: int, seat: int) -> bool:
        return 2 <= row <= self.rows and 1 <= seat <= self.seats_per_row
 
    def xǁRoomǁseat_exists__mutmut_3(self, row: int, seat: int) -> bool:
        return 1 < row <= self.rows and 1 <= seat <= self.seats_per_row
 
    def xǁRoomǁseat_exists__mutmut_4(self, row: int, seat: int) -> bool:
        return 1 <= row < self.rows and 1 <= seat <= self.seats_per_row
 
    def xǁRoomǁseat_exists__mutmut_5(self, row: int, seat: int) -> bool:
        return 1 <= row <= self.rows and 2 <= seat <= self.seats_per_row
 
    def xǁRoomǁseat_exists__mutmut_6(self, row: int, seat: int) -> bool:
        return 1 <= row <= self.rows and 1 < seat <= self.seats_per_row
 
    def xǁRoomǁseat_exists__mutmut_7(self, row: int, seat: int) -> bool:
        return 1 <= row <= self.rows and 1 <= seat < self.seats_per_row
 
    @_mutmut_mutated(mutants_xǁRoomǁall_seats__mutmut)
    def all_seats(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(1, self.rows + 1) for s in range(1, self.seats_per_row + 1)]
 
    def xǁRoomǁall_seats__mutmut_orig(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(1, self.rows + 1) for s in range(1, self.seats_per_row + 1)]
 
    def xǁRoomǁall_seats__mutmut_1(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(None, self.rows + 1) for s in range(1, self.seats_per_row + 1)]
 
    def xǁRoomǁall_seats__mutmut_2(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(1, None) for s in range(1, self.seats_per_row + 1)]
 
    def xǁRoomǁall_seats__mutmut_3(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(self.rows + 1) for s in range(1, self.seats_per_row + 1)]
 
    def xǁRoomǁall_seats__mutmut_4(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(1, ) for s in range(1, self.seats_per_row + 1)]
 
    def xǁRoomǁall_seats__mutmut_5(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(2, self.rows + 1) for s in range(1, self.seats_per_row + 1)]
 
    def xǁRoomǁall_seats__mutmut_6(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(1, self.rows - 1) for s in range(1, self.seats_per_row + 1)]
 
    def xǁRoomǁall_seats__mutmut_7(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(1, self.rows + 2) for s in range(1, self.seats_per_row + 1)]
 
    def xǁRoomǁall_seats__mutmut_8(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(1, self.rows + 1) for s in range(None, self.seats_per_row + 1)]
 
    def xǁRoomǁall_seats__mutmut_9(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(1, self.rows + 1) for s in range(1, None)]
 
    def xǁRoomǁall_seats__mutmut_10(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(1, self.rows + 1) for s in range(self.seats_per_row + 1)]
 
    def xǁRoomǁall_seats__mutmut_11(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(1, self.rows + 1) for s in range(1, )]
 
    def xǁRoomǁall_seats__mutmut_12(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(1, self.rows + 1) for s in range(2, self.seats_per_row + 1)]
 
    def xǁRoomǁall_seats__mutmut_13(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(1, self.rows + 1) for s in range(1, self.seats_per_row - 1)]
 
    def xǁRoomǁall_seats__mutmut_14(self) -> List[Tuple[int, int]]:
        return [(r, s) for r in range(1, self.rows + 1) for s in range(1, self.seats_per_row + 2)]

mutants_xǁRoomǁ__post_init____mutmut['_mutmut_orig'] = Room.xǁRoomǁ__post_init____mutmut_orig # type: ignore # mutmut generated
mutants_xǁRoomǁ__post_init____mutmut['xǁRoomǁ__post_init____mutmut_1'] = Room.xǁRoomǁ__post_init____mutmut_1 # type: ignore # mutmut generated
mutants_xǁRoomǁ__post_init____mutmut['xǁRoomǁ__post_init____mutmut_2'] = Room.xǁRoomǁ__post_init____mutmut_2 # type: ignore # mutmut generated
mutants_xǁRoomǁ__post_init____mutmut['xǁRoomǁ__post_init____mutmut_3'] = Room.xǁRoomǁ__post_init____mutmut_3 # type: ignore # mutmut generated
mutants_xǁRoomǁ__post_init____mutmut['xǁRoomǁ__post_init____mutmut_4'] = Room.xǁRoomǁ__post_init____mutmut_4 # type: ignore # mutmut generated
mutants_xǁRoomǁ__post_init____mutmut['xǁRoomǁ__post_init____mutmut_5'] = Room.xǁRoomǁ__post_init____mutmut_5 # type: ignore # mutmut generated
mutants_xǁRoomǁ__post_init____mutmut['xǁRoomǁ__post_init____mutmut_6'] = Room.xǁRoomǁ__post_init____mutmut_6 # type: ignore # mutmut generated
mutants_xǁRoomǁ__post_init____mutmut['xǁRoomǁ__post_init____mutmut_7'] = Room.xǁRoomǁ__post_init____mutmut_7 # type: ignore # mutmut generated
mutants_xǁRoomǁ__post_init____mutmut['xǁRoomǁ__post_init____mutmut_8'] = Room.xǁRoomǁ__post_init____mutmut_8 # type: ignore # mutmut generated
mutants_xǁRoomǁ__post_init____mutmut['xǁRoomǁ__post_init____mutmut_9'] = Room.xǁRoomǁ__post_init____mutmut_9 # type: ignore # mutmut generated
mutants_xǁRoomǁ__post_init____mutmut['xǁRoomǁ__post_init____mutmut_10'] = Room.xǁRoomǁ__post_init____mutmut_10 # type: ignore # mutmut generated
mutants_xǁRoomǁ__post_init____mutmut['xǁRoomǁ__post_init____mutmut_11'] = Room.xǁRoomǁ__post_init____mutmut_11 # type: ignore # mutmut generated
mutants_xǁRoomǁ__post_init____mutmut['xǁRoomǁ__post_init____mutmut_12'] = Room.xǁRoomǁ__post_init____mutmut_12 # type: ignore # mutmut generated

mutants_xǁRoomǁseat_exists__mutmut['_mutmut_orig'] = Room.xǁRoomǁseat_exists__mutmut_orig # type: ignore # mutmut generated
mutants_xǁRoomǁseat_exists__mutmut['xǁRoomǁseat_exists__mutmut_1'] = Room.xǁRoomǁseat_exists__mutmut_1 # type: ignore # mutmut generated
mutants_xǁRoomǁseat_exists__mutmut['xǁRoomǁseat_exists__mutmut_2'] = Room.xǁRoomǁseat_exists__mutmut_2 # type: ignore # mutmut generated
mutants_xǁRoomǁseat_exists__mutmut['xǁRoomǁseat_exists__mutmut_3'] = Room.xǁRoomǁseat_exists__mutmut_3 # type: ignore # mutmut generated
mutants_xǁRoomǁseat_exists__mutmut['xǁRoomǁseat_exists__mutmut_4'] = Room.xǁRoomǁseat_exists__mutmut_4 # type: ignore # mutmut generated
mutants_xǁRoomǁseat_exists__mutmut['xǁRoomǁseat_exists__mutmut_5'] = Room.xǁRoomǁseat_exists__mutmut_5 # type: ignore # mutmut generated
mutants_xǁRoomǁseat_exists__mutmut['xǁRoomǁseat_exists__mutmut_6'] = Room.xǁRoomǁseat_exists__mutmut_6 # type: ignore # mutmut generated
mutants_xǁRoomǁseat_exists__mutmut['xǁRoomǁseat_exists__mutmut_7'] = Room.xǁRoomǁseat_exists__mutmut_7 # type: ignore # mutmut generated

mutants_xǁRoomǁall_seats__mutmut['_mutmut_orig'] = Room.xǁRoomǁall_seats__mutmut_orig # type: ignore # mutmut generated
mutants_xǁRoomǁall_seats__mutmut['xǁRoomǁall_seats__mutmut_1'] = Room.xǁRoomǁall_seats__mutmut_1 # type: ignore # mutmut generated
mutants_xǁRoomǁall_seats__mutmut['xǁRoomǁall_seats__mutmut_2'] = Room.xǁRoomǁall_seats__mutmut_2 # type: ignore # mutmut generated
mutants_xǁRoomǁall_seats__mutmut['xǁRoomǁall_seats__mutmut_3'] = Room.xǁRoomǁall_seats__mutmut_3 # type: ignore # mutmut generated
mutants_xǁRoomǁall_seats__mutmut['xǁRoomǁall_seats__mutmut_4'] = Room.xǁRoomǁall_seats__mutmut_4 # type: ignore # mutmut generated
mutants_xǁRoomǁall_seats__mutmut['xǁRoomǁall_seats__mutmut_5'] = Room.xǁRoomǁall_seats__mutmut_5 # type: ignore # mutmut generated
mutants_xǁRoomǁall_seats__mutmut['xǁRoomǁall_seats__mutmut_6'] = Room.xǁRoomǁall_seats__mutmut_6 # type: ignore # mutmut generated
mutants_xǁRoomǁall_seats__mutmut['xǁRoomǁall_seats__mutmut_7'] = Room.xǁRoomǁall_seats__mutmut_7 # type: ignore # mutmut generated
mutants_xǁRoomǁall_seats__mutmut['xǁRoomǁall_seats__mutmut_8'] = Room.xǁRoomǁall_seats__mutmut_8 # type: ignore # mutmut generated
mutants_xǁRoomǁall_seats__mutmut['xǁRoomǁall_seats__mutmut_9'] = Room.xǁRoomǁall_seats__mutmut_9 # type: ignore # mutmut generated
mutants_xǁRoomǁall_seats__mutmut['xǁRoomǁall_seats__mutmut_10'] = Room.xǁRoomǁall_seats__mutmut_10 # type: ignore # mutmut generated
mutants_xǁRoomǁall_seats__mutmut['xǁRoomǁall_seats__mutmut_11'] = Room.xǁRoomǁall_seats__mutmut_11 # type: ignore # mutmut generated
mutants_xǁRoomǁall_seats__mutmut['xǁRoomǁall_seats__mutmut_12'] = Room.xǁRoomǁall_seats__mutmut_12 # type: ignore # mutmut generated
mutants_xǁRoomǁall_seats__mutmut['xǁRoomǁall_seats__mutmut_13'] = Room.xǁRoomǁall_seats__mutmut_13 # type: ignore # mutmut generated
mutants_xǁRoomǁall_seats__mutmut['xǁRoomǁall_seats__mutmut_14'] = Room.xǁRoomǁall_seats__mutmut_14 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁScreeningǁis_seat_free__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁScreeningǁavailable_seats__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁScreeningǁreserve_seat__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁScreeningǁcancel_seat__mutmut: MutantDict = {}  # type: ignore # mutmut generated
 
 
@dataclass
class Screening:
    screening_id: int
    movie_title: str
    room: Room
    start_time: datetime
    price: float
    reserved_seats: Set[Tuple[int, int]] = field(default_factory=set)

    @_mutmut_mutated(mutants_xǁScreeningǁ__post_init____mutmut)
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

    def xǁScreeningǁ__post_init____mutmut_orig(self) -> None:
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

    def xǁScreeningǁ__post_init____mutmut_1(self) -> None:
        if self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_2(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(None)
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_3(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price <= 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_4(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 1:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_5(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError(None)
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_6(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("XXCena nie moze byc ujemna.XX")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_7(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_8(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("CENA NIE MOZE BYC UJEMNA.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_9(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price != 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_10(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 1:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_11(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError(None)
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_12(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("XXCena nie moze byc rowna zeru.XX")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_13(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_14(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("CENA NIE MOZE BYC ROWNA ZERU.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_15(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time <= datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_16(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(None, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_17(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, None, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_18(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, None):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_19(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_20(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_21(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, ):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_22(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1901, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_23(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 2, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_24(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 2):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_25(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(None)
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_26(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time > datetime(2050, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_27(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(None, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_28(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, None, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_29(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, None):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_30(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_31(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_32(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, ):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_33(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2051, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_34(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 2, 1):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_35(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 2):
            raise InvalidScreeningError(f"Premiera filmu nie moze byc pozniej niz 2050 rok.")

    def xǁScreeningǁ__post_init____mutmut_36(self) -> None:
        if not self.movie_title.strip():
            raise InvalidScreeningError(f"Tytul filmu nie moze byc pusty.")
        if self.price < 0:
            raise InvalidScreeningError("Cena nie moze byc ujemna.")
        if self.price == 0:
            raise InvalidScreeningError("Cena nie moze byc rowna zeru.")
        if self.start_time < datetime(1900, 1, 1):
            raise InvalidScreeningError(f"Premiera filmu nie mogla byc wczesniej niz 1900 rok.")
        if self.start_time >= datetime(2050, 1, 1):
            raise InvalidScreeningError(None)
   

    @_mutmut_mutated(mutants_xǁScreeningǁis_seat_free__mutmut)
    def is_seat_free(self, row: int, seat: int) -> bool:
        return self.room.seat_exists(row, seat) and (row, seat) not in self.reserved_seats
   

    def xǁScreeningǁis_seat_free__mutmut_orig(self, row: int, seat: int) -> bool:
        return self.room.seat_exists(row, seat) and (row, seat) not in self.reserved_seats
   

    def xǁScreeningǁis_seat_free__mutmut_1(self, row: int, seat: int) -> bool:
        return self.room.seat_exists(row, seat) or (row, seat) not in self.reserved_seats
   

    def xǁScreeningǁis_seat_free__mutmut_2(self, row: int, seat: int) -> bool:
        return self.room.seat_exists(None, seat) and (row, seat) not in self.reserved_seats
   

    def xǁScreeningǁis_seat_free__mutmut_3(self, row: int, seat: int) -> bool:
        return self.room.seat_exists(row, None) and (row, seat) not in self.reserved_seats
   

    def xǁScreeningǁis_seat_free__mutmut_4(self, row: int, seat: int) -> bool:
        return self.room.seat_exists(seat) and (row, seat) not in self.reserved_seats
   

    def xǁScreeningǁis_seat_free__mutmut_5(self, row: int, seat: int) -> bool:
        return self.room.seat_exists(row, ) and (row, seat) not in self.reserved_seats
   

    def xǁScreeningǁis_seat_free__mutmut_6(self, row: int, seat: int) -> bool:
        return self.room.seat_exists(row, seat) and (row, seat) in self.reserved_seats
 
    @_mutmut_mutated(mutants_xǁScreeningǁavailable_seats__mutmut)
    def available_seats(self) -> List[Tuple[int, int]]:
        return [seat for seat in self.room.all_seats() if seat not in self.reserved_seats]
 
    def xǁScreeningǁavailable_seats__mutmut_orig(self) -> List[Tuple[int, int]]:
        return [seat for seat in self.room.all_seats() if seat not in self.reserved_seats]
 
    def xǁScreeningǁavailable_seats__mutmut_1(self) -> List[Tuple[int, int]]:
        return [seat for seat in self.room.all_seats() if seat in self.reserved_seats]
 
    @_mutmut_mutated(mutants_xǁScreeningǁreserve_seat__mutmut)
    def reserve_seat(self, row: int, seat: int) -> None:
        if not self.room.seat_exists(row, seat):
            raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {self.room.name}.")
        if not self.is_seat_free(row, seat):
            raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
        self.reserved_seats.add((row, seat))
 
    def xǁScreeningǁreserve_seat__mutmut_orig(self, row: int, seat: int) -> None:
        if not self.room.seat_exists(row, seat):
            raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {self.room.name}.")
        if not self.is_seat_free(row, seat):
            raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
        self.reserved_seats.add((row, seat))
 
    def xǁScreeningǁreserve_seat__mutmut_1(self, row: int, seat: int) -> None:
        if self.room.seat_exists(row, seat):
            raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {self.room.name}.")
        if not self.is_seat_free(row, seat):
            raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
        self.reserved_seats.add((row, seat))
 
    def xǁScreeningǁreserve_seat__mutmut_2(self, row: int, seat: int) -> None:
        if not self.room.seat_exists(None, seat):
            raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {self.room.name}.")
        if not self.is_seat_free(row, seat):
            raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
        self.reserved_seats.add((row, seat))
 
    def xǁScreeningǁreserve_seat__mutmut_3(self, row: int, seat: int) -> None:
        if not self.room.seat_exists(row, None):
            raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {self.room.name}.")
        if not self.is_seat_free(row, seat):
            raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
        self.reserved_seats.add((row, seat))
 
    def xǁScreeningǁreserve_seat__mutmut_4(self, row: int, seat: int) -> None:
        if not self.room.seat_exists(seat):
            raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {self.room.name}.")
        if not self.is_seat_free(row, seat):
            raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
        self.reserved_seats.add((row, seat))
 
    def xǁScreeningǁreserve_seat__mutmut_5(self, row: int, seat: int) -> None:
        if not self.room.seat_exists(row, ):
            raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {self.room.name}.")
        if not self.is_seat_free(row, seat):
            raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
        self.reserved_seats.add((row, seat))
 
    def xǁScreeningǁreserve_seat__mutmut_6(self, row: int, seat: int) -> None:
        if not self.room.seat_exists(row, seat):
            raise SeatDoesNotExistError(None)
        if not self.is_seat_free(row, seat):
            raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
        self.reserved_seats.add((row, seat))
 
    def xǁScreeningǁreserve_seat__mutmut_7(self, row: int, seat: int) -> None:
        if not self.room.seat_exists(row, seat):
            raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {self.room.name}.")
        if self.is_seat_free(row, seat):
            raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
        self.reserved_seats.add((row, seat))
 
    def xǁScreeningǁreserve_seat__mutmut_8(self, row: int, seat: int) -> None:
        if not self.room.seat_exists(row, seat):
            raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {self.room.name}.")
        if not self.is_seat_free(None, seat):
            raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
        self.reserved_seats.add((row, seat))
 
    def xǁScreeningǁreserve_seat__mutmut_9(self, row: int, seat: int) -> None:
        if not self.room.seat_exists(row, seat):
            raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {self.room.name}.")
        if not self.is_seat_free(row, None):
            raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
        self.reserved_seats.add((row, seat))
 
    def xǁScreeningǁreserve_seat__mutmut_10(self, row: int, seat: int) -> None:
        if not self.room.seat_exists(row, seat):
            raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {self.room.name}.")
        if not self.is_seat_free(seat):
            raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
        self.reserved_seats.add((row, seat))
 
    def xǁScreeningǁreserve_seat__mutmut_11(self, row: int, seat: int) -> None:
        if not self.room.seat_exists(row, seat):
            raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {self.room.name}.")
        if not self.is_seat_free(row, ):
            raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
        self.reserved_seats.add((row, seat))
 
    def xǁScreeningǁreserve_seat__mutmut_12(self, row: int, seat: int) -> None:
        if not self.room.seat_exists(row, seat):
            raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {self.room.name}.")
        if not self.is_seat_free(row, seat):
            raise SeatAlreadyTakenError(None)
        self.reserved_seats.add((row, seat))
 
    def xǁScreeningǁreserve_seat__mutmut_13(self, row: int, seat: int) -> None:
        if not self.room.seat_exists(row, seat):
            raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {self.room.name}.")
        if not self.is_seat_free(row, seat):
            raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
        self.reserved_seats.add(None)
 
    @_mutmut_mutated(mutants_xǁScreeningǁcancel_seat__mutmut)
    def cancel_seat(self, row: int, seat: int) -> None:
        self.reserved_seats.discard((row, seat))
 
    def xǁScreeningǁcancel_seat__mutmut_orig(self, row: int, seat: int) -> None:
        self.reserved_seats.discard((row, seat))
 
    def xǁScreeningǁcancel_seat__mutmut_1(self, row: int, seat: int) -> None:
        self.reserved_seats.discard(None)

mutants_xǁScreeningǁ__post_init____mutmut['_mutmut_orig'] = Screening.xǁScreeningǁ__post_init____mutmut_orig # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_1'] = Screening.xǁScreeningǁ__post_init____mutmut_1 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_2'] = Screening.xǁScreeningǁ__post_init____mutmut_2 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_3'] = Screening.xǁScreeningǁ__post_init____mutmut_3 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_4'] = Screening.xǁScreeningǁ__post_init____mutmut_4 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_5'] = Screening.xǁScreeningǁ__post_init____mutmut_5 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_6'] = Screening.xǁScreeningǁ__post_init____mutmut_6 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_7'] = Screening.xǁScreeningǁ__post_init____mutmut_7 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_8'] = Screening.xǁScreeningǁ__post_init____mutmut_8 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_9'] = Screening.xǁScreeningǁ__post_init____mutmut_9 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_10'] = Screening.xǁScreeningǁ__post_init____mutmut_10 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_11'] = Screening.xǁScreeningǁ__post_init____mutmut_11 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_12'] = Screening.xǁScreeningǁ__post_init____mutmut_12 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_13'] = Screening.xǁScreeningǁ__post_init____mutmut_13 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_14'] = Screening.xǁScreeningǁ__post_init____mutmut_14 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_15'] = Screening.xǁScreeningǁ__post_init____mutmut_15 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_16'] = Screening.xǁScreeningǁ__post_init____mutmut_16 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_17'] = Screening.xǁScreeningǁ__post_init____mutmut_17 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_18'] = Screening.xǁScreeningǁ__post_init____mutmut_18 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_19'] = Screening.xǁScreeningǁ__post_init____mutmut_19 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_20'] = Screening.xǁScreeningǁ__post_init____mutmut_20 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_21'] = Screening.xǁScreeningǁ__post_init____mutmut_21 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_22'] = Screening.xǁScreeningǁ__post_init____mutmut_22 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_23'] = Screening.xǁScreeningǁ__post_init____mutmut_23 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_24'] = Screening.xǁScreeningǁ__post_init____mutmut_24 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_25'] = Screening.xǁScreeningǁ__post_init____mutmut_25 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_26'] = Screening.xǁScreeningǁ__post_init____mutmut_26 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_27'] = Screening.xǁScreeningǁ__post_init____mutmut_27 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_28'] = Screening.xǁScreeningǁ__post_init____mutmut_28 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_29'] = Screening.xǁScreeningǁ__post_init____mutmut_29 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_30'] = Screening.xǁScreeningǁ__post_init____mutmut_30 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_31'] = Screening.xǁScreeningǁ__post_init____mutmut_31 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_32'] = Screening.xǁScreeningǁ__post_init____mutmut_32 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_33'] = Screening.xǁScreeningǁ__post_init____mutmut_33 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_34'] = Screening.xǁScreeningǁ__post_init____mutmut_34 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_35'] = Screening.xǁScreeningǁ__post_init____mutmut_35 # type: ignore # mutmut generated
mutants_xǁScreeningǁ__post_init____mutmut['xǁScreeningǁ__post_init____mutmut_36'] = Screening.xǁScreeningǁ__post_init____mutmut_36 # type: ignore # mutmut generated

mutants_xǁScreeningǁis_seat_free__mutmut['_mutmut_orig'] = Screening.xǁScreeningǁis_seat_free__mutmut_orig # type: ignore # mutmut generated
mutants_xǁScreeningǁis_seat_free__mutmut['xǁScreeningǁis_seat_free__mutmut_1'] = Screening.xǁScreeningǁis_seat_free__mutmut_1 # type: ignore # mutmut generated
mutants_xǁScreeningǁis_seat_free__mutmut['xǁScreeningǁis_seat_free__mutmut_2'] = Screening.xǁScreeningǁis_seat_free__mutmut_2 # type: ignore # mutmut generated
mutants_xǁScreeningǁis_seat_free__mutmut['xǁScreeningǁis_seat_free__mutmut_3'] = Screening.xǁScreeningǁis_seat_free__mutmut_3 # type: ignore # mutmut generated
mutants_xǁScreeningǁis_seat_free__mutmut['xǁScreeningǁis_seat_free__mutmut_4'] = Screening.xǁScreeningǁis_seat_free__mutmut_4 # type: ignore # mutmut generated
mutants_xǁScreeningǁis_seat_free__mutmut['xǁScreeningǁis_seat_free__mutmut_5'] = Screening.xǁScreeningǁis_seat_free__mutmut_5 # type: ignore # mutmut generated
mutants_xǁScreeningǁis_seat_free__mutmut['xǁScreeningǁis_seat_free__mutmut_6'] = Screening.xǁScreeningǁis_seat_free__mutmut_6 # type: ignore # mutmut generated

mutants_xǁScreeningǁavailable_seats__mutmut['_mutmut_orig'] = Screening.xǁScreeningǁavailable_seats__mutmut_orig # type: ignore # mutmut generated
mutants_xǁScreeningǁavailable_seats__mutmut['xǁScreeningǁavailable_seats__mutmut_1'] = Screening.xǁScreeningǁavailable_seats__mutmut_1 # type: ignore # mutmut generated

mutants_xǁScreeningǁreserve_seat__mutmut['_mutmut_orig'] = Screening.xǁScreeningǁreserve_seat__mutmut_orig # type: ignore # mutmut generated
mutants_xǁScreeningǁreserve_seat__mutmut['xǁScreeningǁreserve_seat__mutmut_1'] = Screening.xǁScreeningǁreserve_seat__mutmut_1 # type: ignore # mutmut generated
mutants_xǁScreeningǁreserve_seat__mutmut['xǁScreeningǁreserve_seat__mutmut_2'] = Screening.xǁScreeningǁreserve_seat__mutmut_2 # type: ignore # mutmut generated
mutants_xǁScreeningǁreserve_seat__mutmut['xǁScreeningǁreserve_seat__mutmut_3'] = Screening.xǁScreeningǁreserve_seat__mutmut_3 # type: ignore # mutmut generated
mutants_xǁScreeningǁreserve_seat__mutmut['xǁScreeningǁreserve_seat__mutmut_4'] = Screening.xǁScreeningǁreserve_seat__mutmut_4 # type: ignore # mutmut generated
mutants_xǁScreeningǁreserve_seat__mutmut['xǁScreeningǁreserve_seat__mutmut_5'] = Screening.xǁScreeningǁreserve_seat__mutmut_5 # type: ignore # mutmut generated
mutants_xǁScreeningǁreserve_seat__mutmut['xǁScreeningǁreserve_seat__mutmut_6'] = Screening.xǁScreeningǁreserve_seat__mutmut_6 # type: ignore # mutmut generated
mutants_xǁScreeningǁreserve_seat__mutmut['xǁScreeningǁreserve_seat__mutmut_7'] = Screening.xǁScreeningǁreserve_seat__mutmut_7 # type: ignore # mutmut generated
mutants_xǁScreeningǁreserve_seat__mutmut['xǁScreeningǁreserve_seat__mutmut_8'] = Screening.xǁScreeningǁreserve_seat__mutmut_8 # type: ignore # mutmut generated
mutants_xǁScreeningǁreserve_seat__mutmut['xǁScreeningǁreserve_seat__mutmut_9'] = Screening.xǁScreeningǁreserve_seat__mutmut_9 # type: ignore # mutmut generated
mutants_xǁScreeningǁreserve_seat__mutmut['xǁScreeningǁreserve_seat__mutmut_10'] = Screening.xǁScreeningǁreserve_seat__mutmut_10 # type: ignore # mutmut generated
mutants_xǁScreeningǁreserve_seat__mutmut['xǁScreeningǁreserve_seat__mutmut_11'] = Screening.xǁScreeningǁreserve_seat__mutmut_11 # type: ignore # mutmut generated
mutants_xǁScreeningǁreserve_seat__mutmut['xǁScreeningǁreserve_seat__mutmut_12'] = Screening.xǁScreeningǁreserve_seat__mutmut_12 # type: ignore # mutmut generated
mutants_xǁScreeningǁreserve_seat__mutmut['xǁScreeningǁreserve_seat__mutmut_13'] = Screening.xǁScreeningǁreserve_seat__mutmut_13 # type: ignore # mutmut generated

mutants_xǁScreeningǁcancel_seat__mutmut['_mutmut_orig'] = Screening.xǁScreeningǁcancel_seat__mutmut_orig # type: ignore # mutmut generated
mutants_xǁScreeningǁcancel_seat__mutmut['xǁScreeningǁcancel_seat__mutmut_1'] = Screening.xǁScreeningǁcancel_seat__mutmut_1 # type: ignore # mutmut generated
mutants_xǁReservationǁ__post_init____mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁReservationǁtotal_price__mutmut: MutantDict = {}  # type: ignore # mutmut generated
 
 
@dataclass
class Reservation:
    reservation_id: int
    screening: Screening
    customer_name: str
    seats: List[Tuple[int, int]]

    @_mutmut_mutated(mutants_xǁReservationǁ__post_init____mutmut)
    def __post_init__(self) -> None:
        if not self.customer_name.strip():
            raise InvalidCustomerError(f"Dane rezerwujacego nie moga byc puste")

    def xǁReservationǁ__post_init____mutmut_orig(self) -> None:
        if not self.customer_name.strip():
            raise InvalidCustomerError(f"Dane rezerwujacego nie moga byc puste")

    def xǁReservationǁ__post_init____mutmut_1(self) -> None:
        if self.customer_name.strip():
            raise InvalidCustomerError(f"Dane rezerwujacego nie moga byc puste")

    def xǁReservationǁ__post_init____mutmut_2(self) -> None:
        if not self.customer_name.strip():
            raise InvalidCustomerError(None)
 
    @_mutmut_mutated(mutants_xǁReservationǁtotal_price__mutmut)
    def total_price(self) -> float:
        return self.screening.price * len(self.seats)
 
    def xǁReservationǁtotal_price__mutmut_orig(self) -> float:
        return self.screening.price * len(self.seats)
 
    def xǁReservationǁtotal_price__mutmut_1(self) -> float:
        return self.screening.price / len(self.seats)

mutants_xǁReservationǁ__post_init____mutmut['_mutmut_orig'] = Reservation.xǁReservationǁ__post_init____mutmut_orig # type: ignore # mutmut generated
mutants_xǁReservationǁ__post_init____mutmut['xǁReservationǁ__post_init____mutmut_1'] = Reservation.xǁReservationǁ__post_init____mutmut_1 # type: ignore # mutmut generated
mutants_xǁReservationǁ__post_init____mutmut['xǁReservationǁ__post_init____mutmut_2'] = Reservation.xǁReservationǁ__post_init____mutmut_2 # type: ignore # mutmut generated

mutants_xǁReservationǁtotal_price__mutmut['_mutmut_orig'] = Reservation.xǁReservationǁtotal_price__mutmut_orig # type: ignore # mutmut generated
mutants_xǁReservationǁtotal_price__mutmut['xǁReservationǁtotal_price__mutmut_1'] = Reservation.xǁReservationǁtotal_price__mutmut_1 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁ__init____mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁadd_screening__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁget_screening__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁlist_screenings__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁcancel_reservation__mutmut: MutantDict = {}  # type: ignore # mutmut generated
 
 
class CinemaSystem:
         
    @_mutmut_mutated(mutants_xǁCinemaSystemǁ__init____mutmut)
    def __init__(self) -> None:
        self._screenings: Dict[int, Screening] = {}
        self._reservations: Dict[int, Reservation] = {}
        self._next_screening_id = 1
        self._next_reservation_id = 1
         
    def xǁCinemaSystemǁ__init____mutmut_orig(self) -> None:
        self._screenings: Dict[int, Screening] = {}
        self._reservations: Dict[int, Reservation] = {}
        self._next_screening_id = 1
        self._next_reservation_id = 1
         
    def xǁCinemaSystemǁ__init____mutmut_1(self) -> None:
        self._screenings: Dict[int, Screening] = None
        self._reservations: Dict[int, Reservation] = {}
        self._next_screening_id = 1
        self._next_reservation_id = 1
         
    def xǁCinemaSystemǁ__init____mutmut_2(self) -> None:
        self._screenings: Dict[int, Screening] = {}
        self._reservations: Dict[int, Reservation] = None
        self._next_screening_id = 1
        self._next_reservation_id = 1
         
    def xǁCinemaSystemǁ__init____mutmut_3(self) -> None:
        self._screenings: Dict[int, Screening] = {}
        self._reservations: Dict[int, Reservation] = {}
        self._next_screening_id = None
        self._next_reservation_id = 1
         
    def xǁCinemaSystemǁ__init____mutmut_4(self) -> None:
        self._screenings: Dict[int, Screening] = {}
        self._reservations: Dict[int, Reservation] = {}
        self._next_screening_id = 2
        self._next_reservation_id = 1
         
    def xǁCinemaSystemǁ__init____mutmut_5(self) -> None:
        self._screenings: Dict[int, Screening] = {}
        self._reservations: Dict[int, Reservation] = {}
        self._next_screening_id = 1
        self._next_reservation_id = None
         
    def xǁCinemaSystemǁ__init____mutmut_6(self) -> None:
        self._screenings: Dict[int, Screening] = {}
        self._reservations: Dict[int, Reservation] = {}
        self._next_screening_id = 1
        self._next_reservation_id = 2
 
    @_mutmut_mutated(mutants_xǁCinemaSystemǁadd_screening__mutmut)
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
 
    def xǁCinemaSystemǁadd_screening__mutmut_orig(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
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
 
    def xǁCinemaSystemǁadd_screening__mutmut_1(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
        screening = None
        self._screenings[screening.screening_id] = screening
        self._next_screening_id += 1
        return screening
 
    def xǁCinemaSystemǁadd_screening__mutmut_2(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
        screening = Screening(
            screening_id=None,
            movie_title=movie_title,
            room=room,
            start_time=start_time,
            price=price,
        )
        self._screenings[screening.screening_id] = screening
        self._next_screening_id += 1
        return screening
 
    def xǁCinemaSystemǁadd_screening__mutmut_3(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
        screening = Screening(
            screening_id=self._next_screening_id,
            movie_title=None,
            room=room,
            start_time=start_time,
            price=price,
        )
        self._screenings[screening.screening_id] = screening
        self._next_screening_id += 1
        return screening
 
    def xǁCinemaSystemǁadd_screening__mutmut_4(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
        screening = Screening(
            screening_id=self._next_screening_id,
            movie_title=movie_title,
            room=None,
            start_time=start_time,
            price=price,
        )
        self._screenings[screening.screening_id] = screening
        self._next_screening_id += 1
        return screening
 
    def xǁCinemaSystemǁadd_screening__mutmut_5(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
        screening = Screening(
            screening_id=self._next_screening_id,
            movie_title=movie_title,
            room=room,
            start_time=None,
            price=price,
        )
        self._screenings[screening.screening_id] = screening
        self._next_screening_id += 1
        return screening
 
    def xǁCinemaSystemǁadd_screening__mutmut_6(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
        screening = Screening(
            screening_id=self._next_screening_id,
            movie_title=movie_title,
            room=room,
            start_time=start_time,
            price=None,
        )
        self._screenings[screening.screening_id] = screening
        self._next_screening_id += 1
        return screening
 
    def xǁCinemaSystemǁadd_screening__mutmut_7(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
        screening = Screening(
            movie_title=movie_title,
            room=room,
            start_time=start_time,
            price=price,
        )
        self._screenings[screening.screening_id] = screening
        self._next_screening_id += 1
        return screening
 
    def xǁCinemaSystemǁadd_screening__mutmut_8(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
        screening = Screening(
            screening_id=self._next_screening_id,
            room=room,
            start_time=start_time,
            price=price,
        )
        self._screenings[screening.screening_id] = screening
        self._next_screening_id += 1
        return screening
 
    def xǁCinemaSystemǁadd_screening__mutmut_9(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
        screening = Screening(
            screening_id=self._next_screening_id,
            movie_title=movie_title,
            start_time=start_time,
            price=price,
        )
        self._screenings[screening.screening_id] = screening
        self._next_screening_id += 1
        return screening
 
    def xǁCinemaSystemǁadd_screening__mutmut_10(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
        screening = Screening(
            screening_id=self._next_screening_id,
            movie_title=movie_title,
            room=room,
            price=price,
        )
        self._screenings[screening.screening_id] = screening
        self._next_screening_id += 1
        return screening
 
    def xǁCinemaSystemǁadd_screening__mutmut_11(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
        screening = Screening(
            screening_id=self._next_screening_id,
            movie_title=movie_title,
            room=room,
            start_time=start_time,
            )
        self._screenings[screening.screening_id] = screening
        self._next_screening_id += 1
        return screening
 
    def xǁCinemaSystemǁadd_screening__mutmut_12(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
        screening = Screening(
            screening_id=self._next_screening_id,
            movie_title=movie_title,
            room=room,
            start_time=start_time,
            price=price,
        )
        self._screenings[screening.screening_id] = None
        self._next_screening_id += 1
        return screening
 
    def xǁCinemaSystemǁadd_screening__mutmut_13(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
        screening = Screening(
            screening_id=self._next_screening_id,
            movie_title=movie_title,
            room=room,
            start_time=start_time,
            price=price,
        )
        self._screenings[screening.screening_id] = screening
        self._next_screening_id = 1
        return screening
 
    def xǁCinemaSystemǁadd_screening__mutmut_14(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
        screening = Screening(
            screening_id=self._next_screening_id,
            movie_title=movie_title,
            room=room,
            start_time=start_time,
            price=price,
        )
        self._screenings[screening.screening_id] = screening
        self._next_screening_id -= 1
        return screening
 
    def xǁCinemaSystemǁadd_screening__mutmut_15(self, movie_title: str, room: Room, start_time: datetime, price: float) -> Screening:
        screening = Screening(
            screening_id=self._next_screening_id,
            movie_title=movie_title,
            room=room,
            start_time=start_time,
            price=price,
        )
        self._screenings[screening.screening_id] = screening
        self._next_screening_id += 2
        return screening
 
    @_mutmut_mutated(mutants_xǁCinemaSystemǁget_screening__mutmut)
    def get_screening(self, screening_id: int) -> Screening:
        if screening_id not in self._screenings:
            raise ScreeningNotFoundError(f"Seans o ID {screening_id} nie istnieje.")
        return self._screenings[screening_id]
 
    def xǁCinemaSystemǁget_screening__mutmut_orig(self, screening_id: int) -> Screening:
        if screening_id not in self._screenings:
            raise ScreeningNotFoundError(f"Seans o ID {screening_id} nie istnieje.")
        return self._screenings[screening_id]
 
    def xǁCinemaSystemǁget_screening__mutmut_1(self, screening_id: int) -> Screening:
        if screening_id in self._screenings:
            raise ScreeningNotFoundError(f"Seans o ID {screening_id} nie istnieje.")
        return self._screenings[screening_id]
 
    def xǁCinemaSystemǁget_screening__mutmut_2(self, screening_id: int) -> Screening:
        if screening_id not in self._screenings:
            raise ScreeningNotFoundError(None)
        return self._screenings[screening_id]
 
    @_mutmut_mutated(mutants_xǁCinemaSystemǁlist_screenings__mutmut)
    def list_screenings(self) -> List[Screening]:
        return list(self._screenings.values())
 
    def xǁCinemaSystemǁlist_screenings__mutmut_orig(self) -> List[Screening]:
        return list(self._screenings.values())
 
    def xǁCinemaSystemǁlist_screenings__mutmut_1(self) -> List[Screening]:
        return list(None)
 
    @_mutmut_mutated(mutants_xǁCinemaSystemǁmake_reservation__mutmut)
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_orig(self, screening_id: int, customer_name: str,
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_1(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = None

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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_2(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(None)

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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_3(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) == len(seats):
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_4(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError(None)
 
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_5(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("XXLista miejsc zawiera duplikaty.XX")
 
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_6(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("lista miejsc zawiera duplikaty.")
 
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_7(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("LISTA MIEJSC ZAWIERA DUPLIKATY.")
 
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_8(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("Lista miejsc zawiera duplikaty.")
 
        for row, seat in seats:
            if screening.room.seat_exists(row, seat):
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_9(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("Lista miejsc zawiera duplikaty.")
 
        for row, seat in seats:
            if not screening.room.seat_exists(None, seat):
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_10(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("Lista miejsc zawiera duplikaty.")
 
        for row, seat in seats:
            if not screening.room.seat_exists(row, None):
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_11(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("Lista miejsc zawiera duplikaty.")
 
        for row, seat in seats:
            if not screening.room.seat_exists(seat):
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_12(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("Lista miejsc zawiera duplikaty.")
 
        for row, seat in seats:
            if not screening.room.seat_exists(row, ):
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_13(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("Lista miejsc zawiera duplikaty.")
 
        for row, seat in seats:
            if not screening.room.seat_exists(row, seat):
                raise SeatDoesNotExistError(None)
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_14(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("Lista miejsc zawiera duplikaty.")
 
        for row, seat in seats:
            if not screening.room.seat_exists(row, seat):
                raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {screening.room.name}.")
            if screening.is_seat_free(row, seat):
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_15(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("Lista miejsc zawiera duplikaty.")
 
        for row, seat in seats:
            if not screening.room.seat_exists(row, seat):
                raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {screening.room.name}.")
            if not screening.is_seat_free(None, seat):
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_16(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("Lista miejsc zawiera duplikaty.")
 
        for row, seat in seats:
            if not screening.room.seat_exists(row, seat):
                raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {screening.room.name}.")
            if not screening.is_seat_free(row, None):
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_17(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("Lista miejsc zawiera duplikaty.")
 
        for row, seat in seats:
            if not screening.room.seat_exists(row, seat):
                raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {screening.room.name}.")
            if not screening.is_seat_free(seat):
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_18(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("Lista miejsc zawiera duplikaty.")
 
        for row, seat in seats:
            if not screening.room.seat_exists(row, seat):
                raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {screening.room.name}.")
            if not screening.is_seat_free(row, ):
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_19(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("Lista miejsc zawiera duplikaty.")
 
        for row, seat in seats:
            if not screening.room.seat_exists(row, seat):
                raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {screening.room.name}.")
            if not screening.is_seat_free(row, seat):
                raise SeatAlreadyTakenError(None)
 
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
 
    def xǁCinemaSystemǁmake_reservation__mutmut_20(self, screening_id: int, customer_name: str,
                          seats: List[Tuple[int, int]]) -> Reservation:
        screening = self.get_screening(screening_id)

        if len(set(seats)) != len(seats):
            raise DuplicateSeatError("Lista miejsc zawiera duplikaty.")
 
        for row, seat in seats:
            if not screening.room.seat_exists(row, seat):
                raise SeatDoesNotExistError(f"Miejsce ({row}, {seat}) nie istnieje w sali {screening.room.name}.")
            if not screening.is_seat_free(row, seat):
                raise SeatAlreadyTakenError(f"Miejsce ({row}, {seat}) jest już zajęte.")
 
        reservation = None

        for row, seat in seats:
            screening.reserve_seat(row, seat)

        self._reservations[reservation.reservation_id] = reservation
        self._next_reservation_id += 1
        return reservation
 
    def xǁCinemaSystemǁmake_reservation__mutmut_21(self, screening_id: int, customer_name: str,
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
            reservation_id=None,
            screening=screening,
            customer_name=customer_name,
            seats=seats,
        )

        for row, seat in seats:
            screening.reserve_seat(row, seat)

        self._reservations[reservation.reservation_id] = reservation
        self._next_reservation_id += 1
        return reservation
 
    def xǁCinemaSystemǁmake_reservation__mutmut_22(self, screening_id: int, customer_name: str,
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
            screening=None,
            customer_name=customer_name,
            seats=seats,
        )

        for row, seat in seats:
            screening.reserve_seat(row, seat)

        self._reservations[reservation.reservation_id] = reservation
        self._next_reservation_id += 1
        return reservation
 
    def xǁCinemaSystemǁmake_reservation__mutmut_23(self, screening_id: int, customer_name: str,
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
            customer_name=None,
            seats=seats,
        )

        for row, seat in seats:
            screening.reserve_seat(row, seat)

        self._reservations[reservation.reservation_id] = reservation
        self._next_reservation_id += 1
        return reservation
 
    def xǁCinemaSystemǁmake_reservation__mutmut_24(self, screening_id: int, customer_name: str,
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
            seats=None,
        )

        for row, seat in seats:
            screening.reserve_seat(row, seat)

        self._reservations[reservation.reservation_id] = reservation
        self._next_reservation_id += 1
        return reservation
 
    def xǁCinemaSystemǁmake_reservation__mutmut_25(self, screening_id: int, customer_name: str,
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
            screening=screening,
            customer_name=customer_name,
            seats=seats,
        )

        for row, seat in seats:
            screening.reserve_seat(row, seat)

        self._reservations[reservation.reservation_id] = reservation
        self._next_reservation_id += 1
        return reservation
 
    def xǁCinemaSystemǁmake_reservation__mutmut_26(self, screening_id: int, customer_name: str,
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
            customer_name=customer_name,
            seats=seats,
        )

        for row, seat in seats:
            screening.reserve_seat(row, seat)

        self._reservations[reservation.reservation_id] = reservation
        self._next_reservation_id += 1
        return reservation
 
    def xǁCinemaSystemǁmake_reservation__mutmut_27(self, screening_id: int, customer_name: str,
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
            seats=seats,
        )

        for row, seat in seats:
            screening.reserve_seat(row, seat)

        self._reservations[reservation.reservation_id] = reservation
        self._next_reservation_id += 1
        return reservation
 
    def xǁCinemaSystemǁmake_reservation__mutmut_28(self, screening_id: int, customer_name: str,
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
            )

        for row, seat in seats:
            screening.reserve_seat(row, seat)

        self._reservations[reservation.reservation_id] = reservation
        self._next_reservation_id += 1
        return reservation
 
    def xǁCinemaSystemǁmake_reservation__mutmut_29(self, screening_id: int, customer_name: str,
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
            screening.reserve_seat(None, seat)

        self._reservations[reservation.reservation_id] = reservation
        self._next_reservation_id += 1
        return reservation
 
    def xǁCinemaSystemǁmake_reservation__mutmut_30(self, screening_id: int, customer_name: str,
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
            screening.reserve_seat(row, None)

        self._reservations[reservation.reservation_id] = reservation
        self._next_reservation_id += 1
        return reservation
 
    def xǁCinemaSystemǁmake_reservation__mutmut_31(self, screening_id: int, customer_name: str,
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
            screening.reserve_seat(seat)

        self._reservations[reservation.reservation_id] = reservation
        self._next_reservation_id += 1
        return reservation
 
    def xǁCinemaSystemǁmake_reservation__mutmut_32(self, screening_id: int, customer_name: str,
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
            screening.reserve_seat(row, )

        self._reservations[reservation.reservation_id] = reservation
        self._next_reservation_id += 1
        return reservation
 
    def xǁCinemaSystemǁmake_reservation__mutmut_33(self, screening_id: int, customer_name: str,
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

        self._reservations[reservation.reservation_id] = None
        self._next_reservation_id += 1
        return reservation
 
    def xǁCinemaSystemǁmake_reservation__mutmut_34(self, screening_id: int, customer_name: str,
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
        self._next_reservation_id = 1
        return reservation
 
    def xǁCinemaSystemǁmake_reservation__mutmut_35(self, screening_id: int, customer_name: str,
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
        self._next_reservation_id -= 1
        return reservation
 
    def xǁCinemaSystemǁmake_reservation__mutmut_36(self, screening_id: int, customer_name: str,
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
        self._next_reservation_id += 2
        return reservation
 
    @_mutmut_mutated(mutants_xǁCinemaSystemǁcancel_reservation__mutmut)
    def cancel_reservation(self, reservation_id: int) -> None:
        reservation = self._reservations.pop(reservation_id, None)
        if reservation is None:
            raise ReservationNotFoundError(f"Rezerwacja o id {reservation_id} nie istnieje.")
        for row, seat in reservation.seats:
            reservation.screening.cancel_seat(row, seat)
 
    def xǁCinemaSystemǁcancel_reservation__mutmut_orig(self, reservation_id: int) -> None:
        reservation = self._reservations.pop(reservation_id, None)
        if reservation is None:
            raise ReservationNotFoundError(f"Rezerwacja o id {reservation_id} nie istnieje.")
        for row, seat in reservation.seats:
            reservation.screening.cancel_seat(row, seat)
 
    def xǁCinemaSystemǁcancel_reservation__mutmut_1(self, reservation_id: int) -> None:
        reservation = None
        if reservation is None:
            raise ReservationNotFoundError(f"Rezerwacja o id {reservation_id} nie istnieje.")
        for row, seat in reservation.seats:
            reservation.screening.cancel_seat(row, seat)
 
    def xǁCinemaSystemǁcancel_reservation__mutmut_2(self, reservation_id: int) -> None:
        reservation = self._reservations.pop(None, None)
        if reservation is None:
            raise ReservationNotFoundError(f"Rezerwacja o id {reservation_id} nie istnieje.")
        for row, seat in reservation.seats:
            reservation.screening.cancel_seat(row, seat)
 
    def xǁCinemaSystemǁcancel_reservation__mutmut_3(self, reservation_id: int) -> None:
        reservation = self._reservations.pop(None)
        if reservation is None:
            raise ReservationNotFoundError(f"Rezerwacja o id {reservation_id} nie istnieje.")
        for row, seat in reservation.seats:
            reservation.screening.cancel_seat(row, seat)
 
    def xǁCinemaSystemǁcancel_reservation__mutmut_4(self, reservation_id: int) -> None:
        reservation = self._reservations.pop(reservation_id, )
        if reservation is None:
            raise ReservationNotFoundError(f"Rezerwacja o id {reservation_id} nie istnieje.")
        for row, seat in reservation.seats:
            reservation.screening.cancel_seat(row, seat)
 
    def xǁCinemaSystemǁcancel_reservation__mutmut_5(self, reservation_id: int) -> None:
        reservation = self._reservations.pop(reservation_id, None)
        if reservation is not None:
            raise ReservationNotFoundError(f"Rezerwacja o id {reservation_id} nie istnieje.")
        for row, seat in reservation.seats:
            reservation.screening.cancel_seat(row, seat)
 
    def xǁCinemaSystemǁcancel_reservation__mutmut_6(self, reservation_id: int) -> None:
        reservation = self._reservations.pop(reservation_id, None)
        if reservation is None:
            raise ReservationNotFoundError(None)
        for row, seat in reservation.seats:
            reservation.screening.cancel_seat(row, seat)
 
    def xǁCinemaSystemǁcancel_reservation__mutmut_7(self, reservation_id: int) -> None:
        reservation = self._reservations.pop(reservation_id, None)
        if reservation is None:
            raise ReservationNotFoundError(f"Rezerwacja o id {reservation_id} nie istnieje.")
        for row, seat in reservation.seats:
            reservation.screening.cancel_seat(None, seat)
 
    def xǁCinemaSystemǁcancel_reservation__mutmut_8(self, reservation_id: int) -> None:
        reservation = self._reservations.pop(reservation_id, None)
        if reservation is None:
            raise ReservationNotFoundError(f"Rezerwacja o id {reservation_id} nie istnieje.")
        for row, seat in reservation.seats:
            reservation.screening.cancel_seat(row, None)
 
    def xǁCinemaSystemǁcancel_reservation__mutmut_9(self, reservation_id: int) -> None:
        reservation = self._reservations.pop(reservation_id, None)
        if reservation is None:
            raise ReservationNotFoundError(f"Rezerwacja o id {reservation_id} nie istnieje.")
        for row, seat in reservation.seats:
            reservation.screening.cancel_seat(seat)
 
    def xǁCinemaSystemǁcancel_reservation__mutmut_10(self, reservation_id: int) -> None:
        reservation = self._reservations.pop(reservation_id, None)
        if reservation is None:
            raise ReservationNotFoundError(f"Rezerwacja o id {reservation_id} nie istnieje.")
        for row, seat in reservation.seats:
            reservation.screening.cancel_seat(row, )

mutants_xǁCinemaSystemǁ__init____mutmut['_mutmut_orig'] = CinemaSystem.xǁCinemaSystemǁ__init____mutmut_orig # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁ__init____mutmut['xǁCinemaSystemǁ__init____mutmut_1'] = CinemaSystem.xǁCinemaSystemǁ__init____mutmut_1 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁ__init____mutmut['xǁCinemaSystemǁ__init____mutmut_2'] = CinemaSystem.xǁCinemaSystemǁ__init____mutmut_2 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁ__init____mutmut['xǁCinemaSystemǁ__init____mutmut_3'] = CinemaSystem.xǁCinemaSystemǁ__init____mutmut_3 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁ__init____mutmut['xǁCinemaSystemǁ__init____mutmut_4'] = CinemaSystem.xǁCinemaSystemǁ__init____mutmut_4 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁ__init____mutmut['xǁCinemaSystemǁ__init____mutmut_5'] = CinemaSystem.xǁCinemaSystemǁ__init____mutmut_5 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁ__init____mutmut['xǁCinemaSystemǁ__init____mutmut_6'] = CinemaSystem.xǁCinemaSystemǁ__init____mutmut_6 # type: ignore # mutmut generated

mutants_xǁCinemaSystemǁadd_screening__mutmut['_mutmut_orig'] = CinemaSystem.xǁCinemaSystemǁadd_screening__mutmut_orig # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁadd_screening__mutmut['xǁCinemaSystemǁadd_screening__mutmut_1'] = CinemaSystem.xǁCinemaSystemǁadd_screening__mutmut_1 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁadd_screening__mutmut['xǁCinemaSystemǁadd_screening__mutmut_2'] = CinemaSystem.xǁCinemaSystemǁadd_screening__mutmut_2 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁadd_screening__mutmut['xǁCinemaSystemǁadd_screening__mutmut_3'] = CinemaSystem.xǁCinemaSystemǁadd_screening__mutmut_3 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁadd_screening__mutmut['xǁCinemaSystemǁadd_screening__mutmut_4'] = CinemaSystem.xǁCinemaSystemǁadd_screening__mutmut_4 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁadd_screening__mutmut['xǁCinemaSystemǁadd_screening__mutmut_5'] = CinemaSystem.xǁCinemaSystemǁadd_screening__mutmut_5 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁadd_screening__mutmut['xǁCinemaSystemǁadd_screening__mutmut_6'] = CinemaSystem.xǁCinemaSystemǁadd_screening__mutmut_6 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁadd_screening__mutmut['xǁCinemaSystemǁadd_screening__mutmut_7'] = CinemaSystem.xǁCinemaSystemǁadd_screening__mutmut_7 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁadd_screening__mutmut['xǁCinemaSystemǁadd_screening__mutmut_8'] = CinemaSystem.xǁCinemaSystemǁadd_screening__mutmut_8 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁadd_screening__mutmut['xǁCinemaSystemǁadd_screening__mutmut_9'] = CinemaSystem.xǁCinemaSystemǁadd_screening__mutmut_9 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁadd_screening__mutmut['xǁCinemaSystemǁadd_screening__mutmut_10'] = CinemaSystem.xǁCinemaSystemǁadd_screening__mutmut_10 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁadd_screening__mutmut['xǁCinemaSystemǁadd_screening__mutmut_11'] = CinemaSystem.xǁCinemaSystemǁadd_screening__mutmut_11 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁadd_screening__mutmut['xǁCinemaSystemǁadd_screening__mutmut_12'] = CinemaSystem.xǁCinemaSystemǁadd_screening__mutmut_12 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁadd_screening__mutmut['xǁCinemaSystemǁadd_screening__mutmut_13'] = CinemaSystem.xǁCinemaSystemǁadd_screening__mutmut_13 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁadd_screening__mutmut['xǁCinemaSystemǁadd_screening__mutmut_14'] = CinemaSystem.xǁCinemaSystemǁadd_screening__mutmut_14 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁadd_screening__mutmut['xǁCinemaSystemǁadd_screening__mutmut_15'] = CinemaSystem.xǁCinemaSystemǁadd_screening__mutmut_15 # type: ignore # mutmut generated

mutants_xǁCinemaSystemǁget_screening__mutmut['_mutmut_orig'] = CinemaSystem.xǁCinemaSystemǁget_screening__mutmut_orig # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁget_screening__mutmut['xǁCinemaSystemǁget_screening__mutmut_1'] = CinemaSystem.xǁCinemaSystemǁget_screening__mutmut_1 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁget_screening__mutmut['xǁCinemaSystemǁget_screening__mutmut_2'] = CinemaSystem.xǁCinemaSystemǁget_screening__mutmut_2 # type: ignore # mutmut generated

mutants_xǁCinemaSystemǁlist_screenings__mutmut['_mutmut_orig'] = CinemaSystem.xǁCinemaSystemǁlist_screenings__mutmut_orig # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁlist_screenings__mutmut['xǁCinemaSystemǁlist_screenings__mutmut_1'] = CinemaSystem.xǁCinemaSystemǁlist_screenings__mutmut_1 # type: ignore # mutmut generated

mutants_xǁCinemaSystemǁmake_reservation__mutmut['_mutmut_orig'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_orig # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_1'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_1 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_2'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_2 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_3'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_3 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_4'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_4 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_5'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_5 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_6'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_6 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_7'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_7 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_8'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_8 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_9'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_9 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_10'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_10 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_11'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_11 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_12'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_12 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_13'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_13 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_14'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_14 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_15'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_15 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_16'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_16 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_17'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_17 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_18'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_18 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_19'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_19 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_20'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_20 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_21'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_21 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_22'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_22 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_23'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_23 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_24'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_24 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_25'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_25 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_26'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_26 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_27'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_27 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_28'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_28 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_29'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_29 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_30'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_30 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_31'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_31 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_32'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_32 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_33'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_33 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_34'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_34 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_35'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_35 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁmake_reservation__mutmut['xǁCinemaSystemǁmake_reservation__mutmut_36'] = CinemaSystem.xǁCinemaSystemǁmake_reservation__mutmut_36 # type: ignore # mutmut generated

mutants_xǁCinemaSystemǁcancel_reservation__mutmut['_mutmut_orig'] = CinemaSystem.xǁCinemaSystemǁcancel_reservation__mutmut_orig # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁcancel_reservation__mutmut['xǁCinemaSystemǁcancel_reservation__mutmut_1'] = CinemaSystem.xǁCinemaSystemǁcancel_reservation__mutmut_1 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁcancel_reservation__mutmut['xǁCinemaSystemǁcancel_reservation__mutmut_2'] = CinemaSystem.xǁCinemaSystemǁcancel_reservation__mutmut_2 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁcancel_reservation__mutmut['xǁCinemaSystemǁcancel_reservation__mutmut_3'] = CinemaSystem.xǁCinemaSystemǁcancel_reservation__mutmut_3 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁcancel_reservation__mutmut['xǁCinemaSystemǁcancel_reservation__mutmut_4'] = CinemaSystem.xǁCinemaSystemǁcancel_reservation__mutmut_4 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁcancel_reservation__mutmut['xǁCinemaSystemǁcancel_reservation__mutmut_5'] = CinemaSystem.xǁCinemaSystemǁcancel_reservation__mutmut_5 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁcancel_reservation__mutmut['xǁCinemaSystemǁcancel_reservation__mutmut_6'] = CinemaSystem.xǁCinemaSystemǁcancel_reservation__mutmut_6 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁcancel_reservation__mutmut['xǁCinemaSystemǁcancel_reservation__mutmut_7'] = CinemaSystem.xǁCinemaSystemǁcancel_reservation__mutmut_7 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁcancel_reservation__mutmut['xǁCinemaSystemǁcancel_reservation__mutmut_8'] = CinemaSystem.xǁCinemaSystemǁcancel_reservation__mutmut_8 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁcancel_reservation__mutmut['xǁCinemaSystemǁcancel_reservation__mutmut_9'] = CinemaSystem.xǁCinemaSystemǁcancel_reservation__mutmut_9 # type: ignore # mutmut generated
mutants_xǁCinemaSystemǁcancel_reservation__mutmut['xǁCinemaSystemǁcancel_reservation__mutmut_10'] = CinemaSystem.xǁCinemaSystemǁcancel_reservation__mutmut_10 # type: ignore # mutmut generated
 
 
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
 