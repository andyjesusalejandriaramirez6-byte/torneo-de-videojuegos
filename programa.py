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


# Programa principal

jugadores = {}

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
            print("\nMódulo de equipos aún no implementado.")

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