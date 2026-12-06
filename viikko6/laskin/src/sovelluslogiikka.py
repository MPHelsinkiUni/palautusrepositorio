class Sovelluslogiikka:
    def __init__(self, arvo=0):
        self._arvo = arvo
        self._arvolista = [arvo]

    def miinus(self, operandi):
        self._arvo = self._arvo - operandi
        self._arvolista.append(self._arvo)

    def plus(self, operandi):
        self._arvo = self._arvo + operandi
        self._arvolista.append(self._arvo)

    def nollaa(self):
        self._arvo = 0
        self._arvolista.append(self._arvo)

    def aseta_arvo(self, arvo):
        self._arvo = arvo
        self._arvolista.append(self._arvo)
        
    def kumoa(self):
        if len(self._arvolista) > 1:
            self._arvolista.pop()
            self._arvo = self._arvolista[-1]

    def arvo(self):
        return self._arvo

    def edellinen_arvo(self):
        if len(self._arvolista) > 1:
            return self._arvolista[-2]
        return self._arvo
