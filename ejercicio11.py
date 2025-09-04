# Ejercicio 11: Validador de Cédula
def validar_cedula(cedula):
    suma = 0
    for c in cedula:
        suma += int(c)
    return suma % 2 == 0

while True:
    ced = input("Ingrese su cédula: ")
    if validar_cedula(ced):
        print("Cédula válida")
        break
    else:
        print("Cédula no válida")