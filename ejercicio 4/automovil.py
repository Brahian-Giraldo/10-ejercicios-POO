from motor import Motor

class Automovil:
    def __init__(self, marca, modelo, anio, color, motor: Motor):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.color = color
        self.motor = motor

    def __str__(self):
        return (
            f"=== Automóvil ===\n"
            f"Marca : {self.marca}\n"
            f"Modelo: {self.modelo}\n"
            f"Año   : {self.anio}\n"
            f"Color : {self.color}\n"
            f"Motor :\n{self.motor}"
        )