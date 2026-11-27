'''
Zad. 1. Utwórz dwa wątki. Pierwszy wypisuje liczby od 1 do 5, a drugi litery od A do E. Uruchom oba wątki za pomocą threading.Thread i obserwuj kolejność wyników.

Czy można przewidzieć, w jakiej kolejności pojawią się komunikaty obu wątków?

Nie da się, poniewaz o kolejnosci przelaczania/budzenia watkow decyduje scheduler
'''
import random
import threading
import time

def write_digits() -> None:
    for i in range(1, 6):
        print(i, end=" ")
        time.sleep(random.uniform(0, 0.2))


def write_letters() -> None:
    for i in ("A", "B", "C", "D", "E"):
        print(i, end=" ")
        time.sleep(random.uniform(0, 0.2))


thread_1 = threading.Thread(target=write_digits)
thread_2 = threading.Thread(target=write_letters)

thread_1.start()
thread_2.start()

thread_1.join()
thread_2.join()
