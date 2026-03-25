from animal import Animal

class Aves(Animal):
    def __init__(self, nombre, edad, especie, envergaduraAlas):
        super().__init__(nombre, edad, especie)
        self.__envergaduraAlas = envergaduraAlas

    # Getter
    def get_envergaduraAlas(self):
        return self.__envergaduraAlas

    # Setter
    def set_envergaduraAlas(self, envergaduraAlas):
        self.__envergaduraAlas = envergaduraAlas

    # Métodos sobreescritos
    def hacerSonido(self):
        return f"{self.get_nombre()} (ave) canta o chilla."

    def comer(self):
        return f"{self.get_nombre()} (ave) come semillas o insectos."

    def volar(self):
        return (f"{self.get_nombre()} vuela con una envergadura "
                f"de {self.__envergaduraAlas} cm.")

    def __str__(self):
        return (f"Ave: {self.get_nombre()} | "
                f"Especie: {self.get_especie()} | "
                f"Edad: {self.get_edad()} años | "
                f"Envergadura: {self.__envergaduraAlas} cm")