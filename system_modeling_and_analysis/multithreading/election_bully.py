import threading
import queue
import time

TIMEOUT = 0.5


class Proces(threading.Thread):
    def __init__(self, pid, kolejki):
        super().__init__()
        self.pid = pid
        self.kolejki = kolejki # kazdy zna kazdego
        self.kolejka = kolejki[pid] # moja kolejka
        self.lider = None
        self.dziala = True
        self.podczas_elekcji = False
        self.dostal_ok = False
        self.termin = None

    def wyslij(self, do, typ):
        self.kolejki[do].put((typ, self.pid))

    def rozpocznij_elekcje(self):
        if self.podczas_elekcji:
            return
        self.podczas_elekcji = True
        self.dostal_ok = False
        print(f"Proces {self.pid} zaczyna elekcje")

        wyzsze = [pid for pid in self.kolejki if pid > self.pid]
        if not wyzsze:
            self.zostan_liderem()
            return

        for pid in wyzsze:
            self.wyslij(pid, "ELECTION")
        self.termin = time.monotonic() + TIMEOUT

        
    def zostan_liderem(self):
        print(f"Proces {self.pid} zostal liderem!")
        self.lider = self.pid
        self.podczas_elekcji = False
        self.termin = None
        for pid in self.kolejki:
            if pid != self.pid:
                self.wyslij(pid, "COORDINATOR")


    def sprawdz_timeout(self):
        if not self.podczas_elekcji or self.termin is None:
            return
        if time.monotonic() < self.termin:
            return
        if not self.dostal_ok:
            # nikt wyzszy nie odpowiedzial -> wszyscy wyzsi padli
            self.zostan_liderem()
        else:
            # ktos odpowiedzial OK, ale nie oglosil sie liderem -> to on tez padl
            print(f"Proces {self.pid}: brak COORDINATOR, ponawiam elekcje")
            self.podczas_elekcji = False
            self.rozpocznij_elekcje()

    def run(self):
        while True:
            if self.kolejka.empty():
                if self.dziala:
                    self.sprawdz_timeout()
                time.sleep(0.05)
                continue
            wiadomosc = self.kolejka.get()
            if wiadomosc == "STOP":
                break
            if not self.dziala:
                continue
            typ, nadawca = wiadomosc
            if typ == "START":
                self.rozpocznij_elekcje()
            elif typ == "ELECTION":
                print(f"Proces {self.pid} otrzymal ELECTOIN od {nadawca}")
                self.wyslij(nadawca, "OK")
                self.rozpocznij_elekcje()
            elif typ == "OK":
                print(f"Proces {self.pid} otrzymal OK od {nadawca}")
                if self.podczas_elekcji and not self.dostal_ok:
                    self.dostal_ok = True                          # ktos wyzszy zyje
                    self.termin = time.monotonic() + 2 * TIMEOUT
            elif typ == "COORDINATOR":
                self.lider = nadawca
                self.podczas_elekcji = False
                self.termin = None
                print(f"Proces {self.pid}: lider = {nadawca}")
            self.sprawdz_timeout()


ids = [3, 7, 2, 9, 5]
kolejki = {pid: queue.Queue() for pid in ids}
procesy = []
for pid in ids:
    p = Proces(pid, kolejki)
    procesy.append(p)

procesy[ids.index(9)].dziala = False
print("Proces 9 (lider) ulegl zawarii!")

for p in procesy:
    p.start()

kolejki[3].put(("START", None))

time.sleep(2)
input("\nNacisnij ENTER, aby zakonczyc...\n")

for q in kolejki.values():
    q.put("STOP")

for p in procesy:
    p.join()