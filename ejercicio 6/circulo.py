from forma_geometrica import FormaGeometrica

class Circulo(FormaGeometrica):
    def __init__(self, color, radio):
        super().__init__(color)
        self.__pi = 3.14159
        self.__radio = radio

    
    def getPi(self):
        return self.__pi

    def getRadio(self):
        return self.__radio

    
    def setPi(self, pi):
        self.__pi = pi

    def setRadio(self, radio):
        if radio > 0:
            self.__radio = radio
        else:
            print("El radio debe ser mayor a 0.")

    def calcularArea(self):
        return self.__pi * self.__radio * self.__radio

    def mostrarInformacion(self):
        print("=== Círculo ===")
        print(f"Radio: {self.__radio}")
        super().mostrarInformacion()