# SISTEMA DE GESTION DE TORNEO DE VIDEOJUEGOS
# Trabajo Parcial - Version sin POO
# Nomenclatura: snake_case
# Sistema de puntos propuesto: victoria 3, empate 1, derrota 0

PUNTOS = (3, 1, 0)
CATEGORIAS = ("Valorant", "League of Legends", "Dota 2", "Counter-Strike 2", "Fortnite")

jugadores = {}
equipos = {}
insc_jug = []
insc_eq = []
partidas = []


def leer_txt(mensaje):
    while True:
        dato = input(mensaje)
        if dato != "":
            return dato
        print("El dato no puede estar vacio.\n")


def leer_ent(mensaje):
    while True:
        try:
            num = int(input(mensaje))
            if num >= 0:
                return num
            print("Ingrese un numero mayor o igual a 0.\n")
        except ValueError:
            print("Ingrese un numero entero valido.\n")


def elegir_cat():
    print("\n--- CATEGORIAS DISPONIBLES ---")

    for i in range(len(CATEGORIAS)):
        print(i + 1, ".", CATEGORIAS[i])

    while True:
        try:
            op = int(input("Seleccione una categoria: "))

            if op >= 1 and op <= len(CATEGORIAS):
                return CATEGORIAS[op - 1]

            print("Opcion fuera de rango.\n")

        except ValueError:
            print("Debe ingresar un numero.\n")


def buscar_nick(nick):
    for cod in jugadores:
        if jugadores[cod]["nick"].lower() == nick.lower():
            return True
    return False


def reg_jugador():
    print("\n--- REGISTRAR JUGADOR ---")

    while True:
        cod = leer_txt("ID o codigo del jugador: ")
        if cod in jugadores:
            print("Ese ID ya esta registrado.\n")
        else:
            break

    while True:
        nick = leer_txt("Nickname: ")
        if buscar_nick(nick):
            print("Ese nickname ya esta registrado.\n")
        else:
            break

    nombres = leer_txt("Nombres: ")
    apellidos = leer_txt("Apellidos: ")

    while True:
        edad = leer_ent("Edad: ")
        if edad > 0:
            break
        else:
            print("La edad debe ser mayor que 0.\n")

    categoria = elegir_cat()

    jugadores[cod] = {
        "nombres": nombres,
        "apellidos": apellidos,
        "nick": nick,
        "edad": edad,
        "categoria": categoria,
        "pts": 0,
        "vic": 0,
        "emp": 0,
        "der": 0,
        "pj": 0
    }

    print("\nJugador registrado correctamente.\n")


def listar_jug():
    print("\n--- JUGADORES REGISTRADOS ---")

    if len(jugadores) == 0:
        print("No hay jugadores registrados.\n")
        return

    for cod in jugadores:
        jug = jugadores[cod]
        print(
            "ID:", cod,
            "| Nick:", jug["nick"],
            "| Nombre:", jug["nombres"], jug["apellidos"],
            "| Edad:", jug["edad"],
            "| Categoria:", jug["categoria"],"\n"
        )
   


def reg_equipo():
    print("\n--- REGISTRAR EQUIPO ---")

    if len(jugadores) == 0:
        print("Primero debe registrar jugadores.\n")
        return

    while True:
        cod = leer_txt("Codigo del equipo: ")

        if cod in equipos:
            print("Ese codigo de equipo ya existe.\n")
        else:
            break

    nombre = leer_txt("Nombre del equipo: ")

    listar_jug()

    while True:
        cant = leer_ent("Cantidad de jugadores del equipo: ")

        if cant < 1:
            print("El equipo debe tener al menos un jugador.\n")
        elif cant > len(jugadores):
            print("No hay suficientes jugadores registrados.\n")
        else:
            break

    miembros = []

    while len(miembros) < cant:
        cod_jug = leer_txt("ID del jugador a agregar: ")

        if cod_jug not in jugadores:
            print("Ese jugador no existe.\n")
        elif cod_jug in miembros:
            print("Ese jugador ya esta dentro del equipo.\n")
        else:
            miembros.append(cod_jug)
            print("Jugador agregado.\n")

    print("\nJugadores seleccionados:")

    for i in miembros:
        print("-", i, "|", jugadores[i]["nick"])

    while True:
        capitan = leer_txt("ID del jugador que sera capitan: ")

        if capitan in miembros:
            break

        print("El capitan debe pertenecer al equipo.\n")

    equipos[cod] = {
        "nombre": nombre,
        "capitan": capitan,
        "miembros": miembros,
        "pts": 0,
        "vic": 0,
        "emp": 0,
        "der": 0,
        "pj": 0
    }

    print("Equipo registrado correctamente.\n")



def listar_eq():
    print("\n--- EQUIPOS REGISTRADOS ---")

    if len(equipos) == 0:
        print("No hay equipos registrados.\n")
        return

    for cod in equipos:
        eq = equipos[cod]
        print(
            "Codigo:", cod,
            "| Equipo:", eq["nombre"],
            "| Capitan:", jugadores[eq["capitan"]]["nick"]
        )
        print("Miembros:")
        for i in eq["miembros"]:
            print("-", jugadores[i]["nick"], "(", i, ")")
        print()


def inscribir():
    print("\n--- INSCRIPCION AL TORNEO ---")
    print("1. Inscribir jugador")
    print("2. Inscribir equipo")

    op = input("Opcion: ")

    if op == "1":
        if len(jugadores) == 0:
            print("No hay jugadores registrados.\n")
            return

        listar_jug()
        cod = leer_txt("ID del jugador: ")

        if cod not in jugadores:
            print("El jugador no existe.\n")
        elif cod in insc_jug:
            print("El jugador ya esta inscrito.\n")
        else:
            insc_jug.append(cod)
            print("Jugador inscrito correctamente.\n")

    elif op == "2":
        if len(equipos) == 0:
            print("No hay equipos registrados.\n")
            return

        listar_eq()
        cod = leer_txt("Codigo del equipo: ")

        if cod not in equipos:
            print("El equipo no existe.\n")
        elif cod in insc_eq:
            print("El equipo ya esta inscrito.\n")
        else:
            insc_eq.append(cod)
            print("Equipo inscrito correctamente.\n")

    else:
        print("Opcion invalida.\n")


def ver_inscritos():
    print("\n--- PARTICIPANTES INSCRITOS ---")

    print("\nJugadores:")
    if len(insc_jug) == 0:
        print("No hay jugadores inscritos.")
    else:
        for cod in insc_jug:
            print("-", cod, "|", jugadores[cod]["nick"])

    print("\nEquipos:")
    if len(insc_eq) == 0:
        print("No hay equipos inscritos.")
    else:
        for cod in insc_eq:
            print("-", cod, "|", equipos[cod]["nombre"])

    print()


def reg_partida():
    print("\n--- REGISTRAR PARTIDA ---")

    print("1. Partida entre jugadores")
    print("2. Partida entre equipos")
    op = input("Opcion: ")

    if op == "1":
        tipo = "J"
        datos = jugadores
        inscritos = insc_jug
    elif op == "2":
        tipo = "E"
        datos = equipos
        inscritos = insc_eq
    else:
        print("Opcion invalida.\n")
        return

    if len(inscritos) < 2:
        print("Debe haber al menos dos participantes inscritos.\n")
        return

    ver_inscritos()

    p1 = leer_txt("Codigo del participante 1: ")
    p2 = leer_txt("Codigo del participante 2: ")

    if p1 not in datos or p2 not in datos:
        print("Uno de los participantes no existe.\n")
        return

    if p1 not in inscritos or p2 not in inscritos:
        print("Ambos participantes deben estar inscritos.\n")
        return

    if p1 == p2:
        print("Los participantes deben ser diferentes.\n")
        return

    fecha = leer_txt("Fecha de la partida: ")
    hora = leer_txt("Hora de la partida: ")
    modalidad = leer_txt("Modalidad de juego: ")
    ronda = leer_txt("Ronda o fase: ")

    cod = "P" + str(len(partidas) + 1)

    partida = {
        "codigo": cod,
        "fecha": fecha,
        "hora": hora,
        "tipo": tipo,
        "p1": p1,
        "p2": p2,
        "modalidad": modalidad,
        "ronda": ronda,
        "marcador": (),
        "ganador": "",
        "estado": "PENDIENTE",
        "pts1": 0,
        "pts2": 0
    }

    partidas.append(partida)

    print("Partida", cod, "registrada correctamente.\n")


def ver_partidas():
    print("\n--- PARTIDAS ---")

    if len(partidas) == 0:
        print("No hay partidas registradas.\n")
        return

    for par in partidas:
        if par["tipo"] == "J":
            nom1 = jugadores[par["p1"]]["nick"]
            nom2 = jugadores[par["p2"]]["nick"]
        else:
            nom1 = equipos[par["p1"]]["nombre"]
            nom2 = equipos[par["p2"]]["nombre"]

        print(
            par["codigo"],  
            "|", nom1, "vs", nom2,
            "| Ronda:", par["ronda"],
            "| Estado:", par["estado"]
        )

        if par["estado"] == "FINALIZADA":
            print(
                "Marcador:", par["marcador"],
                "| Ganador:", par["ganador"]
            )
    print()


def reg_result():
    print("\n--- REGISTRAR RESULTADO ---")

    if len(partidas) == 0:
        print("No hay partidas registradas.\n")
        return

    ver_partidas()
    cod = leer_txt("Codigo de la partida: ")

    pos = -1

    for i in range(len(partidas)):
        if partidas[i]["codigo"] == cod:
            pos = i
            break

    if pos == -1:
        print("No existe esa partida.\n")
        return

    if partidas[pos]["estado"] == "FINALIZADA":
        print("La partida ya tiene resultado.\n")
        return

    mar1 = leer_ent("Marcador del participante 1: ")
    mar2 = leer_ent("Marcador del participante 2: ")

    par = partidas[pos]

    if par["tipo"] == "J":
        datos = jugadores
    else:
        datos = equipos

    p1 = par["p1"]
    p2 = par["p2"]

    datos[p1]["pj"] += 1
    datos[p2]["pj"] += 1

    if mar1 > mar2:
        datos[p1]["vic"] += 1
        datos[p2]["der"] += 1
        pts1 = PUNTOS[0]
        pts2 = PUNTOS[2]
        ganador = p1

    elif mar2 > mar1:
        datos[p2]["vic"] += 1
        datos[p1]["der"] += 1
        pts1 = PUNTOS[2]
        pts2 = PUNTOS[0]
        ganador = p2

    else:
        datos[p1]["emp"] += 1
        datos[p2]["emp"] += 1
        pts1 = PUNTOS[1]
        pts2 = PUNTOS[1]
        ganador = "EMPATE"

    datos[p1]["pts"] += pts1
    datos[p2]["pts"] += pts2

    par["marcador"] = (mar1, mar2)
    par["ganador"] = ganador
    par["estado"] = "FINALIZADA"
    par["pts1"] = pts1
    par["pts2"] = pts2

    print("Resultado registrado y puntos actualizados.\n")


def ord_ranking(dic, codigos):
    orden = codigos.copy()

    for i in range(len(orden)):
        for j in range(i + 1, len(orden)):
            if dic[orden[i]]["pts"] < dic[orden[j]]["pts"]:
                aux = orden[i]
                orden[i] = orden[j]
                orden[j] = aux

    return orden


def rank_jug():
    print("\n--- RANKING DE JUGADORES ---")

    if len(insc_jug) == 0:
        print("No hay jugadores inscritos.\n")
        return

    orden = ord_ranking(jugadores, insc_jug)

    for i in range(len(orden)):
        cod = orden[i]
        jug = jugadores[cod]
        print(
            i + 1, ".",
            jug["nick"],
            "| Puntos:", jug["pts"],
            "| PJ:", jug["pj"],
            "| Victorias:", jug["vic"]
        )
    print()


def rank_eq():
    print("\n--- RANKING DE EQUIPOS ---")

    if len(insc_eq) == 0:
        print("No hay equipos inscritos.\n")
        return

    orden = ord_ranking(equipos, insc_eq)

    for i in range(len(orden)):
        cod = orden[i]
        eq = equipos[cod]
        print(
            i + 1, ".",
            eq["nombre"],
            "| Puntos:", eq["pts"],
            "| PJ:", eq["pj"],
            "| Victorias:", eq["vic"]
        )
    print()


def max_vic(dic, codigos):
    if len(codigos) == 0:
        return ""

    mejor = codigos[0]

    for cod in codigos:
        if dic[cod]["vic"] > dic[mejor]["vic"]:
            mejor = cod

    return mejor


def mejor_pct():
    mejor = ""
    mayor = -1

    for cod in insc_jug:
        jug = jugadores[cod]

        if jug["pj"] > 0:
            pct = jug["vic"] * 100 / jug["pj"]

            if pct > mayor:
                mayor = pct
                mejor = cod

    return mejor, mayor


def prom_puntos():
    total = 0
    cant = 0

    for par in partidas:
        if par["estado"] == "FINALIZADA":
            total += par["pts1"] + par["pts2"]
            cant += 1

    if cant == 0:
        return 0

    return total / cant


def rep_basicos():
    print("\n========== REPORTES BASICOS ==========")

    rank_jug()
    rank_eq()

    print("--- MAYOR CANTIDAD DE VICTORIAS ---")

    cod = max_vic(jugadores, insc_jug)
    if cod == "":
        print("No hay jugadores inscritos.")
    else:
        print(
            "Jugador:",
            jugadores[cod]["nick"],
            "| Victorias:",
            jugadores[cod]["vic"]
        )

    cod = max_vic(equipos, insc_eq)
    if cod == "":
        print("No hay equipos inscritos.")
    else:
        print(
            "Equipo:",
            equipos[cod]["nombre"],
            "| Victorias:",
            equipos[cod]["vic"]
        )

    print("\n--- MAYOR PORCENTAJE DE VICTORIAS ---")

    cod, pct = mejor_pct()

    if cod == "":
        print("Aun no hay jugadores con partidas finalizadas.")
    else:
        print(
            "Jugador:",
            jugadores[cod]["nick"],
            "| Porcentaje: %.2f%%" % pct
        )

    print("\n--- PROMEDIO DE PUNTOS POR PARTIDA ---")
    print("%.2f" % prom_puntos())

    print("\n--- PARTIDAS JUGADAS POR JUGADOR ---")
    if len(insc_jug) == 0:
        print("No hay jugadores inscritos.")
    else:
        for cod in insc_jug:
            print(
                jugadores[cod]["nick"],
                ":", jugadores[cod]["pj"]
            )

    print("\n--- PARTIDAS JUGADAS POR EQUIPO ---")
    if len(insc_eq) == 0:
        print("No hay equipos inscritos.")
    else:
        for cod in insc_eq:
            print(
                equipos[cod]["nombre"],
                ":", equipos[cod]["pj"]
            )

    print()


def rep_extra():
    print("\n========== REPORTES EXTRA ==========")

    print("\n1. JUGADORES INSCRITOS POR CATEGORIA")

    categorias = {}

    for cod in insc_jug:
        cat = jugadores[cod]["categoria"]

        if cat in categorias:
            categorias[cat] += 1
        else:
            categorias[cat] = 1

    if len(categorias) == 0:
        print("No hay jugadores inscritos.")
    else:
        for cat in categorias:
            print(cat, ":", categorias[cat])

    print("\n2. PARTIDAS FINALIZADAS POR RONDA")

    rondas = {}

    for par in partidas:
        if par["estado"] == "FINALIZADA":
            ronda = par["ronda"]

            if ronda in rondas:
                rondas[ronda] += 1
            else:
                rondas[ronda] = 1

    if len(rondas) == 0:
        print("No hay partidas finalizadas.")
    else:
        for ronda in rondas:
            print(ronda, ":", rondas[ronda])

    print()


def ver_ranking():
    print("\n--- RANKINGS ---")
    print("1. Ranking de jugadores")
    print("2. Ranking de equipos")
    print("3. Ambos")

    op = input("Opcion: ")

    if op == "1":
        rank_jug()
    elif op == "2":
        rank_eq()
    elif op == "3":
        rank_jug()
        rank_eq()
    else:
        print("Opcion invalida.\n")


def menu():
    while True:
        print("======================================")
        print("     TORNEO DE VIDEOJUEGOS")
        print("======================================")
        print("1. Registrar jugador")
        print("2. Registrar equipo")
        print("3. Inscribir participante")
        print("4. Ver participantes inscritos")
        print("5. Registrar partida")
        print("6. Registrar resultado")
        print("7. Ver partidas")
        print("8. Ver ranking")
        print("9. Ver reportes")
        print("10. Salir")

        op = input("Seleccione una opcion: ")

        if op == "1":
            reg_jugador()
        elif op == "2":
            reg_equipo()
        elif op == "3":
            inscribir()
        elif op == "4":
            ver_inscritos()
        elif op == "5":
            reg_partida()
        elif op == "6":
            reg_result()
        elif op == "7":
            ver_partidas()
        elif op == "8":
            ver_ranking()
        elif op == "9":
            rep_basicos()
            rep_extra()
        elif op == "10":
            print("Programa finalizado.")
            break
        else:
            print("Opcion invalida.\n")


menu()
