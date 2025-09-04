# Ejercicio 14: Juego del Ahorcado
import random

palabras = ["python", "sena", "programacion"]
palabra = random.choice(palabras)
vidas = 6
letras_intentadas = []
tablero = ["_"] * len(palabra)

while vidas > 0 and "_" in tablero:
    print(" ".join(tablero))
    letra = input("Ingresa una letra: ").lower()
    if len(letra) != 1 or letra in letras_intentadas:
        print("Entrada no válida o ya usada")
        continue
    letras_intentadas.append(letra)
    if letra in palabra:
        for i, c in enumerate(palabra):
            if c == letra:
                tablero[i] = letra
    else:
        vidas -= 1
        print("Letra incorrecta. Te quedan", vidas, "vidas.")

if "_" not in tablero:
    print("Ganaste! La palabra era:", palabra)
else:
    print("Perdiste! La palabra era:", palabra)