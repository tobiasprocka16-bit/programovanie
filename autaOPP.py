class Vozidlo:
    def __init__(self, znacka, farba, typ_paliva, nadrz=50, spotreba=7):
        self.znacka = znacka
        self.farba = farba
        self.typ_paliva = typ_paliva
        self.nadrz = nadrz          # kapacita (litre alebo kWh)
        self.spotreba = spotreba    # na 100 km
        self.palivo = 0
        self.najazdene_km = 0
        self.jednotka = "l"

    def natankuj(self, mnozstvo):
        pridane = max(0, min(mnozstvo, self.nadrz - self.palivo))
        self.palivo += pridane
        print(f"{self.znacka}: doplnené {pridane:.1f} {self.jednotka}")

    def jazdi(self, km):
        potrebne = km * self.spotreba / 100
        if potrebne > self.palivo:
            print(f"{self.znacka}: nemám dosť paliva na {km} km!")
            return False
        self.palivo -= potrebne
        self.najazdene_km += km
        print(f"{self.znacka}: prešli sme {km} km")
        return True

    def info(self):
        print(f"{self.znacka} ({self.farba}, {self.typ_paliva}) | "
              f"palivo: {self.palivo:.1f} {self.jednotka} | km: {self.najazdene_km}")


class Auto(Vozidlo):
    def __init__(self, znacka, farba, typ_paliva, pocet_miest=5, **kwargs):
        super().__init__(znacka, farba, typ_paliva, **kwargs)
        self.pocet_miest = pocet_miest
        self.cestujuci = 0

    def nastup(self, pocet):
        if self.cestujuci + pocet > self.pocet_miest:
            print(f"{self.znacka}: toľko ľudí sa nezmestí!")
        else:
            self.cestujuci += pocet
            print(f"{self.znacka}: v aute je {self.cestujuci} ľudí")


class Dodavka(Vozidlo):
    def __init__(self, znacka, farba, typ_paliva, nosnost=1000):
        super().__init__(znacka, farba, typ_paliva, nadrz=80, spotreba=10)
        self.nosnost = nosnost
        self.naklad = 0

    def naloz(self, kg):
        if self.naklad + kg > self.nosnost:
            print(f"{self.znacka}: preťaženie, náklad nenaložený!")
        else:
            self.naklad += kg
            print(f"{self.znacka}: náklad je {self.naklad} kg")

    def vyloz(self):
        print(f"{self.znacka}: vyložených {self.naklad} kg")
        self.naklad = 0


class ElektrickeAuto(Auto):
    def __init__(self, znacka, farba):
        super().__init__(znacka, farba, "elektrina", nadrz=60, spotreba=18)
        self.jednotka = "kWh"

    def rekuperuj(self, pocet_brzdeni):
        ziskane = min(pocet_brzdeni * 0.2, self.nadrz - self.palivo)
        self.palivo += ziskane
        print(f"{self.znacka}: brzdením získané {ziskane:.1f} kWh")


class BenzinoveAuto(Auto):
    def __init__(self, znacka, farba):
        super().__init__(znacka, farba, "benzín")
        self.turbo = False

    def zapni_turbo(self):
        self.turbo = True
        self.spotreba += 3
        print(f"{self.znacka}: TURBO zapnuté, spotreba stúpla na {self.spotreba} l")


class NaftoveAuto(Auto):
    def __init__(self, znacka, farba):
        super().__init__(znacka, farba, "nafta", spotreba=5)
        self.sadze = 0

    def jazdi(self, km):            # prepísaná metóda (polymorfizmus)
        uspech = super().jazdi(km)
        if uspech:
            self.sadze += km / 10
        return uspech

    def vycisti_filter(self):
        print(f"{self.znacka}: filter vyčistený (sadze {self.sadze:.0f} g -> 0 g)")
        self.sadze = 0


# ---------- ukážka použitia ----------
print("--- Auto ---")
auto = Auto("Škoda", "modrá", "benzín")
auto.info()
auto.jazdi(100)          # nemá palivo
auto.natankuj(30)
auto.nastup(3)
auto.jazdi(100)
auto.info()

print("\n--- Dodávka ---")
dodavka = Dodavka("Ford", "biela", "nafta")
dodavka.natankuj(100)    # zmestí sa len 80 l
dodavka.naloz(700)
dodavka.naloz(500)       # preťaženie
dodavka.jazdi(200)
dodavka.vyloz()
dodavka.info()

print("\n--- Elektrické auto ---")
elektro = ElektrickeAuto("Tesla", "červená")
elektro.natankuj(40)
elektro.jazdi(150)
elektro.rekuperuj(20)
elektro.info()

print("\n--- Benzínové auto ---")
benzin = BenzinoveAuto("Mazda", "čierna")
benzin.natankuj(20)
benzin.zapni_turbo()
benzin.jazdi(100)
benzin.info()

print("\n--- Naftové auto ---")
nafta = NaftoveAuto("Volkswagen", "sivá")
nafta.natankuj(40)
nafta.jazdi(300)
nafta.vycisti_filter()
nafta.info()