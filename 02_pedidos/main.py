"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
from producto import Producto
from pedido import Pedido


if __name__ == "__main__":
    producto1 = Producto("Laptop", 1200)
    producto2 = Producto("Mouse", 25)

    pedido = Pedido("Ana")
    pedido.agregar_producto(producto1)
    pedido.agregar_producto(producto2)

    print("Total del pedido:", pedido.calcular_total())
    print()
    print(pedido.mostrar_resumen())