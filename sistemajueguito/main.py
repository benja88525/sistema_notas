from funciones.gestor_videojuegos import crear_videojuego
from funciones.gestor_videojuegos import listar_videojuegos
from funciones.gestor_videojuegos import calcular_antiguedad
from funciones.gestor_videojuegos import agregar_plataforma
from funciones.gestor_videojuegos import ver_plataformas


lista_videojuegos = []
opcion = ""

while opcion != "0":
    print("\nSISTEMA DE VIDEOJUEGOS")
    print("1. Crear videojuego")
    print("2. Listar videojuegos")
    print("3. Calcular antigüedad")
    print("4. Agregar plataforma a la lista")
    print("5. Ver lista de plataformas")
    print("0. Salir")

    opcion = input("Elegí una opción: ")

    if opcion == "1":
        nombre = input("Ingresá el nombre: ")
        genero = input("Ingresá el género: ")
        anio = int(input("Ingresá el año: "))

        videojuego = crear_videojuego(nombre, genero, anio)
        lista_videojuegos.append(videojuego)

    elif opcion == "2":
        listar_videojuegos(lista_videojuegos)

    elif opcion == "3":
        listar_videojuegos(lista_videojuegos)

        if len(lista_videojuegos) > 0:
            id_videojuego = int(input("Ingresá el ID del videojuego: "))

            if id_videojuego >= 0 and id_videojuego < len(lista_videojuegos):
                antiguedad = calcular_antiguedad(lista_videojuegos[id_videojuego])
                print("La antigüedad del videojuego es de", antiguedad, "años.")
            else:
                print("Ese ID no existe.")

    elif opcion == "4":
        listar_videojuegos(lista_videojuegos)

        if len(lista_videojuegos) > 0:
            id_videojuego = int(input("Ingresá el ID del videojuego: "))

            if id_videojuego >= 0 and id_videojuego < len(lista_videojuegos):
                plataforma = input("Ingresá una plataforma: ")
                agregar_plataforma(lista_videojuegos[id_videojuego], plataforma)
            else:
                print("Ese ID no existe.")

    elif opcion == "5":
        listar_videojuegos(lista_videojuegos)

        if len(lista_videojuegos) > 0:
            id_videojuego = int(input("Ingresá el ID del videojuego: "))

            if id_videojuego >= 0 and id_videojuego < len(lista_videojuegos):
                ver_plataformas(lista_videojuegos[id_videojuego])
            else:
                print("Ese ID no existe.")

    elif opcion == "0":
        print("Programa finalizado.")

    else:
        print("Opción incorrecta.")
