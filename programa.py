def reg_jugador(jugadores):

    registro1 = {}

    while True:
        id_jugador = input("Ingrese el ID del jugador: ").strip()

        if len(id_jugador) == 0:
            print("El ID no puede estar vacío.")
            continue

        if id_jugador.isdigit() == False:
            print("El ID solo debe tener números.")
            continue

        if id_jugador in jugadores:
            print("Este ID ya está registrado. Intente con otro.")
            continue

        break

    while True:
        nickname = input("Ingrese el nickname del jugador: ").strip()

        if len(nickname) == 0:
            print("El nickname no puede estar vacío.")
            continue

        repetido = False

        for i in jugadores.values():
            if i.get("nickname").lower() == nickname.lower():
                repetido = True

        if repetido == True:
            print("Este nickname ya está registrado.")
            continue

        break

    while True:
        edad = input("Ingrese su edad: ").strip()

        if len(edad) == 0:
            print("La edad no puede estar vacía.")
            continue

        if edad.isdigit() == False:
            print("La edad solo puede tener números.")
            continue

        edad = int(edad)
        break

    while True:
        nombre = input("Ingrese los nombres del jugador: ").strip()

        espacios_nom = nombre.replace(" ", "")

        if len(nombre) == 0:
            print("El nombre no puede estar vacío.")
            continue

        if espacios_nom.isalpha() == False:
            print("El nombre solo puede tener letras.")
            continue

        break

    while True:
        apellido = input("Ingrese el apellido: ").strip()

        espacios_ape = apellido.replace(" ", "")

        if len(apellido) == 0:
            print("El apellido no puede estar vacío.")
            continue

        if espacios_ape.isalpha() == False:
            print("El apellido solo puede tener letras.")
            continue

        break

    juegos = (
        "Valorant",
        "League of Legends",
        "Dota 2",
        "Counter-Strike 2",
        "Fortnite"
    )

    while True:
        print("\n--- VIDEOJUEGOS ---")
        print("1. Valorant")
        print("2. League of Legends")
        print("3. Dota 2")
        print("4. Counter-Strike 2")
        print("5. Fortnite")

        opcion_juego = input("Seleccione un videojuego: ").strip()

        if opcion_juego.isdigit() == False:
            print("Ingrese una opción numérica.")
            continue

        opcion_juego = int(opcion_juego)

        if opcion_juego < 1 or opcion_juego > 5:
            print("Seleccione una opción entre 1 y 5.")
            continue

        juego = juegos[opcion_juego - 1]
        break

    registro1["nombre"] = nombre
    registro1["apellido"] = apellido
    registro1["nickname"] = nickname
    registro1["edad"] = edad
    registro1["juego"] = juego

    jugadores[id_jugador] = registro1

    print(f"\n¡Jugador {nickname} registrado con éxito!")


def listar_jug(jugadores):

    print("\n--- LISTA DE JUGADORES REGISTRADOS ---")

    print("ID | Nickname | Nombres | Apellidos | Edad | Videojuego")
    print("-------------------------------------------------------------")

    for key, valor in jugadores.items():
        print(
            f"{key} | "
            f"{valor['nickname']} | "
            f"{valor['nombre']} | "
            f"{valor['apellido']} | "
            f"{valor['edad']} | "
            f"{valor['juego']}"
        )

    print("-------------------------------------------------------------")


def registrar_equipo(equipos, jugadores):

    if len(jugadores) == 0:
        print("\nPrimero debe registrar un jugador.")
        return

    while True:
        cod_equipo = input("Código: ").strip()

        if len(cod_equipo) == 0:
            print("Código vacío.")
            continue

        if cod_equipo in equipos:
            print("Código repetido.")
            continue

        break

    while True:
        nombre = input("Nombre: ").strip()

        if len(nombre) == 0:
            print("Nombre vacío.")
            continue

        break

    while True:
        id_capitan = input("ID del capitán: ").strip()

        if len(id_capitan) == 0:
            print("ID vacío.")
            continue

        if id_capitan.isdigit() == False:
            print("Solo números.")
            continue

        if id_capitan not in jugadores:
            print("Jugador no existe.")
            continue

        break

    jugadores_equipo = []
    jugadores_equipo.append(id_capitan)

    equipos[cod_equipo] = {
        "nombre": nombre,
        "capitan": id_capitan,
        "jugadores": jugadores_equipo
    }

    print("\nEquipo registrado.")


def agregar_jugador(equipos, jugadores):

    if len(equipos) == 0:
        print("\nNo hay equipos.")
        return

    while True:
        cod_equipo = input("Código del equipo: ").strip()

        if len(cod_equipo) == 0:
            print("Código vacío.")
            continue

        if cod_equipo not in equipos:
            print("Equipo no existe.")
            continue

        break

    while True:
        id_jugador = input("ID del jugador: ").strip()

        if len(id_jugador) == 0:
            print("ID vacío.")
            continue

        if id_jugador.isdigit() == False:
            print("Solo números.")
            continue

        if id_jugador not in jugadores:
            print("Jugador no existe.")
            continue

        repetido = False

        for id_miembro in equipos[cod_equipo]["jugadores"]:
            if id_miembro == id_jugador:
                repetido = True

        if repetido == True:
            print("Jugador repetido.")
            continue

        break

    equipos[cod_equipo]["jugadores"].append(id_jugador)

    print("\nJugador agregado.")


def ver_equipos(equipos, jugadores):

    if len(equipos) == 0:
        print("\nNo hay equipos.")
        return

    print("\n--- EQUIPOS ---")

    for cod_equipo, equipo in equipos.items():

        print("\nCódigo:", cod_equipo)
        print("Nombre:", equipo["nombre"])
        print(
            "Capitán:",
            jugadores[equipo["capitan"]]["nickname"]
        )

        print("Jugadores:")

        for id_miembro in equipo["jugadores"]:
            print("-", jugadores[id_miembro]["nickname"])


def menu_equipos(equipos, jugadores):

    while True:

        print("\n====================================")
        print("           MENÚ DE EQUIPOS")
        print("====================================")
        print("1. Registrar equipo")
        print("2. Agregar jugador")
        print("3. Ver equipos")
        print("4. Volver")
        print("====================================")

        opcion = input("Seleccione una opción (1-4): ").strip()

        if opcion.isdigit() == False:
            print("Ingrese una opción numérica.")
            continue

        opcion = int(opcion)

        if opcion < 1 or opcion > 4:
            print("Seleccione una opción entre 1 y 4.")
            continue

        match opcion:

            case 1:
                registrar_equipo(equipos, jugadores)

            case 2:
                agregar_jugador(equipos, jugadores)

            case 3:
                ver_equipos(equipos, jugadores)

            case 4:
                break


# Programa principal

jugadores = {}
equipos = {}

while True:

    while True:
        print("\n====================================")
        print("      TORNEO DE VIDEOJUEGOS")
        print("====================================")
        print("1. Registrar jugador")
        print("2. Registrar equipo")
        print("3. Inscribir participante")
        print("4. Ver jugadores registrados")
        print("5. Registrar partida")
        print("6. Registrar resultado")
        print("7. Ver partidas")
        print("8. Ver ranking")
        print("9. Ver reportes")
        print("10. Salir")
        print("====================================")

        opcion = input("Seleccione una opción (1-10): ").strip()

        if opcion.isdigit() == False:
            print("Ingrese una opción numérica.")
            continue

        opcion = int(opcion)

        if opcion >= 1 and opcion <= 10:
            break

        print("Seleccione una opción entre 1 y 10.")

    match opcion:

        case 1:
            reg_jugador(jugadores)

        case 2:
            menu_equipos(equipos, jugadores)

        case 3:
            print("\nMódulo de inscripción aún no implementado.")

        case 4:
            if len(jugadores) > 0:
                listar_jug(jugadores)
            else:
                print("\nPrimero debe registrar un jugador.")

        case 5:
            print("\nMódulo de partidas aún no implementado.")

        case 6:
            print("\nMódulo de resultados aún no implementado.")

        case 7:
            print("\nMódulo para ver partidas aún no implementado.")

        case 8:
            print("\nMódulo de ranking aún no implementado.")

        case 9:
            print("\nMódulo de reportes aún no implementado.")

        case 10:
            print("\nPrograma finalizado.")
            break