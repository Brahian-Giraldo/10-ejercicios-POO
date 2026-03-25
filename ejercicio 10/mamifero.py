from animal import Animal

class Mamifero(Animal):
    def __init__(self, nombre, edad, especie, tipoPelaje):
        super().__init__(nombre, edad, especie)
        self.__tipoPelaje = tipoPelaje

    # Getter
    def get_tipoPelaje(self):
        return self.__tipoPelaje

    # Setter
    def set_tipoPelaje(self, tipoPelaje):
        self.__tipoPelaje = tipoPelaje

    # Métodos sobreescritos
    def hacerSonido(self):
        return f"{self.get_nombre()} (mamífero) emite un rugido o gruñido."

    def comer(self):
        return f"{self.get_nombre()} (mamífero) come carne o plantas según su dieta."

    def amamantan(self):
        return f"{self.get_nombre()} amamanta a sus crías. Pelaje: {self.__tipoPelaje}."

    def __str__(self):
        return (f"Mamífero: {self.get_nombre()} | "
                f"Especie: {self.get_especie()} | "
                f"Edad: {self.get_edad()} años | "
                f"Tipo de pelaje: {self.__tipoPelaje}")