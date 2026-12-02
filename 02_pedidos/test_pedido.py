"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
from producto import Producto
from pedido import Pedido


def test_total_dos_productos():
    pedido = Pedido("Carlos")
    producto1 = Producto("Teclado", 50)
    producto2 = Producto("Monitor", 200)

    pedido.agregar_producto(producto1)
    pedido.agregar_producto(producto2)

    assert pedido.calcular_total() == 250


def test_pedido_vacio():
    pedido = Pedido("Lucía")

    assert pedido.calcular_total() == 0


def test_rechazo_tipo_incorrecto():
    pedido = Pedido("Pedro")

    resultado = pedido.agregar_producto("Esto no es un producto")

    assert resultado == False
    assert len(pedido._productos) == 0