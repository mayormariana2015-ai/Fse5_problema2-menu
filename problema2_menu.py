DESCUENTO = 0.15
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PRECIO = 25000

menu = [
    ["Platos típicos", "Platos fuertes", 37000],
    ["Crema de pesacado", "Entradas", 18000],
    ["Jugo de Mora", "Bebidas", 12000],
    ["Costilla ahumada", "Platos fuertes", 35000],
    ["Torta fría", "Postres", 16000],
    ["Limonada de cereza", "Bebidas", 11000],
]


def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral, descuento):
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base * (1 - descuento)
    return precio_base


def mostrar_menu(matriz_menu, categoria_objetivo, umbral, descuento):
    for item in matriz_menu:
        nombre = item[0]
        categoria = item[1]
        precio_base = item[2]
        precio_final = calcular_precio_final(
            precio_base, categoria, categoria_objetivo, umbral, descuento
        )
        print(
            f"Producto: {nombre} | Precio base: {precio_base:.0f} | Precio final: {precio_final:.0f}"
        )


mostrar_menu(menu, CATEGORIA_OBJETIVO, UMBRAL_PRECIO, DESCUENTO) 