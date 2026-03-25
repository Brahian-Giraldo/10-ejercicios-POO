from vehiculo import Vehiculo

class Terrestres(Vehiculo):
    def __init__(self, marca, modelo, capacidadPasajeros, numeroRuedas):
        super().__init__(marca, modelo, capacidadPasajeros)
        self.__numeroRuedas = numeroRuedas

    def getNumeroRuedas(self):
        return self.__numeroRuedas

    def setNumeroRuedas(self, numeroRuedas):
        self.__numeroRuedas = numeroRuedas

    def frenar(self):
        print(f"El vehículo terrestre {self.getMarca()} {self.getModelo()} está frenando.")