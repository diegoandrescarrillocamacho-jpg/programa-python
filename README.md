# programa-python – Fase 5: Evaluación Final POA

**Curso:** Fundamentos de Programación (213022) – UNAD
**Estudiante:** Diego Andrés Carrillo Camacho
**Problema resuelto:** Problema 5 del Anexo 4 – Banco de problemas

## Problema

Una matriz registra las horas trabajadas por un equipo durante la semana con el formato:

```
[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
```

El programa calcula el total de horas semanales de cada recurso y clasifica su jornada:

| Total semanal        | Clasificación      |
|----------------------|--------------------|
| Mayor a 40 horas     | Sobretiempo        |
| 40 horas o menos     | Horario estándar   |

## Archivos

| Archivo | Contenido |
|---|---|
| `Fase5_Problema5_DiegoCarrillo.py` | Solución del problema |
| `pruebas_problema5.py` | 12 pruebas de las funciones de cálculo y clasificación |

## Cómo ejecutarlo

Requiere Python 3 (probado en Python 3.11). No usa librerías externas.

```bash
python Fase5_Problema5_DiegoCarrillo.py
python pruebas_problema5.py
```

El programa muestra un menú:

1. Ver el informe con la matriz inicial de 4 recursos.
2. Ingresar por teclado las horas de 4 recursos (con validación de datos).
3. Salir.

## Ejemplo de salida (opción 1)

```
INFORME DE JORNADA LABORAL SEMANAL
(Umbral: más de 40 horas = Sobretiempo)
Recurso          Total horas   Clasificación
-----------------------------------------------
Ana Gómez                 40   Horario estándar
Carlos Ruiz               43   Sobretiempo
Laura Méndez              36   Horario estándar
Jorge Peña                45   Sobretiempo
-----------------------------------------------
Horas totales del equipo: 164
Recursos con sobretiempo: 2 de 4
```

## Funciones principales

- `calcular_total_horas(registro)`: suma las horas de lunes a viernes con un ciclo `for`.
- `clasificar_jornada(total_horas)`: aplica la regla de las 40 horas.
- `evaluar_recurso(registro)`: calcula el total y la clasificación de un recurso.
- `mostrar_informe(matriz)`: recorre la matriz y muestra el informe del equipo.
