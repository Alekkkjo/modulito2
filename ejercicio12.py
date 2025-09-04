# Ejercicio 12: Simulador de Lanzamiento de Dados
import random

frecuencias = {}
for _ in range(10000):
    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)
    suma = dado1 + dado2
    frecuencias[suma] = frecuencias.get(suma, 0) + 1

for suma, freq in frecuencias.items():
    print(f"La suma {suma} salió {freq} veces")