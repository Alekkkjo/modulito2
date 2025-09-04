# Ejercicio 5: Clasificador de Números (Par/Impar con Ternario)
num = int(input("Ingrese un número: "))
resultado = "Par" if num % 2 == 0 else "Impar"
print("El número es:", resultado)
if num % 5 == 0:
    print("Además es múltiplo de 5")