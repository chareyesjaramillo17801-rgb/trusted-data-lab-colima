# Diccionario de datos — Oro

- `registros_trimestrales.parquet`: `municipio` (texto), `año` (entero), `trimestre` (1-4), `viviendas` (suma de registros SNIIV mensuales por municipio y trimestre).
- `indice_shf_colima.parquet`: columnas originales SHF y `nivel_geografico` (`estatal` o `municipal`), `fecha` (inicio del trimestre).
- `comparacion_municipal.parquet`: `municipio`, `año`, `trimestre`, `viviendas`, `indice_shf` (índice, no precio monetario). Solo intersección de periodos y municipios presentes en ambas fuentes.
- `reporte_calidad.json`: procedencia y conteos de aceptados/rechazados.

## Ampliacion E3 - 28 de noviembre de 2026

Se genero un diccionario ampliado de siete
productos tabulares de la capa Oro.

- Productos documentados: 7.
- Campos documentados: 113.
- Campos sin descripcion: 0.
- Se incluyen campos de linaje, tipos observados
  y cantidades de valores nulos.

Evidencia:
resultados/calidad_e3/diccionario_oro_ampliado.csv

Generador:
pipeline/diccionario_oro_ampliado.py

Este diccionario complementa la documentacion
original y el diccionario de publicacion E3.

Los tipos corresponden a los archivos
inspeccionados durante la generacion.
