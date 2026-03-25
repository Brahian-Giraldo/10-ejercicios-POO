class Estudiante:
    def __init__(self, nombre, codigo, carrera):
        self.__nombre = nombre
        self.__codigo = codigo
        self.__carrera = carrera
        self.__cursos = []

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
    def carrera(self):
        return self.__carrera

    @carrera.setter
    def carrera(self, valor):
        self.__carrera = valor

    @property
    def cursos(self):
        return self.__cursos

    def matricular_curso(self, curso):
        self.__cursos.append(curso)
        curso.agregar_estudiante(self)

    def __str__(self):
        return f"[{self.__codigo}] {self.__nombre} - {self.__carrera}"