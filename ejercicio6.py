# Ejercicio 6: Analizador de Posiciones de Letras con enumerate
def encontrar_indices(frase, letra):
    indices = []
    for i, c in enumerate(frase):
        if c == letra:
            indices.append(i)
    return indices

print(encontrar_indices("Hola SENA", "a"))