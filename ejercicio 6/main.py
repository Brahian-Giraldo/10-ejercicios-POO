from circulo import Circulo
from rectangulo import Rectangulo


c = Circulo("Rojo", 5)
c.mostrarInformacion()

print()


r = Rectangulo("Azul", 4, 7)
r.mostrarInformacion()

print()


c.setColor("Verde")
c.setRadio(10)
print("Círculo actualizado:")
c.mostrarInformacion()