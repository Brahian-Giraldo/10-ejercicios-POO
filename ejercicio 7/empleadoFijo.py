from empleado import Empleado

class EmpleadoFijo(Empleado):
    def __init__(self, id, salario, nombre, salarioFijo):
        super().__init__(id, salario, nombre)
        self.__salarioFijo = salarioFijo

    
    def get_salarioFijo(self):
        return self.__salarioFijo

    
    def set_salarioFijo(self, salarioFijo):
        self.__salarioFijo = salarioFijo

    
    def calcularSalario(self):
        return self.__salarioFijo

    def __str__(self):
        return (f"EmpleadoFijo | ID: {self.get_id()} | "
                f"Nombre: {self.get_nombre()} | "
                f"Salario Fijo: ${self.calcularSalario():,.2f}")