from forma_geometrica import FormaGeometrica

class Rectangulo(FormaGeometrica):
    def __init__(self, color, base, altura):
        super().__init__(color)
        self.__base = base
        self.__altura = altura

    
    def getBase(self):
        return self.__base

    def getAltura(self):
        return self.__altura

    
    def setBase(self, base):
        if base > 0:
            self.__base = base
        else:
            print("La base debe ser mayor a 0.")

    def setAltura(self, altura):
        if altura > 0:
            self.__altura = altura
        else:
            print("La altura debe ser mayor a 0.")

    def calcularArea(self):
        return self.__base * self.__altura

    def mostrarInformacion(self):
        print("=== Rectángulo ===")
        print(f"Base  : {self.__base}")
        print(f"Altura: {self.__altura}")
        super().mostrarInformacion()