from empleado import Empleado

class Contratista(Empleado):
    def __init__(self, id, salario, nombre, tarifaHora, horasTrabajadas):
        super().__init__(id, salario, nombre)
        self.__tarifaHora = tarifaHora
        self.__horasTrabajadas = horasTrabajadas

    
    def get_tarifaHora(self):
        return self.__tarifaHora

    def get_horasTrabajadas(self):
        return self.__horasTrabajadas

    
    def set_tarifaHora(self, tarifaHora):
        self.__tarifaHora = tarifaHora

    def set_horasTrabajadas(self, horasTrabajadas):
        self.__horasTrabajadas = horasTrabajadas

    
    def calcularSalario(self):
        return self.__tarifaHora * self.__horasTrabajadas

    def __str__(self):
        return (f"Contratista  | ID: {self.get_id()} | "
                f"Nombre: {self.get_nombre()} | "
                f"Tarifa/Hora: ${self.__tarifaHora:,.2f} | "
                f"Horas: {self.__horasTrabajadas} | "
                f"Salario Total: ${self.calcularSalario():,.2f}")