# Ejercicio 7: Combinador de Listas con zip
def combinar_listas(nombres, notas):
    diccionario = dict(zip(nombres, notas))
    for nombre, nota in diccionario.items():
        print(f"El estudiante {nombre} tiene una nota de {nota}")

nombres = ["Ana", "Luis", "Pedro"]
notas = [4.5, 3.8, 4.0]
combinar_listas(nombres, notas)