CATEGORIA_DESCUENTO = "Plato Principal"
UMBRAL_PRECIO = 20000
PORCENTAJE_DESCUENTO = 0.15

menu = [
    ["Bandeja Paisa",      "Plato Principal", 35000],
    ["Ajiaco Bogotano",    "Plato Principal", 28000],
    ["Empanadas de Pipian","Entrada",         12000],
    ["Limonada de Coco",   "Bebida",          8000],
    ["Arroz con Leche",    "Postre",          9500],
    ["Sancocho de Gallina","Plato Principal", 22000],
    ["Patacones con Hogao","Entrada",         11000],
    ["Jugo de Maracuya",   "Bebida",          7500],
]


def calcular_precio_final(categoria, precio_base):
    if categoria == CATEGORIA_DESCUENTO and precio_base > UMBRAL_PRECIO:
        precio_final = precio_base - (precio_base * PORCENTAJE_DESCUENTO)
    else:
        precio_final = precio_base
    return precio_final


def mostrar_encabezado():
    print("=" * 70)
    print(" SISTEMA DE GESTION DE PRECIOS - RESTAURANTE EL BUEN SABOR")
    print("=" * 70)
    print(
        f"{'Producto':<25} {'Categoria':<18} {'Precio Base':>12} {'Precio Final':>12}"
    )
    print("-" * 70)


def mostrar_producto(nombre, categoria, precio_base, precio_final):
    print(
        f"{nombre:<25} {categoria:<18} ${precio_base:>10,.0f} ${precio_final:>10,.0f}"
    )


def mostrar_pie():
    print("=" * 70)
    print(f"  Descuento aplicado: {int(PORCENTAJE_DESCUENTO * 100)}% a '{CATEGORIA_DESCUENTO}' con precio base > ${UMBRAL_PRECIO:,}")
    print("=" * 70)


def recorrer_menu(matriz):
    mostrar_encabezado()
    for fila in matriz:
        nombre     = fila[0]
        categoria  = fila[1]
        precio_base = fila[2]
        precio_final = calcular_precio_final(categoria, precio_base)
        mostrar_producto(nombre, categoria, precio_base, precio_final)
    mostrar_pie()


def main():
    recorrer_menu(menu)


main()
