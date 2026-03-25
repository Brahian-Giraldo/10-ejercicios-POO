from usuario import Usuario

class Estudiante(Usuario):
    def __init__(self, identificacion, nombre, apellido, correo, carrera):
        super().__init__(identificacion, nombre, apellido, correo)
        self.carrera = carrera
        self.limite_libros = 3
        
    
    def get_carrera (self):
        return self.carrera
    
    def set_carrera(self, nueva_carrera):
        if nueva_carrera:
            self.carrera = nueva_carrera

    def prestar_libro(self, libro):
        if len(self.libros_prestados) < self.limite_libros:
            self.libros_prestados.append(libro)
            return f"{self.nombre} ha prestado el libro: {libro}"
        else:
            return f"{self.nombre} ha alcanzado el límite de libros prestados." 


    def mostrar_informacion(self):
        info_base = super().mostrar_informacion()
        return f"{info_base}\nCarrera: {self.carrera}\nLimite de libros: {self.limite_libros}"  