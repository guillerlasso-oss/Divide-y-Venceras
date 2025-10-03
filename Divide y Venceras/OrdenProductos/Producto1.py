import csv


def merge_sort(lista, key):
    if len(lista) <= 1:
        return lista

    mid = len(lista) // 2
    izquierda = merge_sort(lista[:mid], key)
    derecha = merge_sort(lista[mid:], key)

    return merge(izquierda, derecha, key)

def merge(izquierda, derecha, key):
    resultado = []
    i = j = 0

    while i < len(izquierda) and j < len(derecha):
        if key(izquierda[i]) <= key(derecha[j]):
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1

    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])
    return resultado

productos = []
with open("productos.csv", newline="", encoding="utf-8") as csvfile:
    lector = csv.DictReader(csvfile)
    for fila in lector:
        fila["precio"] = float(fila["precio"])
        fila["calificacion"] = int(fila["calificacion"])
        fila["stock"] = int(fila["stock"])
        productos.append(fila)


productos_ordenados = merge_sort(productos, key=lambda x: (-x["calificacion"], x["precio"]))


print("Los 10 mejores productos:")
for i, producto in enumerate(productos_ordenados[:10], start=1):
    print(f"{i}. {producto['nombre']} | Calificación: {producto['calificacion']} | Precio: {producto['precio']} | Stock: {producto['stock']}")

with open("productos_ordenados.csv", "w", newline="", encoding="utf-8") as csvfile:
    fieldnames = ["id", "nombre", "precio", "calificacion", "stock"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(productos_ordenados)

print("\nArchivo 'productos_ordenados.csv'")
