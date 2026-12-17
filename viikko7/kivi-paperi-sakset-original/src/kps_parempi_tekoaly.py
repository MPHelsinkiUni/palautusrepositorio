from kps_template import KPSTemplate
from tekoaly_parannettu import TekoalyParannettu


class KPSParempiTekoaly(KPSTemplate):
    def _aloita(self):
        self._tekoaly = TekoalyParannettu(10)

    def _toinen_siirto(self, _ekan_siirto):
        siirto = self._tekoaly.anna_siirto()
        print(f"Tietokone valitsi: {siirto}")
        return siirto

    def _paivita(self, ekan_siirto):
        self._tekoaly.aseta_siirto(ekan_siirto)