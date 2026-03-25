class Cliente:
    def __init__(self, nombre, email, telefono):
        self.__nombre = nombre
        self.__email = email
        self.__telefono = telefono

    def getNombre(self):
        return self.__nombre

    def getEmail(self):
        return self.__email

    def getTelefono(self):
        return self.__telefono

    def setNombre(self, nombre):
        self.__nombre = nombre

    def setEmail(self, email):
        self.__email = email

    def setTelefono(self, telefono):
        self.__telefono = telefono

    def __str__(self):
        return f"Cliente: {self.__nombre} | Email: {self.__email} | Teléfono: {self.__telefono}"