class Libro:
    def __ini__(self, titulo, autor, anio_publicacion, isbn, disponible):
        self.__titulo = titulo
        self.__autor = autor 
        self.__anio_publicacion = anio_publicacion
        self.__isbn = isbn 
        self.__disponible = disponible 
        self.__veces_prestado = 0 


    def __str__(self):
        return f"{self.__titulo} por {self.__autor} ({self.__anio_publicacion}) - ISBN: {self.__isbn} - {'Disponible' if self.__disponible else 'No Disponible'}"   


    def cambiar_disponibilidad(self):
        if self.__disponible:
            self.__disponible = False
            self.__veces_prestado += 1 
            return f"El libro '{self.__titulo}' Ahora esta prestado."
        else: 
            self.__disponible = True 
            return f"El libro '{self.__titulo}' Ahora esta disponible"

        def es_popular(self):
            return self.__veces_prestado > 5