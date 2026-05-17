Proyecto: Auditoría de Inventario
===============================

Descripción
-----------
Este proyecto implementa una herramienta para auditar inventario y generar una lista de pedidos con la cantidad exacta a solicitar cuando el stock actual es inferior al stock mínimo requerido.

Qué se implementó
------------------
- Función principal de cálculo:
  - `calcular_pedido(stock_actual, stock_minimo)`: devuelve la diferencia (stock_minimo - stock_actual) si el stock actual es menor; devuelve 0 en caso contrario.

- Módulos y utilidades añadidas en [stock.py](stock.py):
  - `generar_inventario_default()` — matriz por defecto con 5 artículos.
  - `generar_lista_pedidos(inventario)` — devuelve una lista de tuplas `(nombre, cantidad)` lista para mostrar o exportar.
  - `guardar_pedidos_csv(pedidos, filename='pedidos.csv')` — exporta la lista de pedidos a un archivo CSV.
  - `entrada_dinamica()` — permite ingresar artículos desde teclado (modo interactivo).
  - `main()` — agrega interfaz de línea de comandos con opciones `--interactive` y `--export`.

Archivos importantes
-------------------
- Código principal: [stock.py](stock.py)
- Tests unitarios: [tests/test_stock.py](tests/test_stock.py)

Cómo usar
---------
- Ejecutar la auditoría con el inventario por defecto:

```bash
python stock.py
```

- Ejecutar en modo interactivo (ingresar artículos por teclado):

```bash
python stock.py --interactive
```

- Ejecutar y exportar la lista de pedidos a CSV (por ejemplo `pedidos.csv`):

```bash
python stock.py --export --filename pedidos.csv
```

- Ejecutar las pruebas unitarias:

```bash
python -m unittest tests.test_stock -v
```

Formato de la matriz de inventario
----------------------------------
Cada artículo en la matriz tiene el formato: `[Código, Nombre, Stock Actual, Stock Mínimo]`.
Ejemplo (valor por defecto):

```py
["ART01", "Teclado Mecánico", 5, 10]
```

Salida
------
El programa imprime una tabla con el nombre del artículo y la cantidad exacta a pedir, por ejemplo:

----------------------------------------
SISTEMA DE AUDITORÍA DE INVENTARIO
----------------------------------------
ARTÍCULO             | CANTIDAD A PEDIR
----------------------------------------
Teclado Mecánico     | 5 unidades
Mouse Óptico         | 0 unidades
... 
----------------------------------------

Notas y próximas mejoras posibles
---------------------------------
- Ajustar el ancho de la columna de `ARTÍCULO` si se requiere más espacio (actualmente 20 caracteres).
- Añadir validación más estricta en la entrada interactiva (evitar entradas no numéricas).
- Guardar CSV en una carpeta específica o incluir fecha en el nombre del archivo.

Contacto
--------
Cambios realizados por: Marvin Alejandra Vergara Uribe

Fecha de la última actualización: 17 de mayo de 2026
