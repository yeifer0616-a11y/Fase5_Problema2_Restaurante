# Actividad 5 - Evaluación Final POA
# Problema 2: Promoción de productos de un restaurante
# Estudiante: Yerlis Mosquera Mosquera
# Programa: Ingeniería de Sistemas
# Lenguaje: Python

# Matriz de productos del restaurante
menu = [
    ["Hamburguesa Clasica", "Hamburguesas", 35000],
    ["Hamburguesa Especial", "Hamburguesas", 45000],
    ["Pizza Personal", "Pizzas", 28000],
    ["Ensalada Cesar", "Ensaladas", 22000],
    ["Pasta Alfredo", "Pastas", 32000],
    ["Perro Caliente", "Perros", 25000]
]
# Configuracion de la promocion
categoria_objetivo = "Hamburguesas"
umbral_precio = 30000
descuento = 0.15
# Funcion para calcular el precio final
def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base

    return precio_final
# Mostrar los resultados de la promocion
print("===== PROMOCION DEL RESTAURANTE =====")
print()

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Precio base: $", format(precio_base, ","))
    print("Precio final: $", format(precio_final, ",.0f"))
    print("-----------------------------------")