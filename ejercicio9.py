# Ejercicio 9: Transformación de Datos con Dictionary Comprehensions
productos = [{"nombre": "Camisa", "precio": 50000}, {"nombre": "Pantalón", "precio": 80000}]

con_iva = {p["nombre"]: p["precio"] * 1.19 for p in productos}
print(con_iva)