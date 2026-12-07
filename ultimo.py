menu = [
    ["Hamburguesa Doble", "Platos Fuertes", 28000],
    ["Papas Criollas", "Acompañamientos", 9000],
    ["Limonada de Coco", "Bebidas", 11000],
    ["Pizza Artesanal", "Platos Fuertes", 35000],
    ["Tiramisú", "Postres", 15000],
    ["Jugo Natural", "Bebidas", 8000],
]


def calcular_precio_final(
    categoria, precio_base, categoria_objetivo, umbral_precio
):
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        return precio_base * 0.85
    return precio_base


def mostrar_menu(matriz_menu):
    print("\n=== MENÚ DEL RESTAURANTE ===")
    for indice, producto in enumerate(matriz_menu, start=1):
        nombre, categoria, precio_base = producto
        print(f"{indice}. {nombre} ({categoria}) - ${precio_base:.2f}")


categoria_objetivo = "Platos Fuertes"
umbral_precio = 20000

mostrar_menu(menu)

seleccionados = []

while True:
    entrada = input(
        "\nEscoge el número del producto (o escribe '0' para terminar): "
    ).strip()

    if entrada == "0" or entrada.lower() == "fin":
        break

    if not entrada.isdigit():
        print("Por favor, ingresa un número válido.")
        continue

    opcion = int(entrada)

    if 1 <= opcion <= len(menu):
        producto_elegido = menu[opcion - 1]
        seleccionados.append(producto_elegido)
        print(f"Agregado: {producto_elegido[0]}")
    else:
        print(f"Elige un número entre 1 y {len(menu)}.")

print("\n=== RESUMEN DE PRODUCTOS SELECCIONADOS ===")
if not seleccionados:
    print("No se seleccionó ningún producto.")
else:
    for nombre, categoria, precio_base in seleccionados:
        precio_final = calcular_precio_final(
            categoria, precio_base, categoria_objetivo, umbral_precio
        )
        print(
            f"Producto: {nombre} | Precio base: {precio_base:.2f} | Precio final: {precio_final:.2f}"
        )