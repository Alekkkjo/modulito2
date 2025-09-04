# Ejercicio 10: Transposición de una Matriz
def transpuesta(matriz):
    resultado = []
    for i in range(len(matriz[0])):
        fila = []
        for j in range(len(matriz)):
            fila.append(matriz[j][i])
        resultado.append(fila)
    return resultado

matriz = [[1, 2, 3], [4, 5, 6]]
print(transpuesta(matriz))

# Con list comprehension
print([[fila[i] for fila in matriz] for i in range(len(matriz[0]))])