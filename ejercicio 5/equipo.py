from jugador import Jugador

class Equipo:
    MAX_JUGADORES = 24

    def __init__(self, nombre, ciudad, entrenador):
        self.__nombre = nombre
        self.__ciudad = ciudad
        self.__entrenador = entrenador
        self.__jugadores = []

    
    def getNombre(self):
        return self.__nombre

    def getCiudad(self):
        return self.__ciudad

    def getEntrenador(self):
        return self.__entrenador

    def getJugadores(self):
        return self.__jugadores

    
    def setNombre(self, nombre):
        self.__nombre = nombre

    def setCiudad(self, ciudad):
        self.__ciudad = ciudad

    def setEntrenador(self, entrenador):
        self.__entrenador = entrenador

    
    def agregarJugadores(self, jugador: Jugador):
        if len(self.__jugadores) >= self.MAX_JUGADORES:
            print(f"No se puede agregar a {jugador.getNombre()}. El equipo ya tiene {self.MAX_JUGADORES} jugadores.")
        else:
            self.__jugadores.append(jugador)
            print(f"Jugador '{jugador.getNombre()}' agregado al equipo.")

    def removerJugadores(self, jugador: Jugador):
        if jugador in self.__jugadores:
            self.__jugadores.remove(jugador)
            print(f"Jugador '{jugador.getNombre()}' removido del equipo.")
        else:
            print(f"El jugador '{jugador.getNombre()}' no pertenece al equipo.")

    def mostrarPlantilla(self):
        print(f"\n=== Plantilla: {self.__nombre} ({self.__ciudad}) ===")
        print(f"Entrenador: {self.__entrenador}")
        print(f"Jugadores ({len(self.__jugadores)}/{self.MAX_JUGADORES}):")
        if self.__jugadores:
            for jugador in self.__jugadores:
                print(jugador)
        else:
            print("  Sin jugadores registrados.")