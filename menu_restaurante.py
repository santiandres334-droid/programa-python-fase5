# ==========================================
# PROBLEMA 2 - MENÚ DE RESTAURANTE
# ==========================================

# MATRIZ
# [Nombre, Categoría, Precio]

productos = [
    ["Hamburguesa", "Comida", 25000],
    ["Pizza", "Comida", 32000],
    ["Gaseosa", "Bebida", 5000],
    ["Jugo Natural", "Bebida", 8000],
    ["Helado", "Postre", 12000],
    ["Pastel", "Postre", 18000]
]

# FUNCIÓN
def calcular_precio_final(categoria, precio):

    categoria_objetivo = "Comida"
    precio_minimo = 20000

    # Aplicar descuento
    if categoria == categoria_objetivo and precio > precio_minimo:

        descuento = precio * 0.15
        precio_final = precio - descuento

    else:
        precio_final = precio

    return precio_final


# SALIDA
print("PROMOCIONES DEL RESTAURANTE\n")

for producto in productos:

    nombre = producto[0]
    categoria = producto[1]
    precio = producto[2]

    precio_final = calcular_precio_final(categoria, precio)

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio Base:", precio)
    print("Precio Final:", precio_final)
    print("-----------------------------")