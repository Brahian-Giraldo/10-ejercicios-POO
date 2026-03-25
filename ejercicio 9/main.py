from cliente import Cliente
from producto import Producto
from pedido import Pedido

if __name__ == "__main__":
    
    cliente = Cliente(
        nombre="Juan Pérez",
        email="juan.perez@email.com",
        telefono="3001234567"
    )
    print(cliente)

    
    producto1 = Producto(codigo="P001", nombre="Laptop",  precio=1500.00)
    producto2 = Producto(codigo="P002", nombre="Mouse",   precio=25.99)
    producto3 = Producto(codigo="P003", nombre="Teclado", precio=45.50)

    print(producto1)
    print(producto2)
    print(producto3)

    
    pedido = Pedido(cliente=cliente)
    pedido.agregarProducto(producto1)
    pedido.agregarProducto(producto2)
    pedido.agregarProducto(producto3)

    print(f"\n{pedido}")