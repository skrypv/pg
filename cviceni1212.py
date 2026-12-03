@dataclass
class Zakaznik:
    jmeno: str
    cislo_ridicskeho_prukazu: str
    email: str


@dataclass
class Vypujcka:
    spz: str
    cislo_ridicskeho_prukazu: str
    datum_vypujceni: date
    termin_vraceni: date


class Pujcovna:
    DELKA_VYPUJCKY_DNI = 30
    POKUTA_ZA_DEN = 5
    MAX_AUT_NA_ZAKAZNIKA = 3

    def __init__(self):
        self.auta: List[Auto] = []
        self.zakaznici: List[Zakaznik] = []
        self.vypujcky: List[Vypujcka] = []

    def pridat_auto(self, auto: Auto) -> None:
        if any(existing.spz == auto.spz for existing in self.auta):
            raise ValueError("Auto s touto SPZ už v půjčovně je.")
        self.auta.append(auto)

    def zaregistrovat_zakaznika(self, zakaznik: Zakaznik) -> None:
        if any(
            existing.cislo_ridicskeho_prukazu
            == zakaznik.cislo_ridicskeho_prukazu
            for existing in self.zakaznici
        ):
            raise ValueError("Zákazník s tímto číslem řidičského průkazu už je registrovaný.")
        self.zakaznici.append(zakaznik)

    def vyhledat_auto(self, dotaz: str) -> List[Auto]:
        hledany_text = dotaz.strip().casefold()
        return [
            auto
            for auto in self.auta
            if hledany_text in auto.spz.casefold()
            or hledany_text in auto.znacka.casefold()
        ]

    def vypujcit_auto(
        self,
        cislo_ridicskeho_prukazu: str,
        spz: str,
        datum_vypujceni: Optional[date] = None,
    ) -> Vypujcka:
        zakaznik_existuje = any(
            zakaznik.cislo_ridicskeho_prukazu == cislo_ridicskeho_prukazu
            for zakaznik in self.zakaznici
        )
        if not zakaznik_existuje:
            raise ValueError("Zákazník není registrovaný.")

        spz = spz.strip().upper()
        auto = next((auto for auto in self.auta if auto.spz == spz), None)
        if auto is None:
            raise ValueError("Auto nebylo nalezeno.")
        if not auto.dostupne:
            raise ValueError("Auto už je vypůjčené.")

        pocet_vypujcenych_aut = sum(
            vypujcka.cislo_ridicskeho_prukazu == cislo_ridicskeho_prukazu
            for vypujcka in self.vypujcky
        )
        if pocet_vypujcenych_aut >= self.MAX_AUT_NA_ZAKAZNIKA:
            raise ValueError("Zákazník může mít vypůjčená nejvýše 3 auta.")

        zacatek = datum_vypujceni or date.today()
        vypujcka = Vypujcka(
            spz=auto.spz,
            cislo_ridicskeho_prukazu=cislo_ridicskeho_prukazu,
            datum_vypujceni=zacatek,
            termin_vraceni=zacatek + timedelta(days=self.DELKA_VYPUJCKY_DNI),
        )
        auto.dostupne = False
        self.vypujcky.append(vypujcka)
        return vypujcka

    def vratit_auto(self, spz: str, datum_vraceni: Optional[date] = None) -> int:
        spz = spz.strip().upper()
        vypujcka = next(
            (vypujcka for vypujcka in self.vypujcky if vypujcka.spz == spz),
            None,
        )
        if vypujcka is None:
            raise ValueError("Toto auto není aktuálně vypůjčené.")

        auto = next(auto for auto in self.auta if auto.spz == spz)
        auto.dostupne = True
        self.vypujcky.remove(vypujcka)

        konec = datum_vraceni or date.today()
        dnu_po_terminu = max(0, (konec - vypujcka.termin_vraceni).days)
        return dnu_po_terminu * self.POKUTA_ZA_DEN

    def vypujcky_po_terminu(self, datum: Optional[date] = None) -> List[Vypujcka]:
        dnes = datum or date.today()
        return [
            vypujcka
            for vypujcka in self.vypujcky
            if vypujcka.termin_vraceni < dnes
        ]

    def ulozit_do_souboru(self, cesta: str) -> None:
        data = {
            "auta": [
                {
                    "spz": auto.spz,
                    "znacka": auto.znacka,
                    "spotreba": auto.spotreba,
                    "kapacita": auto.kapacita,
                    "palivo": auto.palivo,
                    "najeto": auto.najeto,
                    "dostupne": auto.dostupne,
                }
                for auto in self.auta
            ],
            "zakaznici": [asdict(zakaznik) for zakaznik in self.zakaznici],
            "vypujcky": [
                {
                    **asdict(vypujcka),
                    "datum_vypujceni": vypujcka.datum_vypujceni.isoformat(),
                    "termin_vraceni": vypujcka.termin_vraceni.isoformat(),
                }
                for vypujcka in self.vypujcky
            ],
        }
        with open(cesta, "w", encoding="utf-8") as soubor:
            json.dump(data, soubor, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    pujcovna = Pujcovna()
    pujcovna.pridat_auto(Auto("1CXXXXX", "Ford", 6.5, 50, "benzín", 120000))
    print("Auta v nabídce:")
    for auto in pujcovna.vyhledat_auto("Ford"):
        print(auto.spz, auto.znacka)


