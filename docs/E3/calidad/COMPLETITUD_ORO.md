# Evaluacion integral de completitud Oro - E3

## 1. Objetivo

Evaluar todos los productos de la capa Oro frente
al umbral de completitud del 95% del Sello TDL.

## 2. Alcance y metodologia

- Fecha UTC: 2026-11-29T02:19:18.593335+00:00.
- Siete productos tabulares y un producto geoespacial.
- Tres reportes JSON auxiliares verificados por separado.
- Se consideran nulos, cadenas vacias e infinitos numericos.
- Las geometrias vacias se consideran faltantes.
- No se imputaron ni modificaron los datos.
- Se verificaron las huellas SHA256 antes y despues.

Completitud bruta = celdas completas / celdas totales.

Completitud aplicable = celdas completas / celdas aplicables.

Las celdas aplicables excluyen exclusivamente los
faltantes estructurales justificados.

## 3. Resultados

| Indicador | Resultado |
|---|---:|
| Productos evaluados | 8 |
| Registros acumulados | 2940 |
| Celdas totales | 57248 |
| Celdas completas | 56892 |
| Celdas aplicables | 56892 |
| Nulos estructurales | 356 |
| Faltantes aplicables | 0 |
| Completitud bruta | 99.378144% |
| Completitud aplicable | 100.000000% |

Los registros acumulados corresponden a productos
diferentes; no representan viviendas unicas.

## 4. Resultados por producto

| Producto | Filas | Nulos | Bruta | Aplicable |
|---|---:|---:|---:|---:|
| registros_trimestrales.parquet | 383 | 0 | 100.0000% | 100.0000% |
| indice_shf_colima.parquet | 258 | 344 | 91.1111% | 100.0000% |
| comparacion_municipal.parquet | 131 | 0 | 100.0000% | 100.0000% |
| variables_analiticas_sniiv.parquet | 2140 | 0 | 100.0000% | 100.0000% |
| comparacion_modelos.csv | 8 | 8 | 93.7500% | 100.0000% |
| pronosticos_exploratorios.csv | 8 | 4 | 96.8750% | 100.0000% |
| diagnostico_ampliado.csv | 2 | 0 | 100.0000% | 100.0000% |
| municipios_colima.geojson | 10 | 0 | 100.0000% | 100.0000% |

## 5. Justificacion de faltantes estructurales

| Campo | Nulos | Justificacion |
|---|---:|---|
| Global (SHF) | 258 | Registros estatales y municipales |
| Municipio (SHF) | 86 | Agregados estatales |
| error (modelos) | 8 | Evaluaciones con metricas completas |
| origenes_backtesting | 4 | Intervalos parametricos ARIMA |
| Total | 356 | Faltantes estructurales justificados |

En pipeline/analisis_e1.py, ARIMA obtiene intervalos
mediante get_forecast y conf_int. La variable
n_calibracion se establece explicitamente en None.

Los modelos Holt utilizan bandas empiricas y registran
los origenes de calibracion correspondientes.

## 6. Evaluacion geoespacial

- Diez municipios.
- Cero geometrias nulas.
- Cero geometrias vacias.
- Cero geometrias invalidas.
- Sistema de referencia EPSG:4326.

## 7. Interpretacion y limitaciones

La completitud bruta global supera el umbral del 95%.
SHF y comparacion de modelos quedan individualmente
por debajo del umbral bruto debido a nulos estructurales.

Los ocho productos alcanzan 100% de completitud
aplicable bajo las reglas documentadas.

La aceptacion de esta metodologia corresponde al docente.
La completitud de celdas no equivale a cobertura temporal,
exactitud de los datos ni certificacion ISO/IEC 25012.

No se afirma que existan registros para todos los
municipios y periodos posibles.

## 8. Evidencias y reproduccion

- [Evaluador](../../../calidad/completitud_oro_e3.py).
- [Resumen](../../../resultados/calidad_e3/completitud_oro_e3.csv).
- [Detalle por campo](../../../resultados/calidad_e3/completitud_campos_oro_e3.csv).
- [Resultados y huellas](../../../resultados/calidad_e3/completitud_oro_e3.json).
- [Generacion de pronosticos](../../../pipeline/analisis_e1.py).

Desde la raiz del repositorio:

    python -m calidad.completitud_oro_e3
