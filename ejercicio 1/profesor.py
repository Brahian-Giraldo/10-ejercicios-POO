from usuario import Usuario

class Profesor(Usuario):
    def __init__(self, identificacion, nombre, apellido, correo, departamento):
        super().__init__(identificacion, nombre, apellido, correo)
        self.departamento = departamento
        self.limite_libros = 5

    def get_departamento (self):
        return self.departamento

    def set_departamento(self, nuevo_departamento):
        if nuevo_departamento:
            self.departamento = nuevo_departamento
         

    def prestar_libro(self, libro):
        if len(self.libros_prestados) < self.limite_libros:
            self.libros_prestados.append(libro)
            return f"{self.nombre} ha prestado el libro: {libro}"
        else:
            return f"{self.nombre} ha alcanzado el límite de libros prestados."
        
    def mostrar_informacion(self):
        info_base = super().mostrar_informacion()
        return f"{info_base}\nDepartamento: {self.departamento}\nLimite de libros: {self.limite_libros}"