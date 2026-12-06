# -*- coding: utf-8 -*-
"""
Fase 5 - Evaluación Final POA - Fundamentos de Programación (213022)
Problema 2: Promoción en el menú de un restaurante.

Cada fila de la matriz tiene el formato:
    [Nombre del producto, Categoría, Precio base]
"""

# ---------------------------------------------------------------
# Parámetros de la promoción (definidos previamente)
# ---------------------------------------------------------------
CATEGORIA_OBJETIVO = "Platos fuertes"   # categoría que recibe la promoción
UMBRAL_PRECIO = 20000                   # el precio base debe ser MAYOR a este valor
DESCUENTO = 0.15                        # 15 %

# ---------------------------------------------------------------
# Matriz del menú: [Nombre del producto, Categoría, Precio base]
# ---------------------------------------------------------------
menu = [
    ["Bandeja paisa",        "Platos fuertes", 32000],
    ["Pechuga a la plancha", "Platos fuertes", 26000],
    ["Pasta carbonara",      "Platos fuertes", 19000],
    ["Sopa del día",         "Entradas",       12000],
    ["Ensalada César",       "Entradas",       18000],
    ["Limonada de coco",     "Bebidas",         9000],
    ["Jugo natural",         "Bebidas",         7000],
    ["Brownie con helado",   "Postres",        15000],
]


# ---------------------------------------------------------------
# Módulo (función): calcula el precio final de un producto
# ---------------------------------------------------------------
def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral):
    """Devuelve el precio final de un producto.

    Aplica un 15 % de descuento solo si la categoría del producto es la
    categoría objetivo Y su precio base es mayor al umbral. En cualquier
    otro caso se mantiene el precio base.
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base - (precio_base * DESCUENTO)
    return precio_base


# ---------------------------------------------------------------
# Programa principal: recorre la matriz y muestra el informe
# ---------------------------------------------------------------
print("=" * 66)
print("        MENÚ DEL RESTAURANTE - PROMOCIÓN DEL 15 %")
print("=" * 66)
print(f"Categoría objetivo: {CATEGORIA_OBJETIVO} | "
      f"Precio base mayor a: ${UMBRAL_PRECIO:,}")
print("-" * 66)
print(f"{'Producto':<24}{'Precio base':>14}{'Precio final':>16}  Promo")
print("-" * 66)

for fila in menu:
    nombre = fila[0]
    categoria = fila[1]
    precio_base = fila[2]

    precio_final = calcular_precio_final(precio_base, categoria,
                                         CATEGORIA_OBJETIVO, UMBRAL_PRECIO)

    if precio_final < precio_base:
        promo = "Sí"
    else:
        promo = "No"

    print(f"{nombre:<24}{'$' + format(precio_base, ',.0f'):>14}"
          f"{'$' + format(precio_final, ',.0f'):>16}  {promo}")

print("=" * 66)
