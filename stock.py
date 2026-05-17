# *******************************************************
# Fase 5 - Evaluación Final POA
# Estudiante: Marvin Alejandra Vergara Uribe
# Problema Seleccionado: Problema 3 - Auditoría de Inventario
# Código de curso: 213022
# *******************************************************

# Función (Módulo) para determinar la cantidad exacta a pedir
def calcular_pedido(stock_actual, stock_minimo):
    """
    Calcula la diferencia necesaria si el stock actual 
    es inferior al mínimo requerido.
    """
    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    else:
        cantidad_a_pedir = 0

    return cantidad_a_pedir


def generar_inventario_default():
    """Devuelve la matriz por defecto con al menos 5 artículos."""
    return [
        ["ART01", "Teclado Mecánico", 5, 10],
        ["ART02", "Mouse Óptico", 20, 15],
        ["ART03", "Monitor 24'", 3, 8],
        ["ART04", "Cable HDMI", 12, 10],
        ["ART05", "Auriculares", 2, 15]
    ]


def generar_lista_pedidos(inventario):
    """Genera una lista de tuplas (nombre, cantidad_a_pedir) a partir del inventario."""
    pedidos = []
    for articulo in inventario:
        nombre = articulo[1]
        actual = articulo[2]
        minimo = articulo[3]
        cantidad = calcular_pedido(actual, minimo)
        pedidos.append((nombre, cantidad))
    return pedidos


def guardar_pedidos_csv(pedidos, filename="pedidos.csv"):
    """Guarda la lista de pedidos en un archivo CSV con columnas: Nombre,Cantidad"""
    import csv

    with open(filename, mode="w", newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["Nombre", "Cantidad"])
        for nombre, cantidad in pedidos:
            writer.writerow([nombre, cantidad])


def entrada_dinamica():
    """Permite al usuario ingresar artículos desde teclado y devuelve la matriz de inventario."""
    inventario = []
    try:
        n = int(input("¿Cuántos artículos desea ingresar? "))
    except Exception:
        print("Entrada inválida. Usando inventario por defecto.")
        return generar_inventario_default()

    for i in range(n):
        codigo = input(f"Código artículo #{i+1}: ") or f"ART{i+1:02d}"
        nombre = input(f"Nombre artículo #{i+1}: ") or f"Artículo {i+1}"
        try:
            actual = int(input(f"Stock actual #{i+1}: "))
        except Exception:
            actual = 0
        try:
            minimo = int(input(f"Stock mínimo #{i+1}: "))
        except Exception:
            minimo = 0
        inventario.append([codigo, nombre, actual, minimo])

    return inventario


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Auditoría de inventario y generación de pedidos.")
    parser.add_argument('--interactive', '-i', action='store_true', help='Ingresar inventario desde teclado')
    parser.add_argument('--export', '-e', action='store_true', help='Exportar la lista de pedidos a CSV')
    parser.add_argument('--filename', '-f', default='pedidos.csv', help='Nombre del archivo CSV de salida')
    args = parser.parse_args()

    if args.interactive:
        inventario = entrada_dinamica()
    else:
        inventario = generar_inventario_default()

    pedidos = generar_lista_pedidos(inventario)

    print("-" * 40)
    print("SISTEMA DE AUDITORÍA DE INVENTARIO")
    print("-" * 40)
    print(f"{'ARTÍCULO':<20} | {'CANTIDAD A PEDIR'}")
    print("-" * 40)

    for nombre, cantidad in pedidos:
        print(f"{nombre:<20} | {cantidad} unidades")

    print("-" * 40)
    print("Auditoría finalizada con éxito.")

    if args.export:
        guardar_pedidos_csv(pedidos, args.filename)
        print(f"Lista de pedidos guardada en: {args.filename}")


# Ejecución del programa
if __name__ == "__main__":
    main()
