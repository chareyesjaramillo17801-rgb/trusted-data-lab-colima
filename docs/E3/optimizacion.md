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

### OPT-E3-04. Restauración de tipos numéricos

Se restauran los tipos enteros y flotantes después de separar
los registros válidos de los defectuosos. Esto evita errores
de Pandera cuando un lote contiene valores incompatibles.

La corrección se documenta en [DEF-E3-001](DEF-E3-001.md).

### OPT-E3-05. Motor de lectura Calamine

El perfilado mediante cProfile identificó la lectura del Excel
SHF como un cuello de botella del pipeline.

Se compararon openpyxl y python-calamine 0.10.0 mediante
diez mediciones alternadas por motor.

Ambos produjeron exactamente los mismos 10406 registros,
incluyendo valores, tipos de datos y orden.

El tiempo promedio de lectura pasó de 1.2796 a 0.1954 segundos,
una reducción del 84.73%.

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

## 5. Resultados cuantitativos definitivos

Se ejecutaron diez mediciones por versión, alternando el
pipeline original y el optimizado en directorios temporales
independientes, con las mismas fuentes y entorno Python.

Se excluyó una ejecución de calentamiento por versión.

| Indicador | Antes | Después | Reducción |
|---|---:|---:|---:|
| Tiempo promedio (s) | 6.045817 | 3.706918 | 38.6862% |
| Mediana del tiempo (s) | 5.970556 | 3.694878 | 38.1150% |
| Pico promedio RAM (MiB) | 129.783594 | 125.179297 | 3.5477% |
| Pico máximo RAM (MiB) | 130.242188 | 125.640625 | 3.5331% |
| Ejecuciones fallidas | 0 | 0 | No aplica |
| Excepciones sintéticas | 6 | 0 | 100% |
| Casos sintéticos no resueltos | 7 | 0 | 100% |

Las diez ejecuciones optimizadas fueron más rápidas que
sus correspondientes ejecuciones originales.

El ahorro promedio fue de aproximadamente 2.339 segundos
por ejecución.

## 6. Conservación de la calidad

- SNIIV: 2140 registros válidos.
- SHF Colima: 258 registros válidos.
- Comparaciones municipales: 131 registros.
- Agregados trimestrales SNIIV: 383 registros.
- Registros rechazados en los datos reales: 0.
- Equivalencia exacta de siete archivos Parquet.
- Veinticuatro pruebas automatizadas aprobadas.
- Ruff sin errores en los módulos modificados.

## 7. Evaluación de robustez

Se evaluaron 15 escenarios sintéticos individuales por versión.

La versión original resolvió correctamente 8 casos,
presentó 6 excepciones y dejó un defecto sin controlar.

La versión optimizada rechazó correctamente los 15 casos,
sin excepciones.

Adicionalmente, se ejecutaron 12 pruebas con lotes mixtos
de registros válidos y defectuosos.

Estas pruebas detectaron DEF-E3-001, corregido mediante
la restauración de tipos numéricos después de la cuarentena.

Las 12 pruebas de lotes mixtos fueron aprobadas tras la
corrección y forman parte de las 24 pruebas automatizadas.

Los resultados se limitan a los escenarios evaluados.

## 8. Limitaciones y decisiones

La meta interna de reducción de tiempo del 20% fue superada.
La meta interna de reducción de memoria del 10% no se alcanzó.

La reducción de memoria observada fue del 3.5477%.
No se ha demostrado su significancia estadística.

Las mediciones iniciales fueron secuenciales. Una medición
intermedia presentó una regresión temporal del 14.0862%.

Se conservaron esas evidencias y se realizó un perfilado
para identificar oportunidades adicionales de optimización.

El benchmark definitivo alternó ambas versiones para reducir
la influencia de variaciones en la carga del equipo.

La versión original se recuperó desde el commit de referencia.
La versión optimizada se identificó mediante huellas SHA256.

Se verificó que las fuentes Bronce no fueron modificadas
y que los siete productos Parquet son exactamente equivalentes.

Los resultados corresponden a un equipo y una captura concreta.
No garantizan el mismo rendimiento con otros volúmenes de datos.

La mejora del 84.73% corresponde únicamente a la lectura
del Excel, no al tiempo integral del pipeline.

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

### Evidencias definitivas

- [Benchmark alternado CSV](../../resultados/rendimiento_e3/benchmark_alternado.csv)
- [Resumen definitivo CSV](../../resultados/rendimiento_e3/resumen_alternado.csv)
- [Resumen definitivo JSON](../../resultados/rendimiento_e3/resumen_alternado.json)
- [Comparación de motores Excel](../../resultados/rendimiento_e3/comparacion_motores_excel.csv)
- [Programa de benchmark alternado](../../experimentos/benchmark_alternado_e3.py)
- [Pruebas de lotes mixtos](../../tests/test_robustez_e3.py)
- [Defecto corregido](DEF-E3-001.md)

Las mediciones secuenciales anteriores se conservan como
evidencias históricas, no como resultados definitivos.
