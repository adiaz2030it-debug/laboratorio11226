"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
from producto import Producto


class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self._productos = []

    def agregar_producto(self, producto):
        if isinstance(producto, Producto):
            self._productos.append(producto)
            return True
        return False

    def calcular_total(self):
        total = 0
        for producto in self._productos:
            total += producto.precio
        return total

    def mostrar_resumen(self):
        resumen = f"Pedido de {self.cliente}:\n"
        for producto in self._productos:
            resumen += f"- {producto.mostrar_info()}\n"
        resumen += f"Total: {self.calcular_total()}"
        return resumen
    