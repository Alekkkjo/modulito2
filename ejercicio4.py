# Ejercicio 4: Juego Piedra, Papel o Tijeras
import random

opciones = ["piedra", "papel", "tijeras"]
jugador_victorias = 0
computadora_victorias = 0

while jugador_victorias < 3 and computadora_victorias < 3:
    jugador = input("Elige piedra, papel o tijeras: ").lower()
    computadora = random.choice(opciones)
    print("La computadora eligió:", computadora)

    if jugador == computadora:
        print("Empate")
    elif (jugador == "piedra" and computadora == "tijeras") or          (jugador == "tijeras" and computadora == "papel") or          (jugador == "papel" and computadora == "piedra"):
        print("Ganaste esta ronda!")
        jugador_victorias += 1
    else:
        print("La computadora ganó esta ronda.")
        computadora_victorias += 1

print("Marcador final:", jugador_victorias, "-", computadora_victorias)