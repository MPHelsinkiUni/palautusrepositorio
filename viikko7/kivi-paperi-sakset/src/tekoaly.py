class Tekoaly:
    def __init__(self):
        self.nollaa()

    def nollaa(self, siirto=0):
        self._siirto = siirto % 3

    def anna_siirto(self):
        self._siirto = self._siirto + 1
        self._siirto = self._siirto % 3

        if self._siirto == 0:
            return "k"
        elif self._siirto == 1:
            return "p"
        else:
            return "s"

    def aseta_siirto(self, siirto):
        # ei tehdä mitään
        pass
