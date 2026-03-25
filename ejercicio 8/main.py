from vehiculo import Vehiculo
from terrestres import Terrestres
from barcos import Barcos

if __name__ == "__main__":
    print("=== Vehículo Terrestre ===")
    auto = Terrestres(
        marca="Toyota",
        modelo="Corolla",
        capacidadPasajeros=5,
        numeroRuedas=4
    )
    print(f"Marca: {auto.getMarca()}")
    print(f"Modelo: {auto.getModelo()}")
    print(f"Capacidad de pasajeros: {auto.getCapacidadPasajeros()}")
    print(f"Número de ruedas: {auto.getNumeroRuedas()}")
    auto.mover()
    auto.frenar()

    print("\n=== Barco ===")
    barco = Barcos(
        marca="Yamaha",
        modelo="242X",
        capacidadPasajeros=12,
        tipoPropulsion="Motor a gasolina"
    )
    print(f"Marca: {barco.getMarca()}")
    print(f"Modelo: {barco.getModelo()}")
    print(f"Capacidad de pasajeros: {barco.getCapacidadPasajeros()}")
    print(f"Tipo de propulsión: {barco.getTipoPropulsion()}")
    barco.mover()
    barco.anclar()