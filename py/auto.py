class Auto:
    def __init__(self, spz, znacka, spotreba, kapacita, palivo, najeto):
        self.spz = spz
        self.znacka = znacka
        self.spotreba = spotreba
        self.kapacita = kapacita
        self.palivo = palivo
        self.najeto = najeto

    def natankuj(self, litry):
        if litry < 0:
            raise ValueError("Počet litrů nemůže být záporný.")
        if litry > self.kapacita - self.palivo:
            raise ValueError("Nelze natankovat více, než je volné místo v nádrži.")
        self.palivo += litry

    def dojezd(self):
        return 100 * self.palivo / self.spotreba

    def jed(self, km):
        if km < 0:
            raise ValueError("Počet kilometrů nemůže být záporný.")
        if km > self.dojezd():
            raise ValueError("Na zbývající palivo nelze ujet takovou vzdálenost.")
        self.najeto += km
        self.palivo -= km * self.spotreba / 100

    def __str__(self):
        return (
            f"{self.znacka} {self.spz}: {self.spotreba} km/100 km, "
            f"{self.palivo} / {self.kapacita} l, {self.najeto} km"
        )


class Garaz:
    def __init__(self, nazev):
        self.nazev = nazev
        self.auta = []

    def pridej_auto(self, auto):
        self.auta.append(auto)

    def najdi_spz(self, spz):
        for auto in self.auta:
            if auto.spz == spz:
                return auto
        return None

    def celkem_najeto_km(self):
        return sum(auto.najeto for auto in self.auta)

    def vypis(self):
        print(f"Garaz {self.nazev}:")
        for auto in self.auta:
            print(auto)


if __name__ == "__main__":
    a = Auto("1cxxxxxx", "Ford Transit", 8.5, 90, 0, 0)
    garaz = Garaz("Muj")
    garaz.pridej_auto(a)

    print(a)
    a.natankuj(90)
    print(a)
    a.jed(1000)
    print(a)
    a.natankuj(85)
    a.jed(1000)
    print(a)

    garaz.vypis()
