# ============================================================
#  Yorman Camilo Lopez Vega
#  Problema 3 - Auditoría de Inventario Papelería "El Buen Precio"
#  Curso: Fundamentos de Programación - Código 213022
#  Universidad Nacional Abierta y a Distancia (UNAD)
# ============================================================

# ----------------------------------------------------------
# Matriz  
# ----------------------------------------------------------
inventario = [
    ["ART-001", "Cuadernos",        12, 20],
    ["ART-002", "Esferos",        5, 15],
    ["ART-003", "Resmas de Papel",  30, 25],
    ["ART-004", "Carpetas",          2, 10],
    ["ART-005", "Marcadores",        8,  8],
    ["ART-006", "Grapadora",         0,  5],
]

# ----------------------------------------------------------
# MÓDULO: calcula la cantidad exacta a pedir
# ----------------------------------------------------------
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0

# ----------------------------------------------------------
# MÓDULO: valida que un valor ingresado sea entero >= 0
# ----------------------------------------------------------
def pedir_entero(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            if valor < 0:
                print("   El stock no puede ser negativo. Intenta de nuevo.")
            else:
                return valor
        except ValueError:
            print("   Ingresa solo números enteros.")

# ----------------------------------------------------------
# MÓDULO: calcula el porcentaje de cobertura de stock
# ----------------------------------------------------------
def porcentaje_cobertura(stock_actual, stock_minimo):
    if stock_minimo == 0:
        return 100.0
    return round((stock_actual / stock_minimo) * 100, 1)

# ----------------------------------------------------------
# MENÚ PRINCIPAL
# ----------------------------------------------------------
def mostrar_menu():
    print("\n" + "=" * 55)
    print("       SISTEMA DE AUDITORÍA DE INVENTARIO")
    print("=" * 55)
    print("  1. Ver inventario actual")
    print("  2. Actualizar stock de artículos")
    print("  3. Agregar nuevo artículo")
    print("  4. Generar informe y lista de pedidos")
    print("  5. Salir")
    print("=" * 55)
    return input("  Elige una opción: ").strip()

# ----------------------------------------------------------
# OPCIÓN 1: Ver inventario
# ----------------------------------------------------------
def ver_inventario():
    print("\n" + "=" * 65)
    print("  INVENTARIO ACTUAL")
    print("=" * 65)
    print(f"  {'#':<4} {'Código':<10} {'Nombre':<22} {'Actual':>7} {'Mínimo':>7} {'%':>7}")
    print("  " + "-" * 61)
    for i, art in enumerate(inventario, 1):
        pct = porcentaje_cobertura(art[2], art[3])
        alerta = " " if art[2] < art[3] else "  "
        print(f"  {i:<4} {art[0]:<10} {art[1]:<22} {art[2]:>7} {art[3]:>7} {pct:>6}%{alerta}")
    print("=" * 65)

# ----------------------------------------------------------
# OPCIÓN 2: Actualizar stock actual
# ----------------------------------------------------------
def actualizar_stock():
    ver_inventario()
    print("\n  Ingresa el número del artículo a actualizar (0 para cancelar): ", end="")
    try:
        opcion = int(input())
    except ValueError:
        print("  Opción inválida.")
        return

    if opcion == 0:
        return
    if opcion < 1 or opcion > len(inventario):
        print("  Artículo no encontrado.")
        return

    art = inventario[opcion - 1]
    print(f"\n  Artículo: {art[1]} ({art[0]})")
    print(f"  Stock actual registrado: {art[2]}")
    nuevo = pedir_entero("  Nuevo stock actual: ")
    art[2] = nuevo
    print(f"\n   Stock de '{art[1]}' actualizado a {nuevo} unidades.")

# ----------------------------------------------------------
# OPCIÓN 3: Agregar nuevo artículo
# ----------------------------------------------------------
def agregar_articulo():
    print("\n  --- Agregar nuevo artículo ---")
    codigo = input("  Código del artículo (ej. ART-007): ").strip().upper()
    nombre = input("  Nombre del artículo: ").strip().title()
    stock_actual  = pedir_entero("  Stock actual: ")
    stock_minimo  = pedir_entero("  Stock mínimo requerido: ")
    inventario.append([codigo, nombre, stock_actual, stock_minimo])
    print(f"\n   Artículo '{nombre}' agregado correctamente.")

# ----------------------------------------------------------
# OPCIÓN 4: Informe completo y lista de pedidos
# ----------------------------------------------------------
def generar_informe():
    print("\n" + "=" * 65)
    print("       INFORME DE AUDITORÍA DE INVENTARIO")
    print("=" * 65)
    print(f"  {'Código':<10} {'Nombre':<22} {'Actual':>7} {'Mínimo':>7} {'Pedir':>7}")
    print("  " + "-" * 61)

    pedidos = []
    for art in inventario:
        pedir = calcular_cantidad_a_pedir(art[2], art[3])
        print(f"  {art[0]:<10} {art[1]:<22} {art[2]:>7} {art[3]:>7} {pedir:>7}")
        if pedir > 0:
            pedidos.append((art[0], art[1], pedir))

    print("=" * 65)

    
    total_articulos = len(inventario)
    con_faltante    = len(pedidos)
    sin_faltante    = total_articulos - con_faltante
    total_unidades  = sum(p[2] for p in pedidos)

    print("\n  RESUMEN")
    print(f"  Total de artículos      : {total_articulos}")
    print(f"  Con stock suficiente    : {sin_faltante}")
    print(f"  Con stock insuficiente  : {con_faltante}")
    print(f"  Unidades totales a pedir: {total_unidades}")

    # Lista de pedidos
    print("\n  LISTA DE PEDIDOS")
    print("  " + "-" * 45)
    if pedidos:
        for cod, nom, cantidad in pedidos:
            print(f"  → [{cod}] {nom}: solicitar {cantidad} unidades")
    else:
        print("   No se requieren pedidos. Stock completo.")
    print("=" * 65)

# ----------------------------------------------------------
# PROGRAMA PRINCIPAL
# ----------------------------------------------------------
print("\n  Bienvenido al sistema de auditoría de inventario.")
print(f"  Se cargaron {len(inventario)} artículos iniciales.")

while True:
    opcion = mostrar_menu()
    if opcion == "1":
        ver_inventario()
    elif opcion == "2":
        actualizar_stock()
    elif opcion == "3":
        agregar_articulo()
    elif opcion == "4":
        generar_informe()
    elif opcion == "5":
        print("\n  Hasta luego.\n")
        break
    else:
        print("\n  Opción no válida. Elige entre 1 y 5.")