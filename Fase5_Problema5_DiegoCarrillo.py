"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Estudiante: Diego Andrés Carrillo Camacho

Problema 5: Horas trabajadas por un equipo durante la semana.

Una matriz registra las horas trabajadas por cada recurso con el formato
[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes].
El programa calcula el total de horas semanales de cada recurso y clasifica
su jornada:
    - Total mayor a 40 horas  -> "Sobretiempo"
    - Total de 40 horas o menos -> "Horario estándar"
"""

# ---------------------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------------------
UMBRAL_HORAS = 40          # Límite de horas de la jornada estándar semanal
MAX_HORAS_DIA = 24         # Un día no puede tener más de 24 horas
CANTIDAD_RECURSOS = 4      # El enunciado pide una matriz con 4 recursos
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]


# ---------------------------------------------------------------------------
# Datos iniciales
# ---------------------------------------------------------------------------
def crear_matriz_inicial():
    """Retorna la matriz de horas con 4 recursos.

    Cada fila tiene el formato:
    [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    """
    return [
        ["Ana Gómez", 8, 8, 8, 8, 8],
        ["Carlos Ruiz", 9, 10, 8, 9, 7],
        ["Laura Méndez", 7, 8, 6, 8, 7],
        ["Jorge Peña", 10, 9.5, 9, 8.5, 8],
    ]


# ---------------------------------------------------------------------------
# Lógica de negocio
# ---------------------------------------------------------------------------
def calcular_total_horas(registro):
    """Suma las horas de lunes a viernes de un recurso.

    registro: lista [nombre, h_lunes, h_martes, h_miercoles, h_jueves, h_viernes]
    Retorna el total de horas de la semana.
    """
    total = 0
    for columna in range(1, len(registro)):   # La columna 0 es el nombre
        total = total + registro[columna]
    return round(total, 2)


def clasificar_jornada(total_horas):
    """Clasifica la jornada según el total de horas semanales."""
    if total_horas > UMBRAL_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def evaluar_recurso(registro):
    """Calcula el total semanal de un recurso y clasifica su jornada.

    Retorna una tupla (total_horas, clasificacion).
    """
    total_horas = calcular_total_horas(registro)
    clasificacion = clasificar_jornada(total_horas)
    return total_horas, clasificacion


# ---------------------------------------------------------------------------
# Entrada de datos (opción 2 del menú)
# ---------------------------------------------------------------------------
def leer_nombre(numero):
    """Pide el nombre de un recurso hasta que no esté vacío."""
    nombre = input(f"\nNombre del recurso {numero}: ").strip()
    while nombre == "":
        print("  El nombre no puede estar vacío.")
        nombre = input(f"Nombre del recurso {numero}: ").strip()
    return nombre


def leer_horas(nombre, dia):
    """Pide las horas de un día y valida que sean un número entre 0 y 24."""
    while True:
        texto = input(f"  Horas de {nombre} el {dia}: ").strip().replace(",", ".")
        try:
            horas = float(texto)
        except ValueError:
            print("  Valor no válido. Escriba un número, por ejemplo 8 o 7.5.")
            continue
        if horas < 0 or horas > MAX_HORAS_DIA:
            print(f"  Las horas deben estar entre 0 y {MAX_HORAS_DIA}.")
        else:
            return horas


def registrar_recursos():
    """Construye por teclado una matriz con CANTIDAD_RECURSOS recursos."""
    matriz = []
    for numero in range(1, CANTIDAD_RECURSOS + 1):
        nombre = leer_nombre(numero)
        fila = [nombre]
        for dia in DIAS:
            fila.append(leer_horas(nombre, dia))
        matriz.append(fila)
    return matriz


# ---------------------------------------------------------------------------
# Salida
# ---------------------------------------------------------------------------
def formatear_horas(horas):
    """Muestra 8 en lugar de 8.0 y conserva los decimales cuando existen."""
    return f"{horas:g}"


def mostrar_registro(matriz):
    """Muestra la matriz de horas por día."""
    print("\nREGISTRO DE HORAS POR DÍA")
    encabezado = f"{'Recurso':<16}"
    for dia in DIAS:
        encabezado = encabezado + f"{dia[:3]:>6}"
    print(encabezado)
    print("-" * len(encabezado))
    for registro in matriz:
        linea = f"{registro[0]:<16}"
        for columna in range(1, len(registro)):
            linea = linea + f"{formatear_horas(registro[columna]):>6}"
        print(linea)


def mostrar_informe(matriz):
    """Muestra nombre, total semanal y clasificación de cada recurso,
    y un resumen del equipo."""
    print("\nINFORME DE JORNADA LABORAL SEMANAL")
    print(f"(Umbral: más de {UMBRAL_HORAS} horas = Sobretiempo)")
    print(f"{'Recurso':<16}{'Total horas':>12}   {'Clasificación'}")
    print("-" * 47)

    total_equipo = 0
    recursos_sobretiempo = 0
    for registro in matriz:
        total_horas, clasificacion = evaluar_recurso(registro)
        print(f"{registro[0]:<16}{formatear_horas(total_horas):>12}   {clasificacion}")
        total_equipo = total_equipo + total_horas
        if clasificacion == "Sobretiempo":
            recursos_sobretiempo = recursos_sobretiempo + 1

    print("-" * 47)
    print(f"Horas totales del equipo: {formatear_horas(round(total_equipo, 2))}")
    print(f"Recursos con sobretiempo: {recursos_sobretiempo} de {len(matriz)}")


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------
def mostrar_menu():
    """Muestra las opciones y retorna la opción digitada."""
    print("\n========== CONTROL DE HORAS SEMANALES ==========")
    print("1. Ver informe con los datos iniciales")
    print("2. Ingresar las horas de 4 recursos por teclado")
    print("3. Salir")
    return input("Seleccione una opción (1-3): ").strip()


def main():
    """Controla el menú del programa hasta que el usuario elige salir."""
    opcion = ""
    while opcion != "3":
        opcion = mostrar_menu()
        if opcion == "1":
            matriz = crear_matriz_inicial()
            mostrar_registro(matriz)
            mostrar_informe(matriz)
        elif opcion == "2":
            matriz = registrar_recursos()
            mostrar_registro(matriz)
            mostrar_informe(matriz)
        elif opcion == "3":
            print("Programa finalizado.")
        else:
            print("Opción no válida. Digite 1, 2 o 3.")


if __name__ == "__main__":
    main()
