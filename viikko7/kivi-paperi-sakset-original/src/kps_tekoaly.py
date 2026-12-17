from kps_template import KPSTemplate
from tekoaly import Tekoaly


class KPSTekoaly(KPSTemplate):
    def _aloita(self):
        self._tekoaly = Tekoaly()

    def _toisen_siirto(self, _ekan_siirto):
        siirto = self._tekoaly.anna_siirto()
        print(f"Tietokone valitsi: {siirto}")
        return siirto