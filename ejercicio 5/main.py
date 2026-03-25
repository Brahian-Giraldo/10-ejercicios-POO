from jugador import Jugador
from equipo import Equipo


j1 = Jugador("Carlos Pérez",   25, "Delantero",  9)
j2 = Jugador("Luis Gómez",     28, "Portero",     1)
j3 = Jugador("Mario Ruiz",     22, "Defensa",    4)


equipo = Equipo("Real Ejemplo FC", "Madrid", "Juan Torres")


equipo.agregarJugadores(j1)
equipo.agregarJugadores(j2)
equipo.agregarJugadores(j3)


equipo.mostrarPlantilla()


equipo.removerJugadores(j2)


equipo.mostrarPlantilla()