import threading
import queue


class Proces(threading.Thread):
    def __init__(self, pid, kolejka, nastepny, nastepny_pid):
        super().__init__()
        self.pid = pid
        self.kolejka = kolejka
        self.nastepny = nastepny
        self.nastepny_pid = nastepny_pid
        self.lider = None

    def wyslij(self, typ, dane):
        print(f"    [{self.pid}] -> [{self.nastepny_pid}]  {typ} {dane}")
        self.nastepny.put((typ, dane))

    def run(self):
        while True:
            wiadomosc = self.kolejka.get()
            if wiadomosc == "STOP":
                break
            typ, dane = wiadomosc
            if typ == "ELECTION":
                kandydat = dane
                print(f"Proces {self.pid} otrzymal kandydature {kandydat}")
                if kandydat > self.pid:
                    # przekaz dalej
                    self.wyslij("ELECTION", kandydat)
                elif kandydat < self.pid:
                    # zglos swoja kandydature
                    self.wyslij("ELECTION", self.pid)
                else:
                    # wrocilo moje ID
                    print(f"Proces {self.pid} zostal liderem!")
                    self.lider = self.pid
                    self.wyslij("COORDINATOR", self.pid)
            elif typ == "COORDINATOR":
                lider = dane
                self.lider = lider
                print(f"Proces {self.pid}: lider = {lider}")
                if lider != self.pid:
                    self.wyslij("COORDINATOR", lider)


N = 5
ids = [3, 7, 2, 9, 5]
kolejki = [queue.Queue() for _ in range(N)]
procesy = []
for i in range(N):
    j = (i + 1) % N
    # nastepny = kolejki[(i + 1) % N]
    p = Proces(
        ids[i],
        kolejki[i],
        kolejki[j],
        ids[j]
    )
    procesy.append(p)

for p in procesy:
    p.start()

# rozpoczecie elekcji przez proces o ID 3 - przekazuje nastepnemu swoja kandydature
kolejki[1].put(("ELECTION", 3))

input("Nacisnij ENTER, aby zakonczyc...")

for q in kolejki:
    q.put("STOP")

for p in procesy:
    p.join()