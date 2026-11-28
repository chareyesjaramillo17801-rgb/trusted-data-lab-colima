# E3 - Diagnostico de captura y acciones correctivas

Fecha: 2026-11-28.

## IN-01 - Fiabilidad de captura

Ventana evaluada: 14 al 27 de noviembre de 2026, UTC.

- Ejecuciones programadas registradas: 14.
- Ejecuciones exitosas: 13.
- Ejecuciones fallidas: 1.
- Tasa de exito: 92.86%.
- Dias UTC con ejecucion exitosa: 12 de 14.
- Cumplimiento diario: 85.71%.
- Objetivo: 95%.
- Resultado: NO CUMPLE.

Se registro un fallo el 18 de noviembre.
El 23 no presenta inicios registrados en UTC
y el 24 presenta dos ejecuciones exitosas.

Estos indicadores no equivalen a una medicion
continua de disponibilidad temporal.

Estado: abierto, con acciones correctivas en curso.

## IN-02 - Cobertura temporal

Periodo: enero de 2010 a agosto de 2026.

- Municipios evaluados: 10.
- Meses por municipio: 200.
- Combinaciones municipio-mes posibles: 2000.
- Combinaciones observadas: 849.
- Combinaciones ausentes: 1151.
- Cobertura temporal: 42.45%.

La ausencia de registros no demuestra ausencia
de actividad inmobiliaria.

No se imputaron ceros a los periodos ausentes.

Estado: parcialmente atendido.
Pendiente incorporar la advertencia y los meses
observados en los productos de consulta.

## IN-03 - Redundancia

- Capturas historicas: 26.
- Contenidos canonicos unicos: 1.
- Capturas redundantes: 25.
- Redundancia: 96.1538%.
- Bytes redundantes: 11863075.

Se implemento la comparacion mediante SHA256
canonico, independiente del orden de los registros.

Las consultas sin cambios conservan metadatos
y una referencia al archivo existente.

Las capturas historicas no fueron eliminadas.

La prueba automatizada de captura repetida
confirmo que dos consultas equivalentes generan
un solo archivo de datos y dos metadatos.

Estado: corregido localmente.
Pendiente verificar en GitHub Actions.

## IN-04 - Robustez

Acciones implementadas:

- Reintentos ante fallos temporales.
- Espera incremental entre reintentos.
- Respeto de Retry-After.
- Validacion previa al almacenamiento.
- Rechazo de campos obligatorios ausentes.
- Rechazo de claves duplicadas.
- Rechazo de viviendas negativas.
- Validacion antes del paso de publicacion.

Las primeras nueve pruebas del extractor
fueron aprobadas en 1.20 segundos.

Estado: parcialmente atendido.
Pendiente verificar reintentos mediante HTTP
simulado, completar los extractores opcionales
y comprobar el workflow remoto.

## Evidencias

- resultados/calidad_e3/github_actions_captura.json
- resultados/calidad_e3/diagnostico_captura.json
- resultados/calidad_e3/redundancia_capturas.csv
- resultados/calidad_e3/cobertura_temporal_sniiv.csv
- resultados/calidad_e3/periodos_ausentes_sniiv.csv
- extractores/diagnostico_e3.py
- extractores/registro_sniiv.py
- tests/test_extractor_e3.py
- .github/workflows/captura.yml

## Actualizacion de evidencia IN-04

Fecha: 2026-11-28.

Se ejecutaron 11 pruebas automatizadas del
extractor SNIIV, todas aprobadas en 1.87 s.

La prueba test_recuperacion_http_503 simulo:

1. Primera solicitud: HTTP 503.
2. Segunda solicitud: HTTP 503.
3. Tercera solicitud: HTTP 200.

El extractor recupero correctamente los 2140
registros y aprobo la validacion.

La prueba utilizo un servidor HTTP local.
No realizo solicitudes a la API oficial.

Los tiempos de espera se desactivaron durante
la prueba para evitar demoras innecesarias.

Ruff: sin errores en los archivos evaluados.

Estado: recuperacion HTTP comprobada localmente.
Pendiente validacion del workflow remoto y
revision de los extractores opcionales.
