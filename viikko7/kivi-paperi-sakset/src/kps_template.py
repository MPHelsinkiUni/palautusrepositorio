from abc import ABC, abstractmethod
from tuomari import Tuomari


class KPSTemplate(ABC):

    def pelaa(self):
        self._aloita()
        tuomari = Tuomari()

        ekan_siirto = self._ensimmaisen_siirto()
        tokan_siirto = self._toisen_siirto(ekan_siirto)

        while (
            self._onko_ok_siirto(ekan_siirto)
            and self._onko_ok_siirto(tokan_siirto)
            and tuomari.voittaja() is None
        ):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

            self._paivita(ekan_siirto)
            ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        print("Kiitos!")
        print(tuomari)
        winner = tuomari.voittaja()
        if winner == "first":
            print("Ensimmäinen pelaaja voitti!")
        elif winner == "second":
            print("Toinen pelaaja voitti!")

    def _aloita(self):
        pass

    def _paivita(self, ekan_siirto):
        pass

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    @abstractmethod
    def _toisen_siirto(self, ensimmaisen_siirto):
        raise Exception("Tämä metodi pitää korvata aliluokassa")

    def _onko_ok_siirto(self, siirto):
        return siirto == "k" or siirto == "p" or siirto == "s"