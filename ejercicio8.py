# Ejercicio 8: Filtrado de Datos con List Comprehensions
numeros = [-5, 10, -15, 20, -25, 30]

positivos = [n for n in numeros if n > 0]
cuadrados = [n**2 for n in numeros]
signos = ["positivo" if n > 0 else "negativo" for n in numeros]

print(positivos)
print(cuadrados)
print(signos)