class Cuidador:
    def __init__(self, nombre, aniosExperiencia):
        self.__nombre = nombre
        self.__aniosExperiencia = aniosExperiencia

    # Getters
    def get_nombre(self):
        return self.__nombre

    def get_aniosExperiencia(self):
        return self.__aniosExperiencia

    # Setters
    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_aniosExperiencia(self, aniosExperiencia):
        self.__aniosExperiencia = aniosExperiencia

    def __str__(self):
        return (f"Cuidador: {self.__nombre} | "
                f"Experiencia: {self.__aniosExperiencia} años")