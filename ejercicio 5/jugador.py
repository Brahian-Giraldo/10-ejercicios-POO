class Jugador:
    def __init__(self, nombre, edad, posicion, numero_camiseta):
        self.__nombre = nombre
        self.__edad = edad
        self.__posicion = posicion
        self.__numeroCamiseta = numero_camiseta

    
    def getNombre(self):
        return self.__nombre

    def getEdad(self):
        return self.__edad

    def getPosicion(self):
        return self.__posicion

    def getNumeroCamiseta(self):
        return self.__numeroCamiseta

    
    def setNombre(self, nombre):
        self.__nombre = nombre

    def setEdad(self, edad):
        if edad > 0:
            self.__edad = edad
        else:
            print("La edad debe ser mayor a 0.")

    def setPosicion(self, posicion):
        self.__posicion = posicion

    def setNumeroCamiseta(self, numero_camiseta):
        if numero_camiseta > 0:
            self.__numeroCamiseta = numero_camiseta
        else:
            print("El número de camiseta debe ser mayor a 0.")

    def __str__(self):
        return (
            f"  #{self.__numeroCamiseta} {self.__nombre} "
            f"| {self.__posicion} | {self.__edad} años"
        )