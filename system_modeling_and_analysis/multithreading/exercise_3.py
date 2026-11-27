'''
Zad. 3. Utwórz korutynę lot(imie, dystans), która symuluje lot gołębia: co „kilometr” wykonuje await asyncio.sleep(random.uniform(0.1, 0.3)) i wypisuje postęp. Wypuść pięć gołębi i zapisz kolejność, w jakiej docierają do gołębnika. Na koniec wypisz ranking.
Użyj asyncio.as_completed(), aby ogłaszać zwycięzców na bieżąco, a nie dopiero po przylocie wszystkich.

Uwaga. Korutyna to funkcja zdefiniowana za pomocą async def, która może wstrzymać swoje działanie w trakcie wykonywania i później je wznowić. Miejsca wstrzymania oznacza się słowem await, np. await asyncio.sleep(1).
'''
import asyncio
import random

miejsce = 0

async def lot(imie: str, dystans: float) -> str:
    global miejsce
    krok = 1.0
    while dystans > 0:
        await asyncio.sleep(random.uniform(0.1, 0.3))
        print(f"Pozostaly dystans {imie}: {dystans} km")
        dystans = max(dystans - krok, 0)

    miejsce += 1
    return f"\n --- Dolecial wlasnie {imie} i ma miejsce {miejsce}! --- \n"


async def main() -> None:
    golebie = ["g1", "g2", "g3", "g4", "g5"]
    dystans = 5.0
    loty_golebi = [asyncio.create_task(lot(g, dystans)) for g in golebie]

    for zakonczone in asyncio.as_completed(loty_golebi):
        rezultat = await zakonczone
        print(rezultat)

asyncio.run(main())