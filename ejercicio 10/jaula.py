from cuidador import Cuidador

class Jaula:
    def __init__(self, numero, capacidad, cuidador):
        self.__numero = numero
        self.__capacidad = capacidad
        self.__cuidador = cuidador   # relación con Cuidador
        self.__animales = []         # lista de Animal

    # Getters
    def get_numero(self):
        return self.__numero

    def get_capacidad(self):
        return self.__capacidad

    def get_cuidador(self):
        return self.__cuidador

    def get_animales(self):
        return self.__animales

    # Setters
    def set_numero(self, numero):
        self.__numero = numero

    def set_capacidad(self, capacidad):
        self.__capacidad = capacidad

    def set_cuidador(self, cuidador):
        self.__cuidador = cuidador

    # Métodos de gestión
    def agregar_animal(self, animal):
        if len(self.__animales) < self.__capacidad:
            self.__animales.append(animal)
            print(f"  ✔ {animal.get_nombre()} añadido a la jaula {self.__numero}.")
        else:
            print(f"  ✘ Jaula {self.__numero} llena. No se puede añadir {animal.get_nombre()}.")

    def listar_animales(self):
        if not self.__animales:
            print(f"  La jaula {self.__numero} está vacía.")
        else:
            for a in self.__animales:
                print(f"    - {a}")

    def __str__(self):
        return (f"Jaula #{self.__numero} | "
                f"Capacidad: {self.__capacidad} | "
                f"Ocupada: {len(self.__animales)} | "
                f"Cuidador: {self.__cuidador.get_nombre()}")