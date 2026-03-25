from vehiculo import Vehiculo

class Barcos(Vehiculo):
    def __init__(self, marca, modelo, capacidadPasajeros, tipoPropulsion):
        super().__init__(marca, modelo, capacidadPasajeros)
        self.__tipoPropulsion = tipoPropulsion

    def getTipoPropulsion(self):
        return self.__tipoPropulsion

    def setTipoPropulsion(self, tipoPropulsion):
        self.__tipoPropulsion = tipoPropulsion

    def anclar(self):
        print(f"El barco {self.getMarca()} {self.getModelo()} está anclando.")