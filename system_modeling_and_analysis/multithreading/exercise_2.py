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