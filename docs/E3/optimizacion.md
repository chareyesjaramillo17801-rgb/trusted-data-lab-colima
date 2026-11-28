# E3 - Optimización medida del pipeline

## 1. Objetivo

Optimizar el pipeline del Observatorio Inmobiliario de Colima
mediante mejoras de rendimiento y robustez, sin comprometer
la calidad, granularidad ni trazabilidad de los datos.

## 2. Línea base

- Commit original: 6b53c73cc76119991445919b12223e5a9f084913.
- Fecha de evaluación local: 27 de noviembre de 2026.
- Python: 3.13.15.
- Sistema operativo: Windows 11.
- Procesadores lógicos: 12.
- Memoria RAM: 15680 MiB.
- Diez ejecuciones por etapa y un calentamiento excluido.
- Mismas fuentes Bronce, verificadas mediante SHA256.
- Medición de tiempo completo del proceso, incluyendo arranque.
- Medición del pico de memoria mediante psutil.

## 3. Optimizaciones implementadas

### OPT-E3-01. Filtrado temprano de SHF

Se seleccionan los registros de Colima antes de generar
el linaje y normalizar las columnas restantes.

Se conserva el identificador de la fila original del Excel.

### OPT-E3-02. Validación vectorizada

Se sustituye el recorrido mediante iterrows por operaciones
vectorizadas de Pandas.

Se mantienen las reglas de calidad, los motivos de rechazo,
la detección de duplicados y los esquemas de Pandera.

Se incorpora el control explícito de valores infinitos
y comparaciones con valores nulos.

### OPT-E3-03. Agrupación única

Se integran la suma trimestral de viviendas y la recuperación
de identificadores de linaje en una sola agrupación.

Se elimina una unión intermedia y se conserva el orden
determinista de los resultados.

## 4. Relación con el experimento factorial E2

El experimento E2 identificó como tratamiento ganador:

- A+: lotes de 512 registros.
- B-: sin conversión a categoría.
- C-: sin ordenamiento previo.
- D-: sin ordenamiento durante la agrupación experimental.

La mejora confirmada del experimento fue de 47.7255%.

Ese porcentaje corresponde exclusivamente al experimento
de agregación anual y no al pipeline completo.

En E3 se adopta el principio de reducir operaciones
intermedias y evitar fragmentaciones innecesarias.

No se introduce artificialmente el procesamiento por lotes
de 512 registros, porque el pipeline productivo ya procesa
el conjunto completo mediante operaciones de Pandas.

Se conserva el ordenamiento de los agregados trimestrales
para mantener la estabilidad de los identificadores Oro.

Por tanto, la adaptación es conceptual y no constituye
una implementación literal del tratamiento ganador.

## 5. Resultados cuantitativos

| Indicador | Antes | Después | Reducción |
|---|---:|---:|---:|
| Tiempo promedio (s) | 4.8802581 | 4.2037663 | 13.8618% |
| Mediana del tiempo (s) | 4.8820265 | 4.177412 | 14.4328% |
| Pico promedio RAM (MiB) | 130.12617 | 129.83399 | 0.2245% |
| Pico máximo RAM (MiB) | 130.9844 | 130.1602 | 0.6292% |
| Ejecuciones fallidas | 0 | 0 | No aplica |
| Excepciones sintéticas | 6 | 0 | 100% |
| Casos sintéticos no resueltos | 7 | 0 | 100% |

## 6. Conservación de la calidad

- SNIIV: 2140 registros válidos.
- SHF Colima: 258 registros válidos.
- Comparaciones municipales: 131 registros.
- Agregados trimestrales SNIIV: 383 registros.
- Registros rechazados en los datos reales: 0.
- Equivalencia exacta de siete archivos Parquet.
- Doce pruebas automatizadas aprobadas.
- Ruff sin errores en los módulos modificados.

## 7. Evaluación de robustez

Se evaluaron 15 escenarios sintéticos por versión.

La versión original resolvió correctamente 8 casos,
presentó 6 excepciones y dejó un defecto sin controlar.

La versión optimizada rechazó correctamente los 15 casos,
sin excepciones.

Estos resultados corresponden a los escenarios evaluados,
no a una garantía de ausencia universal de errores.

## 8. Limitaciones

La reducción de memoria observada es marginal y no se
ha demostrado su significancia estadística.

Las metas internas de reducción de tiempo del 20% y
memoria del 10% se alcanzaron parcialmente.

Los benchmarks fueron secuenciales y se ejecutaron
en un mismo equipo.

Ambos reportes muestran el commit original porque las
modificaciones E3 todavía no estaban registradas en Git.

Las huellas SHA256 identifican los archivos optimizados
conservados después de la medición.

Queda pendiente ampliar las pruebas de robustez con
registros válidos y defectuosos dentro de un mismo lote.

## 9. Evidencias

- [Benchmark original](../../resultados/rendimiento_e3/resumen_antes.json)
- [Benchmark optimizado](../../resultados/rendimiento_e3/resumen_despues.json)
- [Comparativa CSV](../../resultados/rendimiento_e3/comparativa.csv)
- [Comparativa JSON](../../resultados/rendimiento_e3/comparativa.json)
- [Pruebas de robustez](../../resultados/rendimiento_e3/robustez.csv)
- [Manifiesto de fuentes](../../resultados/rendimiento_e3/fuentes.json)
- [SHA256 del código optimizado](../../resultados/rendimiento_e3/codigo_optimizado_sha256.csv)
- [Programa de benchmark](../../experimentos/benchmark_e3.py)
- [Programa de robustez](../../experimentos/robustez_e3.py)
- [Experimento factorial E2](../../resultados/estadistica_e2/resumen.json)
