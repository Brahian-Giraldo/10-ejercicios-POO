class Vehiculo:
    def __init__(self, marca, modelo, capacidadPasajeros):
        self.__marca = marca
        self.__modelo = modelo
        self.__capacidadPasajeros = capacidadPasajeros

    def getMarca(self):
        return self.__marca

    def getModelo(self):
        return self.__modelo

    def getCapacidadPasajeros(self):
        return self.__capacidadPasajeros

    def setMarca(self, marca):
        self.__marca = marca

    def setModelo(self, modelo):
        self.__modelo = modelo

    def setCapacidadPasajeros(self, capacidadPasajeros):
        self.__capacidadPasajeros = capacidadPasajeros

    def mover(self):
        print(f"El vehículo {self.__marca} {self.__modelo} se está moviendo.")