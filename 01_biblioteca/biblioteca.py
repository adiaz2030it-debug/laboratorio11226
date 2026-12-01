
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self):
        if self._disponible:
            self._disponible = False

    def devolver(self):
        self._disponible = True

    def mostrar_info(self):
        estado = "Disponible" if self._disponible else "Prestado"
        return f"Título: {self.titulo} | Autor: {self.autor} | Estado: {estado}"



class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def buscar_por_titulo(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                return libro
        return None


if __name__ == "__main__":

    biblioteca = Biblioteca()
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
    libro2 = Libro("1984", "George Orwell", 1949)
    libro3 = Libro("El Principito", "Antoine de Saint-Exupéry", 1943)

    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.agregar_libro(libro3)

   
    print("Prueba c: Búsqueda exitosa")
    libro_encontrado = biblioteca.buscar_por_titulo("1984")
    if libro_encontrado is not None:
        print("Libro encontrado:", libro_encontrado.mostrar_info())


    print("\n Prueba d: Primer préstamo")
    libro_encontrado.prestar()
    print(libro_encontrado.mostrar_info())

    print("\n Prueba e: Intento de segundo préstamo")
    libro_encontrado.prestar()
    print(libro_encontrado.mostrar_info())

    print("\n Prueba f: Devolución")
    libro_encontrado.devolver()
    print(libro_encontrado.mostrar_info())

    print("\n Prueba g: Búsqueda de libro inexistente")
    libro_inexistente = biblioteca.buscar_por_titulo("Don Quijote de la Mancha")
    print("Resultado de búsqueda inexistente:", libro_inexistente)