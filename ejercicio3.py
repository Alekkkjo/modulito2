# Ejercicio 3: Validador de Contraseñas
while True:
    contra = input("Cree una contraseña: ")
    if len(contra) < 8:
        print("La contraseña debe tener al menos 8 caracteres.")
    elif not any(c.isupper() for c in contra):
        print("Debe contener al menos una mayúscula.")
    elif not any(c.isdigit() for c in contra):
        print("Debe contener al menos un número.")
    else:
        print("Contraseña válida!")
        break