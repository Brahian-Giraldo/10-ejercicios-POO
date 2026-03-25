class Empleado:
    def __init__(self, id, salario, nombre):
        self.__id = id
        self.__salario = salario
        self.__nombre = nombre

    
    def get_id(self):
        return self.__id

    def get_salario(self):
        return self.__salario

    def get_nombre(self):
        return self.__nombre

    
    def set_id(self, id):
        self.__id = id

    def set_salario(self, salario):
        self.__salario = salario

    def set_nombre(self, nombre):
        self.__nombre = nombre

    
    def calcularSalario(self):
        return self.__salario

    def __str__(self):
        return (f"Empleado | ID: {self.__id} | "
                f"Nombre: {self.__nombre} | "
                f"Salario: ${self.calcularSalario():,.2f}")