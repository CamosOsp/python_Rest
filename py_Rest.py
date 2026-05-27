# Matriz del menú:
# [Nombre del Producto, Categoría, Precio Base]

MENU = [
    ["Hamburguesa BBQ", "Comida Rápida", 28000],
    ["Pizza Hawaiana", "Comida Rápida", 35000],
    ["Ensalada César", "Saludable", 22000],
    ["Salmón Grillado", "Mariscos", 52000],
    ["Pasta Alfredo", "Italiana", 31000],
    ["Jugo Natural", "Bebidas", 12000]
]

# Configuración de la promoción
CATEGORIA_OBJETIVO = "Comida Rápida"
UMBRAL_PRECIO = 30000
DESCUENTO = 0.15


# Función para calcular el precio final
def calcular_precio_final(categoria, precio_base):
    
    # Verifica si cumple las condiciones
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        precio_final = precio_base - (precio_base * DESCUENTO)
    else:
        precio_final = precio_base

    return precio_final


# Mostrar resultados
print("=== MENÚ DEL RESTAURANTE ===\n")

for producto in MENU:
    
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Llamado a la función
    precio_final = calcular_precio_final(categoria, precio_base)

    # Mostrar información
    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio Base: ${precio_base}")
    print(f"Precio Final: ${precio_final:.0f}")
    print("-" * 40)