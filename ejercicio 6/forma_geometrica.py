class FormaGeometrica:
    def __init__(self, color):
        self.__color = color

    
    def getColor(self):
        return self.__color

    
    def setColor(self, color):
        self.__color = color

    def calcularArea(self):
        pass  

    def mostrarInformacion(self):
        print(f"Color: {self.__color}")
        print(f"Área : {self.calcularArea()}")