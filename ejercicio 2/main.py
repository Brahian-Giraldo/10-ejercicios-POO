from cuentaBancaria import CuentaBancaria


cuenta = CuentaBancaria(
    numero_cuenta="001-123456",
    titular="Ana García",
    saldo=1500.00,
    fecha_apertura="2024-01-15"
)


print(cuenta)
print()


cuenta.depositarDinero(500)


cuenta.retirarDinero(200)


cuenta.retirarDinero(5000)