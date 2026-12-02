# Bitácora del laboratorio

1. ¿Qué breakpoint colocaste y qué valores de `cantidad` y `_stock` observaste?
2. ¿Cuál era la condición defectuosa de `inventario_con_error.py`? ¿Por qué permitía un stock negativo?
3. ¿Cómo comprobaste que tu corrección funciona, incluido el caso límite de vender exactamente el stock?
4. Describe una prueba pytest que falló, qué significó y cómo la resolviste.
5. ¿Qué hace `from producto import Producto` y desde qué carpeta ejecutaste el programa?


# 1. use un breakpoint en la línea 11 y observe que al cumplir la condición, el stock devolvia -2.
# 2. la condición defectuosa era "cantidad >= self._stock:", porque al ser la cantidad mayor que el stock que tengo, el programa suelta un número negativo.
# 3. primero solucione el error con debug, luego use debug para reafirmar cual era la salida al principio y al iniciar el programa con la condición arreglada, la operación retornó a False.
# 4.En los pytest me costo el uso del assert, no supe donde ponerlo, lo tuve que consultar con la IA.
# 5. from producto import producto busca producto.py y accede solo a la clase producto. La carpeta con la que se ejecuto el programa fue la que se clonó del repositorio.
