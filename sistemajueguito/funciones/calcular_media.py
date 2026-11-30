def crear_videojuego(nombre, genero, anio):
    videojuego = {
        "nombre": nombre,
        "genero": genero,
        "anio": anio,
        "plataformas": []
    }
    print("Videojuego creado correctamente.")
    return videojuego
def listar_videojuegos(lista):
    if len(lista) == 0:
        print("No hay videojuegos cargados.")
        return
    for i in range(len(lista)):
        videojuego = lista[i]
        print("ID:", i)
        print("Nombre:", videojuego["nombre"])
        print("Género:", videojuego["genero"])
        print("Año:", videojuego["anio"])
        print("Plataformas:", videojuego["plataformas"])
        print("--------------------")
def calcular_antiguedad(videojuego):
    anio_actual = 2026
    antiguedad = anio_actual - videojuego["anio"]
    return antiguedad
def agregar_plataforma(videojuego, plataforma):
    videojuego["plataformas"].append(plataforma)
    print("Plataforma agregada correctamente.")
def ver_plataformas(videojuego):
    if len(videojuego["plataformas"]) == 0:
        print("Este videojuego todavía no tiene plataformas cargadas.")
    else:
        print("Plataformas del videojuego:")
        for plataforma in videojuego["plataformas"]:
            print("-", plataforma)
