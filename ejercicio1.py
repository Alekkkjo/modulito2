# Ejercicio 1: Sistema de Precios de Entradas de Cine
edad = int(input("Ingrese su edad: "))
estudiante = input("¿Es estudiante? (si/no): ").lower()

if edad < 12:
    precio = 10000
elif edad <= 17:
    precio = 15000
else:
    precio = 20000

if estudiante == "si":
    precio = precio * 0.9

print(f"El precio de la entrada es: ${precio}")