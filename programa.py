# SISTEMA DE GESTION DE TORNEO DE VIDEOJUEGOS - HITO 2
# UPC - Programacion Orientada a Objetos
# Los seis Excel principales deben estar junto al programa al ejecutarlo.
# Los DataFrames y los archivos Excel se gestionan desde GestorExcel.

import pandas as pd
import matplotlib.pyplot as plt


# =====================================================
# CLASE JUGADOR
# =====================================================
class Jugador:
    def __init__(self, id_jugador, nickname, edad, nombre, apellido, juego):
        self.__id_jugador = id_jugador
        self.__nickname = nickname
        self.__edad = edad
        self.__nombre = nombre
        self.__apellido = apellido
        self.__juego = juego
        self.__cancelado = False

    @property
    def id_jugador(self):
        return self.__id_jugador

    @id_jugador.setter
    def id_jugador(self, valor):
        while True:
            valor = str(valor).strip()
            if valor.lower() == "salir":
                self.__cancelado = True
                return
            elif valor == "":
                print("El ID no puede estar vacio.")
            elif valor.isdigit() == False:
                print("El ID debe contener solo numeros.")
            else:
                self.__id_jugador = valor
                return
            valor = input("Ingrese otro ID o 'salir': ")

    @property
    def nickname(self):
        return self.__nickname

    @nickname.setter
    def nickname(self, valor):
        while True:
            valor = str(valor).strip()
            if valor.lower() == "salir":
                self.__cancelado = True
                return
            elif valor == "":
                print("El nickname no puede estar vacio.")
            else:
                self.__nickname = valor
                return
            valor = input("Ingrese otro nickname o 'salir': ")

    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, valor):
        while True:
            valor = str(valor).strip()
            if valor.lower() == "salir":
                self.__cancelado = True
                return
            try:
                edad = int(valor)
                if edad >= 1 and edad <= 120:
                    self.__edad = edad
                    return
                else:
                    print("La edad debe estar entre 1 y 120.")
            except ValueError:
                print("La edad debe ser un numero entero.")
            valor = input("Ingrese otra edad o 'salir': ")

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        while True:
            valor = str(valor).strip()
            if valor.lower() == "salir":
                self.__cancelado = True
                return
            elif valor == "":
                print("El nombre no puede estar vacio.")
            elif valor.replace(" ", "").isalpha() == False:
                print("El nombre debe tener solo letras.")
            else:
                self.__nombre = valor
                return
            valor = input("Ingrese otro nombre o 'salir': ")

    @property
    def apellido(self):
        return self.__apellido

    @apellido.setter
    def apellido(self, valor):
        while True:
            valor = str(valor).strip()
            if valor.lower() == "salir":
                self.__cancelado = True
                return
            elif valor == "":
                print("El apellido no puede estar vacio.")
            elif valor.replace(" ", "").isalpha() == False:
                print("El apellido debe tener solo letras.")
            else:
                self.__apellido = valor
                return
            valor = input("Ingrese otro apellido o 'salir': ")

    @property
    def juego(self):
        return self.__juego

    @juego.setter
    def juego(self, valor):
        juegos = ("Valorant", "League of Legends", "Dota 2",
                  "Counter-Strike 2", "Fortnite")
        if valor in juegos:
            self.__juego = valor
        else:
            print("Videojuego no valido.")
            self.__cancelado = True

    @property
    def cancelado(self):
        return self.__cancelado

    def mostrar_datos(self):
        print("ID:", self.__id_jugador)
        print("Nickname:", self.__nickname)
        print("Edad:", self.__edad)
        print("Nombre:", self.__nombre, self.__apellido)
        print("Juego:", self.__juego)


# =====================================================
# CLASE EQUIPO
# =====================================================
class Equipo:
    def __init__(self, id_equipo, nombre):
        self.__id_equipo = id_equipo
        self.__nombre = nombre
        self.__capitan = None
        self.__juego = None
        self.__jugadores = []
        self.__cancelado = False

    @property
    def id_equipo(self):
        return self.__id_equipo

    @id_equipo.setter
    def id_equipo(self, valor):
        while True:
            valor = str(valor).strip()
            if valor.lower() == "salir":
                self.__cancelado = True
                return
            elif valor == "":
                print("El ID del equipo no puede estar vacio.")
            elif valor.isdigit() == False:
                print("El ID del equipo solo debe tener numeros.")
            else:
                self.__id_equipo = valor
                return
            valor = input("Ingrese otro ID de equipo o 'salir': ")

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        while True:
            valor = str(valor).strip()
            if valor.lower() == "salir":
                self.__cancelado = True
                return
            elif valor == "":
                print("El nombre del equipo no puede estar vacio.")
            else:
                self.__nombre = valor
                return
            valor = input("Ingrese otro nombre o 'salir': ")

    @property
    def capitan(self):
        return self.__capitan

    @property
    def juego(self):
        return self.__juego

    @property
    def jugadores(self):
        return self.__jugadores

    @property
    def cancelado(self):
        return self.__cancelado

    def asignar_capitan(self, jugador):
        if jugador == None:
            return False
        self.__capitan = jugador
        self.__juego = jugador.juego
        self.__jugadores.append(jugador)
        return True

    def agregar_jugador(self, jugador):
        if jugador == None:
            return False
        if jugador.juego != self.__juego:
            print("El jugador debe usar el videojuego del equipo.")
            return False
        for jug_reg in self.__jugadores:
            if jug_reg.id_jugador == jugador.id_jugador:
                print("Ese jugador ya esta dentro del equipo.")
                return False
        self.__jugadores.append(jugador)
        return True

    def mostrar_equipo(self):
        print("\nID:", self.__id_equipo)
        print("Equipo:", self.__nombre)
        print("Juego:", self.__juego)
        if self.__capitan != None:
            print("Capitan:", self.__capitan.nickname)
        print("Integrantes:")
        for jugador in self.__jugadores:
            print("-", jugador.nickname)


# =====================================================
# CLASE PARTIDA
# =====================================================
class Partida:
    def __init__(self, id_partida, tipo, participante_1,
                 participante_2, fecha, hora, ronda):
        self.__id_partida = ""
        self.__tipo = ""
        self.__participante_1 = participante_1
        self.__participante_2 = participante_2
        self.__juego = participante_1.juego
        self.__fecha = ""
        self.__hora = ""
        self.__ronda = ""
        self.__marcador_1 = 0
        self.__marcador_2 = 0
        self.__ganador = None
        self.__empate = False
        self.__puntos_1 = 0
        self.__puntos_2 = 0
        self.__finalizada = False
        self.__cancelado = False

        # Los datos se validan al pasar por sus propios setters.
        self.id_partida = id_partida
        if self.__cancelado == True:
            return
        self.tipo = tipo
        if self.__cancelado == True:
            return
        self.fecha = fecha
        if self.__cancelado == True:
            return
        self.hora = hora
        if self.__cancelado == True:
            return
        self.ronda = ronda

    @property
    def id_partida(self):
        return self.__id_partida

    @id_partida.setter
    def id_partida(self, valor):
        while True:
            valor = str(valor).strip()
            if valor.lower() == "salir":
                self.__cancelado = True
                return
            elif valor == "" or valor.isdigit() == False:
                print("El ID de partida debe ser numerico.")
            else:
                self.__id_partida = valor
                return
            valor = input("Ingrese otro ID o 'salir': ")

    @property
    def tipo(self):
        return self.__tipo

    @tipo.setter
    def tipo(self, valor):
        if valor == "J" or valor == "E":
            self.__tipo = valor
        else:
            self.__cancelado = True

    @property
    def participante_1(self):
        return self.__participante_1

    @property
    def participante_2(self):
        return self.__participante_2

    @property
    def juego(self):
        return self.__juego

    @property
    def fecha(self):
        return self.__fecha

    @fecha.setter
    def fecha(self, valor):
        while True:
            valor = str(valor).strip()
            if valor.lower() == "salir":
                self.__cancelado = True
                return

            if len(valor) == 10 and valor[2] == "/" and valor[5] == "/":
                dia = valor[:2]
                mes = valor[3:5]
                anio = valor[6:]

                if dia.isdigit() == True and mes.isdigit() == True and anio.isdigit() == True:
                    dia = int(dia)
                    mes = int(mes)
                    anio = int(anio)

                    if anio >= 1 and mes >= 1 and mes <= 12:
                        if mes == 2:
                            if anio % 4 == 0 and (anio % 100 != 0 or anio % 400 == 0):
                                ultimo = 29
                            else:
                                ultimo = 28
                        elif mes == 4 or mes == 6 or mes == 9 or mes == 11:
                            ultimo = 30
                        else:
                            ultimo = 31

                        if dia >= 1 and dia <= ultimo:
                            self.__fecha = valor
                            return

            print("La fecha ingresada no es valida. Use DD/MM/AAAA.")
            valor = input("Ingrese otra fecha o 'salir': ")

    @property
    def hora(self):
        return self.__hora

    @hora.setter
    def hora(self, valor):
        while True:
            valor = str(valor).strip()
            if valor.lower() == "salir":
                self.__cancelado = True
                return

            if len(valor) == 5 and valor[2] == ":":
                horas = valor[:2]
                minutos = valor[3:]

                if horas.isdigit() == True and minutos.isdigit() == True:
                    horas = int(horas)
                    minutos = int(minutos)

                    if horas >= 0 and horas <= 23 and minutos >= 0 and minutos <= 59:
                        self.__hora = valor
                        return

            print("La hora ingresada no es valida. Use HH:MM.")
            valor = input("Ingrese otra hora o 'salir': ")

    @property
    def ronda(self):
        return self.__ronda

    @ronda.setter
    def ronda(self, valor):
        while True:
            valor = str(valor).strip()
            if valor.lower() == "salir":
                self.__cancelado = True
                return
            if valor != "":
                self.__ronda = valor
                return
            print("La ronda no puede estar vacia.")
            valor = input("Ingrese otra ronda o 'salir': ")

    @property
    def marcador_1(self):
        return self.__marcador_1

    @marcador_1.setter
    def marcador_1(self, valor):
        while True:
            valor = str(valor).strip()
            if valor.lower() == "salir":
                self.__cancelado = True
                return
            if valor.isdigit():
                self.__marcador_1 = int(valor)
                return
            print("El marcador debe ser un entero no negativo.")
            valor = input("Ingrese otro marcador o 'salir': ")

    @property
    def marcador_2(self):
        return self.__marcador_2

    @marcador_2.setter
    def marcador_2(self, valor):
        while True:
            valor = str(valor).strip()
            if valor.lower() == "salir":
                self.__cancelado = True
                return
            if valor.isdigit():
                self.__marcador_2 = int(valor)
                return
            print("El marcador debe ser un entero no negativo.")
            valor = input("Ingrese otro marcador o 'salir': ")

    @property
    def ganador(self):
        return self.__ganador

    @property
    def empate(self):
        return self.__empate

    @property
    def puntos_1(self):
        return self.__puntos_1

    @property
    def puntos_2(self):
        return self.__puntos_2

    @property
    def finalizada(self):
        return self.__finalizada

    @property
    def cancelado(self):
        return self.__cancelado

    def guardar_res(self, marcador_1, marcador_2):
        if self.__finalizada == True:
            return False

        self.marcador_1 = marcador_1
        if self.__cancelado == True:
            return False
        self.marcador_2 = marcador_2
        if self.__cancelado == True:
            return False

        if self.__marcador_1 > self.__marcador_2:
            self.__ganador = self.__participante_1
            self.__puntos_1 = 3
            self.__puntos_2 = 0
            self.__empate = False
        elif self.__marcador_2 > self.__marcador_1:
            self.__ganador = self.__participante_2
            self.__puntos_1 = 0
            self.__puntos_2 = 3
            self.__empate = False
        else:
            self.__ganador = None
            self.__puntos_1 = 1
            self.__puntos_2 = 1
            self.__empate = True

        self.__finalizada = True
        return True


# =====================================================
# FUNCIONES EXTERNAS: VALIDACIONES
# =====================================================
def validar_jug(jugador):
    jugador.id_jugador = jugador.id_jugador
    if jugador.cancelado == True:
        return False
    jugador.nickname = jugador.nickname
    if jugador.cancelado == True:
        return False
    jugador.edad = jugador.edad
    if jugador.cancelado == True:
        return False
    jugador.nombre = jugador.nombre
    if jugador.cancelado == True:
        return False
    jugador.apellido = jugador.apellido
    if jugador.cancelado == True:
        return False
    jugador.juego = jugador.juego
    return jugador.cancelado == False


def validar_eq(equipo):
    equipo.id_equipo = equipo.id_equipo
    if equipo.cancelado == True:
        return False
    equipo.nombre = equipo.nombre
    return equipo.cancelado == False


def elegir_juego():
    while True:
        print("\n1. Valorant")
        print("2. League of Legends")
        print("3. Dota 2")
        print("4. Counter-Strike 2")
        print("5. Fortnite")
        print("6. Regresar")
        opcion = input("Seleccione una opcion: ").strip()
        if opcion == "1":
            return "Valorant"
        elif opcion == "2":
            return "League of Legends"
        elif opcion == "3":
            return "Dota 2"
        elif opcion == "4":
            return "Counter-Strike 2"
        elif opcion == "5":
            return "Fortnite"
        elif opcion == "6":
            return None
        print("Opcion incorrecta.")


# =====================================================
# CLASE GESTOREXCEL: ARCHIVOS, CONSULTAS Y ESTADISTICAS
# =====================================================
class GestorExcel:
    def __init__(self):
        # Guardamos las rutas como atributos privados (no DataFrames).
        self.__jugadores = "Jugadores.xlsx"
        self.__equipos = "Equipos.xlsx"
        self.__integrantes = "Integrantes.xlsx"
        self.__inscripciones = "Inscripciones.xlsx"
        self.__partidas = "Partidas.xlsx"
        self.__resultados = "Resultados.xlsx"

    def leer_excel(self, archivo):
        # Lee uno de los seis archivos Excel y devuelve su DataFrame.
        # dtype=str conserva los ceros iniciales de los identificadores.
        if archivo == self.__jugadores:
            return pd.read_excel(archivo, dtype={"ID": str})
        elif archivo == self.__equipos:
            return pd.read_excel(archivo, dtype={"ID": str, "ID_Capitan": str})
        elif archivo == self.__integrantes:
            return pd.read_excel(archivo, dtype={"ID_Equipo": str, "ID_Jugador": str})
        elif archivo == self.__inscripciones:
            return pd.read_excel(archivo, dtype={"ID_Part": str})
        elif archivo == self.__partidas:
            return pd.read_excel(archivo, dtype={"ID_Partida": str,
                                                 "Participante1": str,
                                                 "Participante2": str})
        elif archivo == self.__resultados:
            return pd.read_excel(archivo, dtype={"ID_Partida": str, "Ganador": str})
        else:
            print("Archivo no reconocido:", archivo)
            return None

    def guardar_excel(self, archivo, datos):
        df = self.leer_excel(archivo)
        if df is None:
            return False
        df.loc[len(df)] = datos
        df.to_excel(archivo, index=False)
        return True

    def buscar_jug(self, codigo, nickname=None):
        df = self.leer_excel(self.__jugadores)
        for fila in range(len(df)):
            coincide_id = df.loc[fila, "ID"] == codigo
            coincide_nick = False
            if nickname != None:
                coincide_nick = df.loc[fila, "Nickname"].lower() == nickname.lower()
            if coincide_id == True or coincide_nick == True:
                jugador = Jugador(df.loc[fila, "ID"],
                                  df.loc[fila, "Nickname"],
                                  df.loc[fila, "Edad"],
                                  df.loc[fila, "Nombre"],
                                  df.loc[fila, "Apellido"],
                                  df.loc[fila, "Juego"])
                if validar_jug(jugador) == True:
                    return jugador
        return None

    def buscar_equipo(self, codigo):
        df = self.leer_excel(self.__equipos)
        for fila in range(len(df)):
            if df.loc[fila, "ID"] == codigo:
                equipo = Equipo(df.loc[fila, "ID"], df.loc[fila, "Nombre"])
                if validar_eq(equipo) == False:
                    return None
                capitan = self.buscar_jug(df.loc[fila, "ID_Capitan"])
                if equipo.asignar_capitan(capitan) == False:
                    return None
                df_int = self.leer_excel(self.__integrantes)
                for pos in range(len(df_int)):
                    if df_int.loc[pos, "ID_Equipo"] == codigo:
                        id_jug = df_int.loc[pos, "ID_Jugador"]
                        if id_jug != capitan.id_jugador:
                            jugador = self.buscar_jug(id_jug)
                            equipo.agregar_jugador(jugador)
                return equipo
        return None

    def buscar_part(self, codigo):
        df = self.leer_excel(self.__partidas)
        for fila in range(len(df)):
            if df.loc[fila, "ID_Partida"] == codigo:
                tipo = df.loc[fila, "Tipo"]
                if tipo == "J":
                    p1 = self.buscar_jug(df.loc[fila, "Participante1"])
                    p2 = self.buscar_jug(df.loc[fila, "Participante2"])
                else:
                    p1 = self.buscar_equipo(df.loc[fila, "Participante1"])
                    p2 = self.buscar_equipo(df.loc[fila, "Participante2"])
                if p1 == None or p2 == None:
                    return None
                partida = Partida(df.loc[fila, "ID_Partida"], tipo,
                                  p1, p2, df.loc[fila, "Fecha"],
                                  df.loc[fila, "Hora"], df.loc[fila, "Ronda"])
                if partida.cancelado == True:
                    return None
                df_res = self.leer_excel(self.__resultados)
                for pos in range(len(df_res)):
                    if df_res.loc[pos, "ID_Partida"] == codigo:
                        partida.guardar_res(df_res.loc[pos, "Marcador1"],
                                            df_res.loc[pos, "Marcador2"])
                        break
                return partida
        return None

    def inscrito(self, tipo, codigo):
        df = self.leer_excel(self.__inscripciones)
        for fila in range(len(df)):
            if df.loc[fila, "Tipo"] == tipo and df.loc[fila, "ID_Part"] == codigo:
                return True
        return False

    def datos_part(self, tipo, codigo, df_part=None, df_res=None):
        if df_part is None:
            df_part = self.leer_excel(self.__partidas)
        if df_res is None:
            df_res = self.leer_excel(self.__resultados)
        jugadas = 0
        victorias = 0
        empates = 0
        derrotas = 0
        puntos = 0
        for fila in range(len(df_part)):
            if df_part.loc[fila, "Tipo"] == tipo:
                id_1 = df_part.loc[fila, "Participante1"]
                id_2 = df_part.loc[fila, "Participante2"]
                if codigo == id_1 or codigo == id_2:
                    id_part = df_part.loc[fila, "ID_Partida"]
                    for pos in range(len(df_res)):
                        if df_res.loc[pos, "ID_Partida"] == id_part:
                            jugadas = jugadas + 1
                            if codigo == id_1:
                                puntos = puntos + int(df_res.loc[pos, "Puntos1"])
                            else:
                                puntos = puntos + int(df_res.loc[pos, "Puntos2"])
                            if df_res.loc[pos, "Empate"] == True:
                                empates = empates + 1
                            elif df_res.loc[pos, "Ganador"] == codigo:
                                victorias = victorias + 1
                            else:
                                derrotas = derrotas + 1
                            break
        return {"Jugadas": jugadas, "Victorias": victorias,
                "Empates": empates, "Derrotas": derrotas, "Puntos": puntos}

    def calcular_ranking(self, reporte, formato="dataframe"):
        # Los listados simples tambien se preparan dentro de esta clase.
        archivo = None
        if reporte == "jugadores_registrados":
            archivo = self.__jugadores
        elif reporte == "equipos_registrados":
            archivo = self.__equipos
        elif reporte == "inscritos":
            archivo = self.__inscripciones

        if archivo != None:
            df = self.leer_excel(archivo)
            if formato == "codigos":
                return df["ID"].tolist()
            elif formato == "texto":
                if len(df) == 0:
                    return None
                return df.to_string(index=False)
            return df

        # Todos los reportes usan estas mismas estadisticas centrales.
        df_jug = self.leer_excel(self.__jugadores)
        df_eq = self.leer_excel(self.__equipos)
        df_ins = self.leer_excel(self.__inscripciones)
        df_part = self.leer_excel(self.__partidas)
        df_res = self.leer_excel(self.__resultados)
        filas_jug = []
        filas_eq = []
        filas_part = []
        for fila in range(len(df_ins)):
            tipo = df_ins.loc[fila, "Tipo"]
            codigo = df_ins.loc[fila, "ID_Part"]
            nombre = ""
            if tipo == "J":
                for pos in range(len(df_jug)):
                    if df_jug.loc[pos, "ID"] == codigo:
                        nombre = df_jug.loc[pos, "Nickname"]
                        break
            else:
                for pos in range(len(df_eq)):
                    if df_eq.loc[pos, "ID"] == codigo:
                        nombre = df_eq.loc[pos, "Nombre"]
                        break
            if nombre == "":
                continue
            datos = self.datos_part(tipo, codigo, df_part, df_res)
            porcentaje = 0
            if datos["Jugadas"] > 0:
                porcentaje = round(datos["Victorias"] * 100 / datos["Jugadas"], 2)
            fila_datos = {
                "Tipo": tipo, "ID": codigo, "Nombre": nombre,
                "Jugadas": datos["Jugadas"], "Victorias": datos["Victorias"],
                "Empates": datos["Empates"], "Derrotas": datos["Derrotas"],
                "Puntos": datos["Puntos"], "Porcentaje": porcentaje
            }
            filas_part.append(fila_datos)
            if tipo == "J":
                filas_jug.append(fila_datos)
            else:
                filas_eq.append(fila_datos)

        columnas = ["Tipo", "ID", "Nombre", "Jugadas", "Victorias",
                    "Empates", "Derrotas", "Puntos", "Porcentaje"]
        rank_jug = pd.DataFrame(filas_jug, columns=columnas)
        rank_eq = pd.DataFrame(filas_eq, columns=columnas)
        todos = pd.DataFrame(filas_part, columns=columnas)
        rank_jug = rank_jug.sort_values("Puntos", ascending=False)
        rank_eq = rank_eq.sort_values("Puntos", ascending=False)
        mas_vic_jug = rank_jug.sort_values("Victorias", ascending=False)
        mas_vic_eq = rank_eq.sort_values("Victorias", ascending=False)
        porcentaje_jug = rank_jug.sort_values("Porcentaje", ascending=False)
        partidas_part = todos.sort_values("Jugadas", ascending=False)
        mas_empates = todos.sort_values("Empates", ascending=False)

        total = 0
        for fila in range(len(df_res)):
            total = total + int(df_res.loc[fila, "Puntos1"])
            total = total + int(df_res.loc[fila, "Puntos2"])
        promedio = 0
        if len(df_res) > 0:
            promedio = round(total / len(df_res), 2)
        df_prom = pd.DataFrame([{"Partidas": len(df_res), "Promedio": promedio}])

        juegos = ("Valorant", "League of Legends", "Dota 2",
                  "Counter-Strike 2", "Fortnite")
        juegos_part = []
        for juego in juegos:
            cantidad = 0
            for fila in range(len(df_part)):
                if df_part.loc[fila, "Juego"] == juego:
                    cantidad = cantidad + 1
            if cantidad > 0:
                juegos_part.append({"Juego": juego, "Partidas": cantidad})
        df_juegos = pd.DataFrame(juegos_part, columns=["Juego", "Partidas"])
        df_juegos = df_juegos.sort_values("Partidas", ascending=False)

        if reporte == "ranking_jugadores":
            df = rank_jug
        elif reporte == "ranking_equipos":
            df = rank_eq
        elif reporte == "victorias_jugadores":
            df = mas_vic_jug
        elif reporte == "victorias_equipos":
            df = mas_vic_eq
        elif reporte == "porcentaje_victorias":
            df = porcentaje_jug
        elif reporte == "promedio_puntos":
            df = df_prom
        elif reporte == "partidas_participante":
            df = partidas_part
        elif reporte == "partidas_videojuego":
            df = df_juegos
        elif reporte == "empates_participante":
            df = mas_empates
        else:
            return None

        if formato == "texto":
            if len(df) == 0:
                return None
            return df.to_string(index=False)
        return df

    def datos_graficos(self, grafico, reporte=None, col_nom=None, col_val=None,codigo=None):
        # Devuelve listas de Python; Matplotlib permanece fuera de la clase.
        if grafico == "columnas":
            df = self.calcular_ranking(reporte)
            if df is None or len(df) == 0:
                return None
            return df[col_nom].tolist(), df[col_val].tolist()
        elif grafico == "porcentajes":
            df = self.calcular_ranking("ranking_jugadores")
            nombres = []
            victorias = []
            empates = []
            derrotas = []
            for fila in range(len(df)):
                jugadas = int(df.loc[fila, "Jugadas"])
                if jugadas > 0:
                    nombres.append(df.loc[fila, "Nombre"])
                    victorias.append(int(df.loc[fila, "Victorias"]) * 100 / jugadas)
                    empates.append(int(df.loc[fila, "Empates"]) * 100 / jugadas)
                    derrotas.append(int(df.loc[fila, "Derrotas"]) * 100 / jugadas)
            if len(nombres) == 0:
                return None
            return nombres, victorias, empates, derrotas
        elif grafico == "promedio_juegos":
            df_part = self.leer_excel(self.__partidas)
            df_res = self.leer_excel(self.__resultados)
            juegos = ("Valorant", "League of Legends", "Dota 2",
                      "Counter-Strike 2", "Fortnite")
            nombres = []
            promedios = []
            for juego in juegos:
                puntos = 0
                cantidad = 0
                for fila in range(len(df_part)):
                    if df_part.loc[fila, "Juego"] == juego:
                        id_partida = df_part.loc[fila, "ID_Partida"]
                        for pos in range(len(df_res)):
                            if df_res.loc[pos, "ID_Partida"] == id_partida:
                                puntos = puntos + int(df_res.loc[pos, "Puntos1"])
                                puntos = puntos + int(df_res.loc[pos, "Puntos2"])
                                cantidad = cantidad + 1
                                break
                if cantidad > 0:
                    nombres.append(juego)
                    promedios.append(round(puntos / cantidad, 2))
            if len(nombres) == 0:
                return None
            return nombres, promedios
        elif grafico == "jugadores_juego":
            df = self.leer_excel(self.__jugadores)
            juegos = ("Valorant", "League of Legends", "Dota 2",
                      "Counter-Strike 2", "Fortnite")
            nombres = []
            cantidades = []
            for juego in juegos:
                cantidad = 0
                for fila in range(len(df)):
                    if df.loc[fila, "Juego"] == juego:
                        cantidad = cantidad + 1
                if cantidad > 0:
                    nombres.append(juego)
                    cantidades.append(cantidad)
            if len(nombres) == 0:
                return None
            return nombres, cantidades
        elif grafico == "evolucion":
            if self.inscrito("J", codigo) == False:
                return None
            df_part = self.leer_excel(self.__partidas)
            df_res = self.leer_excel(self.__resultados)
            historial = []
            for fila in range(len(df_part)):
                if df_part.loc[fila, "Tipo"] == "J":
                    id_1 = df_part.loc[fila, "Participante1"]
                    id_2 = df_part.loc[fila, "Participante2"]
                    if codigo == id_1 or codigo == id_2:
                        for pos in range(len(df_res)):
                            if df_res.loc[pos, "ID_Partida"] == df_part.loc[fila, "ID_Partida"]:
                                fecha = df_part.loc[fila, "Fecha"]
                                orden = fecha[6:] + fecha[3:5] + fecha[:2]
                                if codigo == id_1:
                                    puntos = int(df_res.loc[pos, "Puntos1"])
                                else:
                                    puntos = int(df_res.loc[pos, "Puntos2"])
                                historial.append({"Orden": orden, "Fecha": fecha,
                                                  "Puntos": puntos})
                                break
            if len(historial) == 0:
                return None
            df_hist = pd.DataFrame(historial)
            df_hist = df_hist.sort_values("Orden")
            fechas = df_hist["Fecha"].tolist()
            acumulados = []
            total = 0
            for puntos in df_hist["Puntos"]:
                total = total + puntos
                acumulados.append(total)
            return fechas, acumulados
        elif grafico == "resumen":
            df = self.leer_excel(self.__resultados)
            if len(df) == 0:
                return None
            victorias = 0
            empates = 0
            derrotas = 0
            for fila in range(len(df)):
                if df.loc[fila, "Empate"] == True:
                    empates = empates + 2
                else:
                    victorias = victorias + 1
                    derrotas = derrotas + 1
            return [victorias, empates, derrotas]
        elif grafico == "jugador_resultados":
            if self.inscrito("J", codigo) == False:
                return None
            datos = self.datos_part("J", codigo)
            return [datos["Victorias"], datos["Empates"], datos["Derrotas"]]
        return None

# =====================================================
# MOSTRAR ARCHIVOS REALES O REPORTES (SIN DATAFRAMES)
# =====================================================
def mostrar_reporte(gestor, reporte):
    contenido = gestor.calcular_ranking(reporte, "texto")
    if contenido is None:
        print("\nTodavia no existen datos para mostrar.")
    else:
        print("\nReporte:", reporte.replace("_", " "))
        print(contenido)

# =====================================================
# REGISTRO DE JUGADORES
# =====================================================
def reg_jugador(gestor):
    print("\n=========== REGISTRAR JUGADOR ===========")
    print("Escriba 'salir' para cancelar.")
    codigo = input("ID: ").strip()
    if codigo.lower() == "salir":
        return
    nick = input("Nickname: ").strip()
    if nick.lower() == "salir":
        return
    edad = input("Edad: ").strip()
    if edad.lower() == "salir":
        return
    nombre = input("Nombre: ").strip()
    if nombre.lower() == "salir":
        return
    apellido = input("Apellido: ").strip()
    if apellido.lower() == "salir":
        return
    juego = elegir_juego()
    if juego == None:
        return

    jugador = Jugador(codigo, nick, edad, nombre, apellido, juego)
    if validar_jug(jugador) == False:
        print("Registro cancelado.")
        return

    while gestor.buscar_jug(jugador.id_jugador) != None:
        print("El ID ya existe.")
        jugador.id_jugador = input("Ingrese otro ID o 'salir': ")
        if jugador.cancelado == True:
            return
    while gestor.buscar_jug(None, jugador.nickname) != None:
        print("El nickname ya existe.")
        jugador.nickname = input("Ingrese otro nickname o 'salir': ")
        if jugador.cancelado == True:
            return

    gestor.guardar_excel("Jugadores.xlsx", {
        "ID": jugador.id_jugador, "Nickname": jugador.nickname,
        "Edad": jugador.edad, "Nombre": jugador.nombre,
        "Apellido": jugador.apellido, "Juego": jugador.juego
    })
    print("\nJugador registrado y guardado en Jugadores.xlsx.")


# =====================================================
# REGISTRO DE EQUIPOS
# =====================================================
def reg_equipo(gestor):
    print("\n=========== REGISTRAR EQUIPO ===========")
    codigo = input("ID del equipo o 'salir': ").strip()
    if codigo.lower() == "salir":
        return
    nombre = input("Nombre del equipo o 'salir': ").strip()
    if nombre.lower() == "salir":
        return
    equipo = Equipo(codigo, nombre)
    if validar_eq(equipo) == False:
        return

    while gestor.buscar_equipo(equipo.id_equipo) != None:
        print("Ese ID ya existe.")
        equipo.id_equipo = input("Ingrese otro ID o 'salir': ")
        if equipo.cancelado == True:
            return

    while True:
        id_cap = input("ID del capitan o 'salir': ").strip()
        if id_cap.lower() == "salir":
            return
        capitan = gestor.buscar_jug(id_cap)
        if capitan != None:
            break
        print("El jugador no existe.")

    equipo.asignar_capitan(capitan)
    gestor.guardar_excel("Equipos.xlsx", {
        "ID": equipo.id_equipo, "Nombre": equipo.nombre,
        "ID_Capitan": equipo.capitan.id_jugador, "Juego": equipo.juego
    })
    gestor.guardar_excel("Integrantes.xlsx", {
        "ID_Equipo": equipo.id_equipo, "ID_Jugador": capitan.id_jugador
    })
    print("Equipo registrado correctamente.")


def agregar_jug_eq(gestor):
    print("\n=========== AGREGAR INTEGRANTE ===========")
    codigo = input("ID del equipo o 'salir': ").strip()
    if codigo.lower() == "salir":
        return
    equipo = gestor.buscar_equipo(codigo)
    if equipo == None:
        print("Equipo no encontrado.")
        return
    id_jug = input("ID del jugador o 'salir': ").strip()
    if id_jug.lower() == "salir":
        return
    jugador = gestor.buscar_jug(id_jug)
    if jugador == None:
        print("Jugador no encontrado.")
        return
    if equipo.agregar_jugador(jugador) == True:
        gestor.guardar_excel("Integrantes.xlsx", {
            "ID_Equipo": equipo.id_equipo, "ID_Jugador": jugador.id_jugador
        })
        print("Integrante registrado en Integrantes.xlsx.")


def menu_equipos(gestor):
    while True:
        print("\n============= MENU DE EQUIPOS =============")
        print("1. Registrar equipo")
        print("2. Agregar jugador")
        print("3. Ver equipos")
        print("4. Volver")
        opcion = input("Opcion: ").strip()
        if opcion == "1":
            reg_equipo(gestor)
        elif opcion == "2":
            agregar_jug_eq(gestor)
        elif opcion == "3":
            ids = gestor.calcular_ranking("equipos_registrados", "codigos")
            for codigo in ids:
                equipo = gestor.buscar_equipo(codigo)
                if equipo != None:
                    equipo.mostrar_equipo()
        elif opcion == "4":
            break
        else:
            print("Opcion incorrecta.")


# =====================================================
# INSCRIPCIONES
# =====================================================
def menu_torneo(gestor):
    while True:
        print("\n============= INSCRIPCIONES =============")
        print("1. Inscribir jugador")
        print("2. Inscribir equipo")
        print("3. Ver inscritos")
        print("4. Volver")
        opcion = input("Opcion: ").strip()
        if opcion == "4":
            break
        elif opcion == "3":
            mostrar_reporte(gestor, "inscritos")
        elif opcion == "1" or opcion == "2":
            if opcion == "1":
                tipo = "J"
            else:
                tipo = "E"
            codigo = input("ID del participante o 'salir': ").strip()
            if codigo.lower() == "salir":
                continue
            if tipo == "J":
                participante = gestor.buscar_jug(codigo)
            else:
                participante = gestor.buscar_equipo(codigo)
            if participante == None:
                print("El participante no esta registrado.")
            elif gestor.inscrito(tipo, codigo) == True:
                print("El participante ya esta inscrito.")
            else:
                gestor.guardar_excel("Inscripciones.xlsx", {
                    "Tipo": tipo, "ID_Part": codigo
                })
                print("Participante inscrito correctamente.")
        else:
            print("Opcion incorrecta.")


# =====================================================
# PARTIDAS Y RESULTADOS
# =====================================================
def nom_part(partida, participante):
    if partida.tipo == "J":
        return participante.nickname
    return participante.nombre


def mostrar_partida(partida):
    print("\n--------------------------------------")
    print("Partida:", partida.id_partida)
    print("Juego:", partida.juego)
    print("Ronda:", partida.ronda)
    print("Fecha:", partida.fecha)
    print("Hora:", partida.hora)
    print(nom_part(partida, partida.participante_1), "VS",
          nom_part(partida, partida.participante_2))
    if partida.finalizada == True:
        print("Marcador:", partida.marcador_1, "-", partida.marcador_2)
        if partida.empate == True:
            print("Resultado: Empate")
        else:
            print("Ganador:", nom_part(partida, partida.ganador))
        print("Puntos:", partida.puntos_1, "-", partida.puntos_2)
    else:
        print("Estado: Pendiente")
    print("--------------------------------------")


def reg_partida(gestor):
    print("\n============= REGISTRAR PARTIDA =============")
    print("1. Entre jugadores")
    print("2. Entre equipos")
    print("3. Regresar")
    opcion = input("Opcion: ").strip()
    if opcion == "1":
        tipo = "J"
    elif opcion == "2":
        tipo = "E"
    else:
        return

    codigo = input("ID de la partida o 'salir': ").strip()
    if codigo.lower() == "salir":
        return
    while gestor.buscar_part(codigo) != None:
        print("Ya existe una partida con ese ID.")
        codigo = input("Ingrese otro ID o 'salir': ").strip()
        if codigo.lower() == "salir":
            return

    while True:
        id_1 = input("ID del primer participante o 'salir': ").strip()
        if id_1.lower() == "salir":
            return
        if gestor.inscrito(tipo, id_1) == True:
            if tipo == "J":
                p1 = gestor.buscar_jug(id_1)
            else:
                p1 = gestor.buscar_equipo(id_1)
            if p1 != None:
                break
        print("El primer participante no esta inscrito.")

    while True:
        id_2 = input("ID del segundo participante o 'salir': ").strip()
        if id_2.lower() == "salir":
            return
        if gestor.inscrito(tipo, id_2) == False:
            print("El segundo participante no esta inscrito.")
            continue
        if tipo == "J":
            p2 = gestor.buscar_jug(id_2)
        else:
            p2 = gestor.buscar_equipo(id_2)
        if p2 == None:
            print("El participante no existe.")
        elif id_1 == id_2:
            print("Los participantes deben ser diferentes.")
        elif p1.juego != p2.juego:
            print("Los participantes deben usar el mismo videojuego.")
        else:
            break

    ronda = input("Ronda o fase (o 'salir'): ").strip()
    if ronda.lower() == "salir":
        return
    fecha = input("Fecha DD/MM/AAAA (o 'salir'): ").strip()
    if fecha.lower() == "salir":
        return
    hora = input("Hora HH:MM (o 'salir'): ").strip()
    if hora.lower() == "salir":
        return

    partida = Partida(codigo, tipo, p1, p2, fecha, hora, ronda)
    if partida.cancelado == True:
        print("Registro cancelado.")
        return
    if partida.tipo == "J":
        id_1 = partida.participante_1.id_jugador
        id_2 = partida.participante_2.id_jugador
    else:
        id_1 = partida.participante_1.id_equipo
        id_2 = partida.participante_2.id_equipo
    gestor.guardar_excel("Partidas.xlsx", {
        "ID_Partida": partida.id_partida, "Tipo": partida.tipo,
        "Participante1": id_1, "Participante2": id_2,
        "Juego": partida.juego, "Fecha": partida.fecha,
        "Hora": partida.hora, "Ronda": partida.ronda
    })
    print("Partida registrada correctamente.")
    mostrar_partida(partida)


def reg_resultado(gestor):
    print("\n============= REGISTRAR RESULTADO =============")
    codigo = input("ID de la partida o 'salir': ").strip()
    if codigo.lower() == "salir":
        return
    partida = gestor.buscar_part(codigo)
    if partida == None:
        print("La partida no existe.")
        return
    if partida.finalizada == True:
        print("La partida ya tiene un resultado.")
        return
    mostrar_partida(partida)
    m1 = input("Marcador del primer participante o 'salir': ").strip()
    if m1.lower() == "salir":
        return
    m2 = input("Marcador del segundo participante o 'salir': ").strip()
    if m2.lower() == "salir":
        return

    if partida.guardar_res(m1, m2) == True:
        ganador = None
        if partida.ganador != None:
            if partida.tipo == "J":
                ganador = partida.ganador.id_jugador
            else:
                ganador = partida.ganador.id_equipo
        gestor.guardar_excel("Resultados.xlsx", {
            "ID_Partida": partida.id_partida,
            "Marcador1": partida.marcador_1,
            "Marcador2": partida.marcador_2,
            "Ganador": ganador,
            "Empate": partida.empate,
            "Puntos1": partida.puntos_1,
            "Puntos2": partida.puntos_2,
            "Finalizada": partida.finalizada
        })
        print("Resultado guardado en Resultados.xlsx.")
        mostrar_partida(partida)


# =====================================================
# RANKINGS Y REPORTES: CALCULADOS A PARTIR DE LOS 6 EXCEL
# =====================================================
def menu_ranking(gestor):
    while True:
        print("\n============= MENU DE RANKING =============")
        print("1. Ranking de jugadores por puntos")
        print("2. Ranking de equipos por puntos")
        print("3. Volver")
        opcion = input("Opcion: ").strip()
        if opcion == "1":
            mostrar_reporte(gestor, "ranking_jugadores")
        elif opcion == "2":
            mostrar_reporte(gestor, "ranking_equipos")
        elif opcion == "3":
            break
        else:
            print("Opcion incorrecta.")


def menu_reportes(gestor):
    while True:
        print("\n============= MENU DE REPORTES =============")
        print("1. Jugador con mas victorias")
        print("2. Equipo con mas victorias")
        print("3. Mayor porcentaje de victorias")
        print("4. Promedio de puntos por partida")
        print("5. Partidas jugadas por participante")
        print("6. Videojuego con mas partidas")
        print("7. Participante con mas empates")
        print("8. Ver jugadores registrados")
        print("9. Volver")
        opcion = input("Opcion: ").strip()
        if opcion == "1":
            mostrar_reporte(gestor, "victorias_jugadores")
        elif opcion == "2":
            mostrar_reporte(gestor, "victorias_equipos")
        elif opcion == "3":
            mostrar_reporte(gestor, "porcentaje_victorias")
        elif opcion == "4":
            mostrar_reporte(gestor, "promedio_puntos")
        elif opcion == "5":
            mostrar_reporte(gestor, "partidas_participante")
        elif opcion == "6":
            mostrar_reporte(gestor, "partidas_videojuego")
        elif opcion == "7":
            mostrar_reporte(gestor, "empates_participante")
        elif opcion == "8":
            mostrar_reporte(gestor, "jugadores_registrados")
        elif opcion == "9":
            break
        else:
            print("Opcion incorrecta.")


# =====================================================
# GRAFICOS CON MATPLOTLIB: SOLO DIBUJAR DATOS PREPARADOS
# =====================================================
def grafico_bar(gestor, archivo, col_nom, col_val, titulo):
    datos = gestor.datos_graficos("columnas", archivo, col_nom, col_val)
    if datos is None:
        print("No hay datos para graficar.")
        return
    nombres, valores = datos
    plt.figure(figsize=(10, 5))
    plt.bar(nombres, valores)
    plt.title(titulo)
    plt.xlabel(col_nom)
    plt.ylabel(col_val)
    plt.xticks(rotation=25)
    plt.tight_layout()
    plt.show()


def grafico_pie(gestor, archivo, col_nom, col_val, titulo):
    datos = gestor.datos_graficos("columnas", archivo, col_nom, col_val)
    if datos is None:
        print("No hay datos para graficar.")
        return
    nombres, valores = datos
    if sum(valores) == 0:
        print("Todavia no hay valores para el grafico.")
        return
    plt.figure(figsize=(8, 6))
    plt.pie(valores, labels=nombres, autopct="%0.1f%%")
    plt.title(titulo)
    plt.axis("equal")
    plt.tight_layout()
    plt.show()


def grafico_porc_jug(gestor):
    datos = gestor.datos_graficos("porcentajes")
    if datos is None:
        print("No hay partidas finalizadas para graficar.")
        return
    nombres, victorias, empates, derrotas = datos
    base_derrotas = []
    for pos in range(len(victorias)):
        base_derrotas.append(victorias[pos] + empates[pos])
    plt.figure(figsize=(12, 6))
    plt.bar(nombres, victorias, label="Victorias")
    plt.bar(nombres, empates, bottom=victorias, label="Empates")
    plt.bar(nombres, derrotas, bottom=base_derrotas, label="Derrotas")
    plt.title("Porcentaje de victorias, empates y derrotas por jugador")
    plt.xlabel("Jugadores")
    plt.ylabel("Porcentaje (%)")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.show()


def grafico_prom_juegos(gestor):
    datos = gestor.datos_graficos("promedio_juegos")
    if datos is None:
        print("No hay partidas finalizadas para graficar.")
        return
    nombres, promedios = datos
    plt.figure(figsize=(10, 5))
    plt.bar(nombres, promedios)
    plt.title("Promedio de puntos entregados por partida y videojuego")
    plt.xlabel("Videojuegos")
    plt.ylabel("Puntos promedio por partida")
    plt.xticks(rotation=25)
    plt.tight_layout()
    plt.show()


def grafico_jugados(gestor):
    datos = gestor.datos_graficos("jugadores_juego")
    if datos is None:
        print("No hay jugadores.")
        return
    nombres, cantidades = datos
    plt.figure(figsize=(8, 6))
    plt.pie(cantidades, labels=nombres, autopct="%0.1f%%")
    plt.title("Jugadores registrados por videojuego")
    plt.axis("equal")
    plt.show()


def grafico_evol(gestor):
    codigo = input("ID del jugador inscrito: ").strip()
    if gestor.inscrito("J", codigo) == False:
        print("El jugador no esta inscrito.")
        return
    datos = gestor.datos_graficos("evolucion", codigo=codigo)
    if datos is None:
        print("Ese jugador todavia no tiene partidas finalizadas.")
        return
    fechas, acumulados = datos
    plt.figure(figsize=(10, 5))
    plt.plot(fechas, acumulados)
    plt.title("Evolucion de puntos del jugador " + codigo)
    plt.xlabel("Fechas")
    plt.ylabel("Puntos acumulados")
    plt.xticks(rotation=30)
    plt.grid(True)
    plt.tight_layout()
    plt.show()


def grafico_resumen(gestor):
    valores = gestor.datos_graficos("resumen")
    if valores is None:
        print("No existen resultados.")
        return
    plt.figure(figsize=(8, 6))
    plt.pie(valores, labels=["Victorias", "Empates", "Derrotas"],
            autopct="%0.1f%%")
    plt.title("Distribucion de resultados de los participantes")
    plt.axis("equal")
    plt.show()


def grafico_jug_res(gestor):
    codigo = input("ID del jugador inscrito: ").strip()
    if gestor.inscrito("J", codigo) == False:
        print("El jugador no esta inscrito.")
        return
    valores = gestor.datos_graficos("jugador_resultados", codigo=codigo)
    if valores is None or sum(valores) == 0:
        print("No hay resultados de este jugador.")
        return
    plt.figure(figsize=(8, 6))
    plt.pie(valores, labels=["Victorias", "Empates", "Derrotas"],
            autopct="%0.1f%%")
    plt.title("Resultados del jugador " + codigo)
    plt.axis("equal")
    plt.show()


def menu_graficos(gestor):
    while True:
        print("\n============= MENU DE GRAFICOS =============")
        print("1. Ranking de jugadores (barras)")
        print("2. Ranking de equipos (barras)")
        print("3. Victorias de jugadores (barras)")
        print("4. Victorias de equipos (barras)")
        print("5. Porcentaje de victorias, empates y derrotas (barras)")
        print("6. Promedio de puntos por videojuego (barras)")
        print("7. Partidas por participante (barras)")
        print("8. Partidas por videojuego (pastel)")
        print("9. Empates por participante (barras)")
        print("10. Jugadores por videojuego (pastel)")
        print("11. Evolucion de puntos (lineas)")
        print("12. Distribucion de resultados (pastel)")
        print("13. Resultados de un jugador (pastel)")
        print("14. Volver")
        opcion = input("Opcion: ").strip()
        if opcion == "1":
            grafico_bar(gestor, "ranking_jugadores", "Nombre", "Puntos", "Ranking de jugadores")
        elif opcion == "2":
            grafico_bar(gestor, "ranking_equipos", "Nombre", "Puntos", "Ranking de equipos")
        elif opcion == "3":
            grafico_bar(gestor, "victorias_jugadores", "Nombre", "Victorias", "Victorias de jugadores")
        elif opcion == "4":
            grafico_bar(gestor, "victorias_equipos", "Nombre", "Victorias", "Victorias de equipos")
        elif opcion == "5":
            grafico_porc_jug(gestor)
        elif opcion == "6":
            grafico_prom_juegos(gestor)
        elif opcion == "7":
            grafico_bar(gestor, "partidas_participante", "Nombre", "Jugadas", "Partidas jugadas")
        elif opcion == "8":
            grafico_pie(gestor, "partidas_videojuego", "Juego", "Partidas", "Partidas por videojuego")
        elif opcion == "9":
            grafico_bar(gestor, "empates_participante", "Nombre", "Empates", "Empates por participante")
        elif opcion == "10":
            grafico_jugados(gestor)
        elif opcion == "11":
            grafico_evol(gestor)
        elif opcion == "12":
            grafico_resumen(gestor)
        elif opcion == "13":
            grafico_jug_res(gestor)
        elif opcion == "14":
            break
        else:
            print("Opcion incorrecta.")

# =====================================================
# PROGRAMA PRINCIPAL
# =====================================================
gestor = GestorExcel()

while True:
    print("\n====================================")
    print("       TORNEO DE VIDEOJUEGOS")
    print("====================================")
    print("1. Registrar jugador")
    print("2. Registrar equipo")
    print("3. Inscribir participante")
    print("4. Registrar partida")
    print("5. Registrar resultado")
    print("6. Ver ranking")
    print("7. Ver reportes")
    print("8. Ver graficos")
    print("9. Salir")
    print("====================================")
    opcion = input("Seleccione una opcion: ").strip()
    if opcion == "1":
        reg_jugador(gestor)
    elif opcion == "2":
        menu_equipos(gestor)
    elif opcion == "3":
        menu_torneo(gestor)
    elif opcion == "4":
        reg_partida(gestor)
    elif opcion == "5":
        reg_resultado(gestor)
    elif opcion == "6":
        menu_ranking(gestor)
    elif opcion == "7":
        menu_reportes(gestor)
    elif opcion == "8":
        menu_graficos(gestor)
    elif opcion == "9":
        print("\nPrograma finalizado.")
        break
    else:
        print("Opcion incorrecta.")
