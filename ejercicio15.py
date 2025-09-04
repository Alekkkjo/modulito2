# Ejercicio 15: Batalla Naval Simplificada
import random

tablero = [["~"] * 5 for _ in range(5)]
fila = random.randint(0, 4)
col = random.randint(0, 2)
for i in range(3):
    tablero[fila][col + i] = "B"

turnos = 10
for t in range(turnos):
    print("Turno", t + 1)
    fila_in = int(input("Ingresa fila (0-4): "))
    col_in = int(input("Ingresa columna (0-4): "))
    if tablero[fila_in][col_in] == "B":
        tablero[fila_in][col_in] = "X"
        print("Tocado!")
        if all(c != "B" for row in tablero for c in row):
            print("Hundiste el barco! Ganaste!")
            break
    else:
        print("Agua!")
else:
    print("Perdiste! No hundiste el barco.")