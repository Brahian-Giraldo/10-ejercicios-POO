from cliente import Cliente
from producto import Producto
from datetime import date

class Pedido:
    def __init__(self, cliente: Cliente, fecha=None):
        self.__cliente = cliente
        self.__fecha = fecha if fecha else date.today()
        self.__items = []
        self.__total = 0.0

    def getCliente(self):
        return self.__cliente

    def getFecha(self):
        return self.__fecha

    def getItems(self):
        return self.__items

    def getTotal(self):
        return self.__total

    def setCliente(self, cliente: Cliente):
        self.__cliente = cliente

    def setFecha(self, fecha):
        self.__fecha = fecha

    def agregarProducto(self, producto: Producto):
        self.__items.append(producto)
        self.__total += producto.getPrecio()

    def eliminarProducto(self, producto: Producto):
        if producto in self.__items:
            self.__items.remove(producto)
            self.__total -= producto.getPrecio()

    def __str__(self):
        resumen = (
            f"=== Pedido ===\n"
            f"Cliente: {self.__cliente.getNombre()}\n"
            f"Fecha: {self.__fecha}\n"
            f"Productos:\n"
        )
        for item in self.__items:
            resumen += f"  - {item}\n"
        resumen += f"Total: ${self.__total:.2f}"
        return resumen