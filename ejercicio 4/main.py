from motor import Motor
from automovil import Automovil


motor = Motor(
    cilindrada=2000,
    tipo_combustible="Gasolina",
    potencia=150
)


auto = Automovil(
    marca="Toyota",
    modelo="Corolla",
    anio=2022,
    color="Blanco",
    motor=motor
)


print(auto)