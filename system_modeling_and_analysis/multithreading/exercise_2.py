'''
Zad. 2. Utwórz dwa wątki:

pracownik wykonuje symulację pracy (time.sleep(2)) i ustawia zmienną gotowe = True,
kierownik powinien czekać, dopóki pracownik nie zakończy pracy.
Wykorzystaj threading.Condition, tak aby kierownik nie sprawdzał warunku w pętli z aktywnym oczekiwaniem, lecz został obudzony przez notify().
'''
import threading
import time

gotowe = False
warunek = threading.Condition()

def pracownik() -> None:
    global gotowe
    time.sleep(2)
    with warunek:
        gotowe = True
        warunek.notify()


def kierownik() -> None:
    global gotowe
    with warunek:
        while not gotowe:
            warunek.wait()
        print("Hurra robota gotowa!")


w_pracownik = threading.Thread(target=pracownik)
w_kierownik = threading.Thread(target=kierownik)

w_pracownik.start()
w_kierownik.start()

w_pracownik.join()
w_kierownik.join()


# multiprocessing -> zadanka (do ultra trudnych)
# watki -> (przez GIL) to nie bedzie rownolegle (bedzie sie przelaczalo itd.); AIO band np wysylka maili, requesty do API mozna smialo w watkach odtwarzac 

# synchroniczna funkcje w fastapi

# async io -> fastapi; event loop (przez async io sa wykonywane -> caly czas operacje/wejscia/wyjscia)

# synchroniczny endpoint (zablokuje sie event loop -> az skonczy sie synchroniczny)


# enkapsulacja -> ukrywac wewnetrzny stan obiektu i tyllko publikuje interfejs

# abstrakcja -> poleganie na interfejsie (tworze interfejsy, ktore tworza abstrakcje danych obiektow, zachowan) -> bramka platnosci (moze meic tylko pay)
# klasy abstrakcyjne abc, protokol (nowsze)

# solid -> wymienic

# wzorzec singleton, repository,  (enkapsuluje dane), strategia, adapter - rozwiazuja problemey dosc znane (maszyna stanoow)


# qreuest -> dns -> tls -> adres ip -> zapytanie na serwer -> rodzaj/endpoint itd. -> baza danych

# A C I D -> zasady w bazach relacjacyjnych postresql np (atomowosc, consisty, isolation, duration?) [WAZNE]

# indeksy -> spis tresci w ksiazce (przyspieszenie odczytu)

# deadlock -> 2 transakcje chca zaktualizowac 1 zaosb (sa zalezne od siebie); select for update; poziomy izolacji

# merge/rebase
# merge -> zmainy z branche  (feature->Glowny)
# rebase (z parent brancha -> rebase)


# lazy loading
# logika biznesowa w endpoint -> powinno sie wydzielic do repository/seriws/usecase

# asynchroniczny sqlalchemy