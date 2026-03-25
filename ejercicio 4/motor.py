class Motor:
    def __init__(self, cilindrada, tipo_combustible, potencia):
        self.cilindrada = cilindrada
        self.tipoCombustible = tipo_combustible
        self.potencia = potencia

    def __str__(self):
        return (
            f"  Cilindrada      : {self.cilindrada} cc\n"
            f"  Tipo combustible: {self.tipoCombustible}\n"
            f"  Potencia        : {self.potencia} hp"
        )