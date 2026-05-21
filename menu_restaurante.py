"""fase 5: Evaluación 
# matriz en el ambito de restaurantes"""

# va de este orden la matriz (Nombre del producto, Categoria, precio)
matriz = [
    ["Hamburguesa", "Comida rápida", 20000,],
    ["Pizza", "Comida rápida", 10000,],
    ["Choripan", "Comida rápida", 11000,],
    ["papas fritas", "Comida rápida", 7000,],
    ["Sopa", "Comida saludable", 8000,],
    ["Ensalada", "Comida saludable", 6000,],
    ["Pasta", "Comida italiana", 7000,],
    ["Helado", "Postre", 5000,],
]

def calcular_precio_final(categoria_producto, precio, categoria_objetivo, umbral_precio):
    """Calcula el precio final aplicando descuento si corresponde.

    Si la categoría del producto coincide con la categoría objetivo y el precio
    es mayor que el umbral, se aplica un descuento del 15%.
    """
    if categoria_producto == categoria_objetivo and precio > umbral_precio:
        return int(precio * 0.85)
    return precio

CATEGORIA_OBJETIVO = "Comida rápida"
UMBRAL_PRECIO = 5000

#Mostrar el menu con los precios
print("\n" + "="*70)
print("MENU DEL RESTAURENTE - PROMOCION DIA DE LA MADRE 15% DE DESCUENTO")
print("="*70)
print("\nCategoria promocionada: ", CATEGORIA_OBJETIVO)
print("Precio minimo: ", UMBRAL_PRECIO,"COP")
print("\n" +"-"*70)
print(f"{'Producto':<20} {'Categoria':<18} {'Precio Base':>14} {'Precio Final':>13}")
print("-"*70)

for nombre, categoria, precio_base in matriz:
    precio_final=calcular_precio_final(categoria, precio_base, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)
    print((f"{nombre:<20} {categoria:<18} {precio_base:>9} COP {precio_final:>9} COP"))

print("="*70)
