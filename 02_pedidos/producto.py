"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        if precio > 0:
            self.precio = precio
        else:
            self.precio = 0

    def mostrar_info(self):
        return f"Producto: {self.nombre} | Precio: {self.precio}"
    