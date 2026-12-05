# Fase 5 - Problema 3: Reabastecimiento de inventario

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reporte(inventario):
    print("REPORTE DE REABASTECIMIENTO")
    for codigo, nombre, stock_actual, stock_minimo in inventario:
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre}: pedir {cantidad} unidades")


if __name__ == "__main__":
    # Cada fila guarda: código, nombre, stock actual y stock mínimo.
    inventario = [
        ["A01", "Arroz", 6, 8],
        ["A02", "Leche", 8, 8],
        ["A03", "Pan", 10, 8],
        ["A04", "Huevos", 0, 12],
        ["A05", "Aceite", 6, 10],
    ]
    mostrar_reporte(inventario)
