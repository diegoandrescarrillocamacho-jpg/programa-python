"""
Pruebas de las funciones del Problema 5 (Fase 5 - Evaluación Final POA).
Ejecutar con:  python pruebas_problema5.py
"""
from Fase5_Problema5_DiegoCarrillo import (
    calcular_total_horas,
    clasificar_jornada,
    evaluar_recurso,
    crear_matriz_inicial,
)


def probar(descripcion, obtenido, esperado):
    """Compara dos valores, muestra el resultado y retorna True si coinciden."""
    correcto = obtenido == esperado
    estado = "OK   " if correcto else "FALLA"
    print(f"[{estado}] {descripcion}: obtenido={obtenido!r}, esperado={esperado!r}")
    return correcto


def main():
    resultados = []

    # Suma de horas
    resultados.append(probar("Suma de 5 días de 8 h",
                             calcular_total_horas(["A", 8, 8, 8, 8, 8]), 40))
    resultados.append(probar("Suma con decimales",
                             calcular_total_horas(["B", 10, 9.5, 9, 8.5, 8]), 45))
    resultados.append(probar("Semana sin horas",
                             calcular_total_horas(["C", 0, 0, 0, 0, 0]), 0))

    # Clasificación y casos borde del umbral
    resultados.append(probar("Exactamente 40 h", clasificar_jornada(40), "Horario estándar"))
    resultados.append(probar("40.5 h", clasificar_jornada(40.5), "Sobretiempo"))
    resultados.append(probar("39.9 h", clasificar_jornada(39.9), "Horario estándar"))
    resultados.append(probar("0 h", clasificar_jornada(0), "Horario estándar"))

    # Función completa sobre la matriz inicial
    esperados = [
        (40, "Horario estándar"),
        (43, "Sobretiempo"),
        (36, "Horario estándar"),
        (45, "Sobretiempo"),
    ]
    matriz = crear_matriz_inicial()
    resultados.append(probar("La matriz tiene 4 recursos", len(matriz), 4))
    for registro, esperado in zip(matriz, esperados):
        resultados.append(probar(f"evaluar_recurso({registro[0]})",
                                 evaluar_recurso(registro), esperado))

    aprobadas = resultados.count(True)
    print(f"\n{aprobadas} de {len(resultados)} pruebas aprobadas.")


if __name__ == "__main__":
    main()
