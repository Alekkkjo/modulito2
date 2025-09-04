# Ejercicio 13: Aventura de Texto Simple
estado = "inicio"
while True:
    if estado == "inicio":
        accion = input("Estás en una habitación. ¿Quieres ir al norte o al sur? ").lower()
        if accion == "norte":
            estado = "tesoro"
        elif accion == "sur":
            estado = "monstruo"
    elif estado == "tesoro":
        print("Encontraste un cofre con oro. Ganaste!")
        break
    elif estado == "monstruo":
        print("Un monstruo te atrapó. Perdiste!")
        break