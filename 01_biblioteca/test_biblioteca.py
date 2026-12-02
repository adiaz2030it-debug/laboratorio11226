"""Escribe aquí al menos 3 pruebas pytest de tu propia biblioteca.

Sugerencias: buscar título existente, rechazo de segundo préstamo,
lista de libros disponibles tras prestar uno.
"""
from biblioteca import Libro, Biblioteca


def test_buscar_titulo_existente():
    biblioteca = Biblioteca()
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
    libro2 = Libro("1984", "George Orwell", 1949)
    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)

    encontrado = biblioteca.buscar_por_titulo("1984")

    assert encontrado == libro2


def test_rechazo_segundo_prestamo():
    biblioteca = Biblioteca()
    libro1 = Libro("1984", "George Orwell", 1949)
    biblioteca.agregar_libro(libro1)

    libro1.prestar()
    assert libro1._disponible == False

    resultado = biblioteca.prestar_por_titulo("1984")
    assert resultado == False


def test_listar_disponibles_tras_prestar():
    biblioteca = Biblioteca()
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
    libro2 = Libro("1984", "George Orwell", 1949)
    libro3 = Libro("El Principito", "Antoine de Saint-Exupéry", 1943)

    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.agregar_libro(libro3)

    libro2.prestar()

    disponibles = biblioteca.listar_disponible()

    assert len(disponibles) == 2
    assert libro1 in disponibles
    assert libro3 in disponibles
    assert libro2 not in disponibles
