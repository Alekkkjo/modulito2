# Ejercicio 2: Intérprete de Comandos Sencillo
while True:
    comando = input("Ingrese un comando (guardar, cargar, salir): ").lower()
    match comando:
        case "guardar":
            print("Guardando archivo...")
        case "cargar":
            print("Cargando archivo...")
        case "salir":
            print("Saliendo del programa...")
            break
        case _:
            print("Comando no válido")