class Samochod:
    def __init__(self, marka: str, model: str, zdjecie: str, przebieg: int, cena: float):
        self._marka = marka
        self.model = model
        self.__zdjecie = zdjecie
        self.__przebieg = przebieg
        self.__cena = cena

    def get_marka(self):
        return self._marka

    def set_marka(self, nowa_marka: str):
        self._marka = nowa_marka

    def get_zdjecie(self):
        return self.__zdjecie

    def set_zdjecie(self, sciezka: str):
        self.__zdjecie = sciezka

    def get_przebieg(self):
        return self.__przebieg

    def set_przebieg(self, przebieg: int):
        self.__przebieg = przebieg

    def get_cena(self):
        return self.__cena

    def set_cena(self, cena: float):
        self.__cena = cena

    def __str__(self):
        return f"Samochód: {self._marka}, {self.model}, Przebieg: {self.__przebieg} km, cena: {self.__cena} zł"