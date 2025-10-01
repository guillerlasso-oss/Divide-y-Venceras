def merge_sort(tareas):
    if len(tareas) <= 1:
        return tareas
    
    mid = len(tareas) //2
    left = merge_sort(tareas[:mid])
    right = merge_sort(tareas[mid:])
    
    return merge(left, right)

def merge(left, right):
    resultado = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left [i] ["prioridad"] < right [j] ["prioridad"]:
            resultado.append(left[i])
            i += 1
        elif left[i] ["prioridad"] > right[j] ["prioridad"]:
            resultado.append(right[j])
            j += 1
        else:
            if left[i] ["tiempo"] <= right [j] ["tiempo"]:
                resultado.append(left[i])
                i += 1
            else:
                resultado.append(right[j])
                j += 1

    resultado.extend(left[i:])
    resultado.extend(right[j:])

    return resultado

tareas = [
    {"nombre": "tarea A", "prioridad": 2, "tiempo": 5},
    {"nombre": "tarea B", "prioridad": 1, "tiempo": 3},
    {"nombre": "tarea C", "prioridad": 1, "tiempo": 6},
    {"nombre": "tarea D", "prioridad": 3, "tiempo": 2},
    ]

ordenadas = merge_sort(tareas)
for t in ordenadas:
    print(t)
