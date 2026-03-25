class Curso:
    def __init__(self, nombre, codigo, creditos):
        self.__nombre = nombre
        self.__codigo = codigo
        self.__creditos = creditos
        self.__estudiantes = []

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        self.__nombre = valor

    @property
    def codigo(self):
        return self.__codigo

    @codigo.setter
    def codigo(self, valor):
        self.__codigo = valor

    @property
    def creditos(self):
        return self.__creditos

    @creditos.setter
    def creditos(self, valor):
        self.__creditos = valor

    @property
    def estudiantes(self):
        return self.__estudiantes

    def agregar_estudiante(self, estudiante):
        if estudiante not in self.__estudiantes:
            self.__estudiantes.append(estudiante)

    def __str__(self):
        return f"[{self.__codigo}] {self.__nombre} - {self.__creditos} créditos"