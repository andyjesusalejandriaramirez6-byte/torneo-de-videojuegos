# Sistema de gestión de torneos de videojuegos


## Descripción

Aplicación de consola desarrollada en Python para administrar torneos de
videojuegos individuales y por equipos. Permite gestionar participantes,
programar partidas, registrar resultados y analizar el rendimiento mediante
rankings, reportes estadísticos y gráficos.

Proyecto académico del curso de Programación Orientada a Objetos de la
Universidad Peruana de Ciencias Aplicadas (UPC), correspondiente al Hito 2.

## Funcionalidades principales

- Registro de jugadores con validación de datos, ID y nickname únicos.
- Creación de equipos, asignación de capitanes y registro de integrantes.
- Inscripción de jugadores y equipos en el torneo.
- Programación de partidas por fecha, hora y ronda.
- Registro de marcadores y cálculo automático de puntos.
- Rankings individuales y por equipos.
- Reportes de victorias, empates, derrotas y rendimiento.
- 13 opciones de visualización mediante gráficos de barras, líneas y pastel.
- Persistencia de información mediante archivos Excel.

## Videojuegos compatibles

- Valorant
- League of Legends
- Dota 2
- Counter-Strike 2
- Fortnite

## Tecnologías utilizadas

- Python 3: lógica del sistema e interfaz de consola.
- Pandas: lectura, escritura y procesamiento de datos con DataFrames.
- Matplotlib: visualización de estadísticas.
- Openpyxl: dependencia para trabajar con archivos .xlsx mediante Pandas.

## Estructura del código

- **Jugador:** representa a los jugadores y valida sus datos personales.
- **Equipo:** administra capitanes, integrantes y videojuegos asociados.
- **Partida:** gestiona enfrentamientos, fechas, marcadores y puntuaciones.
- **GestorExcel:** centraliza el acceso a los archivos Excel, las consultas, los rankings y la preparación de datos estadísticos.

El proyecto aplica programación orientada a objetos, encapsulamiento,
propiedades (@property), setters, composición de objetos, manejo de
excepciones, estructuras de datos y separación de responsabilidades.

## Estructura del repositorio

```text
TF_U20261G481.py  - Código fuente principal.
Jugadores.xlsx    - Información de jugadores.
Equipos.xlsx      - Información de equipos y capitanes.
Integrantes.xlsx  - Relación entre equipos y jugadores.
Inscripciones.xlsx - Participantes inscritos.
Partidas.xlsx     - Programación de enfrentamientos.
Resultados.xlsx   - Marcadores, ganadores y puntos.
README.md         - Documentación del proyecto.
```

## Instalación y ejecución

1. Instalar Python 3.
2. Descargar o clonar el repositorio.
3. Abrir una terminal en la carpeta del proyecto.
4. Instalar las dependencias:

   ```bash
   python -m pip install pandas matplotlib openpyxl
   ```

5. Verificar que los seis archivos Excel estén en la misma carpeta que
   el programa y que contengan los encabezados correspondientes.
6. Ejecutar:

   ```bash
   python TF_U20261G481.py
   ```

   En sistemas donde el comando sea python3, utilizar python3 en su lugar.

El programa requiere los archivos Excel existentes; no los crea desde cero.
Los gráficos requieren un entorno compatible con ventanas gráficas.

## Encabezados de los archivos excel

| Archivo | Encabezados |
| --- | --- |
| `Jugadores.xlsx` | ID, Nickname, Edad, Nombre, Apellido, Juego |
| `Equipos.xlsx` | ID, Nombre, ID_Capitan, Juego |
| `Integrantes.xlsx` | ID_Equipo, ID_Jugador |
| `Inscripciones.xlsx` | Tipo, ID_Part |
| `Partidas.xlsx` | ID_Partida, Tipo, Participante1, Participante2, Juego, Fecha, Hora, Ronda |
| `Resultados.xlsx` | ID_Partida, Marcador1, Marcador2, Ganador, Empate, Puntos1, Puntos2, Finalizada |

Cada encabezado debe ocupar una columna independiente en la primera fila.
Tipo utiliza J para jugadores y E para equipos. Se recomienda conservar
los identificadores como texto para mantener sus ceros iniciales.

## Flujo de uso

1. Registrar jugadores y, si corresponde, crear equipos.
2. Inscribir a los participantes en el torneo.
3. Registrar partidas entre participantes distintos del mismo videojuego.
4. Introducir los marcadores de las partidas.
5. Consultar rankings, reportes y gráficos desde el menú principal.

Sistema de puntuación:
- Victoria: 3 puntos.
- Empate: 1 punto para cada participante.
- Derrota: 0 puntos.

## Alcance y posibles mejoras

La versión actual utiliza una interfaz de consola y almacenamiento local
mediante Excel. Como futuras mejoras se plantea incorporar una base de
datos SQLite, una interfaz gráfica, pruebas automatizadas y la creación
automática de los archivos de almacenamiento.
