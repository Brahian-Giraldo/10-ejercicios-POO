class CuentaBancaria:
    def __init__(self, numero_cuenta, titular, saldo, fecha_apertura):
        self.__numero_cuenta = numero_cuenta
        self.__titular = titular
        self.__saldo = saldo
        self.__fecha_apertura = fecha_apertura

    def get_numero_cuenta(self):
        return self.__numero_cuenta

    def get_titular(self):
        return self.__titular

    def get_saldo(self):
        return self.__saldo

    def get_fecha_apertura(self):
        return self.__fecha_apertura


    def depositarDinero(self, monto):
        if monto > 0:
            self.__saldo += monto
            print(f"Depósito exitoso. Nuevo saldo: ${self.__saldo:.2f}")
        else:
            print("El monto a depositar debe ser mayor a 0.")

    def retirarDinero(self, monto):
        if monto <= 0:
            print("El monto a retirar debe ser mayor a 0.")
        elif monto > self.__saldo:
            print("Saldo insuficiente.")
        else:
            self.__saldo -= monto
            print(f"Retiro exitoso. Nuevo saldo: ${self.__saldo:.2f}")

    def __str__(self):
        return (
            f"=== Cuenta Bancaria ===\n"
            f"Número de cuenta : {self.__numero_cuenta}\n"
            f"Titular          : {self.__titular}\n"
            f"Saldo            : ${self.__saldo:.2f}\n"
            f"Fecha de apertura: {self.__fecha_apertura}"
        )