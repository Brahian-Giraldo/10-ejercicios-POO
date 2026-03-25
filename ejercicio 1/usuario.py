class Usuario:
    def __init__(self, identificacion, nombre, apellido, correo):
        self.identificacion = identificacion
        self.nombre = nombre
        self.apellido = apellido
        self.correo = correo
        self.libros_prestados = []



    def __str__ (self):
        return f"{self.nombre} {self.apellido}" + "\n" + "ID: " + str(self.identificacion) + "\n" + "Correo: " + self.correo + "\n" + "Libros Prestados: " + str(len(self.libros_prestados)) 


    def anexar_libro(self, libro):
        self.libros_prestados.append(libro)
        return f"Libro '{libro}' agregado a los libros prestados de {self.nombre}"

    def quitar_libro(self, libro):
        if libro in self.libros_prestados:
            self.libros_prestados.remove(libro)
            return f"Libro '{libro}' removido de los libros prestados de {self.nombre}"
        else:
            return f"El libro '{libro}' no se encuentra en los libros prestados de {self.nombre}"
        

    def quitar_todos_libros (self):
        self.libros_prestados.clear()
        return f"Todos los libros prestados de '{self.nombre}' han sido removidos"



    def get_identificacion (self):
        return self.identificacion

    def set_identificacion (self, nueva_identificacion):
        if nueva_identificacion:
            self.identificacion = nueva_identificacion

    def get_nombre (self):
        return self.nombre

    def set_nombre(self, nuevo_nombre):
        if nuevo_nombre:
            self.nombre = nuevo_nombre 

    def get_apellido (self):
        return self.apellido

    def set_apellido(self, nuevo_apellido):
        if nuevo_apellido:
            self.apellido = nuevo_apellido 

    def get_correo (self):
            return self.correo      

    def set_correo(self, nuevo_correo):
        self.correo = nuevo_correo  