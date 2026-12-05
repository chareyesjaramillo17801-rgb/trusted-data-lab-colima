# Evidencia de pruebas y ensayo

## Integración de la interfaz

Base remota verificada `9903a4c3460db1f1ddabfa40656ad8ff2b2c5df3`. La selección de interfaz consta de 22 archivos y 210,321 bytes. Las huellas de los blobs preparados en Git coincidieron con el manifiesto validado. Se conservaron cinco commits automáticos de captura y las etiquetas e0 a e3.

| Comprobación | Resultado del 4 de diciembre de 2026 |
|---|---|
| Suite histórica en Linux con Python 3.11.18 | 55/55, 988/1451 líneas, 68.0909717436% |
| FastAPI | 6/6; 20 solicitudes reales HTTP 200 |
| React | npm ci, TypeScript y build aprobados; 16 rutas en los dos temas con consola limpia |
| Seguridad | Cero vulnerabilidades conocidas en auditorías Python y npm; cero hallazgos de secretos en la selección mediante Gitleaks |
| Ruff | Aprobado en Linux nativo con modos equivalentes a Git. Los 40 EXE002 se reprodujeron exclusivamente con el montaje que marcaba archivos como ejecutables |
| Regresión histórica | 550/550 huellas originales, 772 filas E3 exactas y 10/10 huellas de publicación |
| Respaldo | Streamlit independiente comprobado con 11 indicadores y cero excepciones de aplicación en el ensayo de cierre |

[Solicitudes HTTP](http.csv) · [Manifiesto de interfaz](interfaz-sha256.csv)

## Ensayo institucional

A las 20:57 h de Colima del 4 de diciembre, SNIIV respondió HTTP 200 con 2,148 filas. El [metadato auténtico](consulta-sniiv.json) registró `sin_cambios` y apuntó al archivo del 3 de diciembre, cuyo SHA256 se verificó. La consulta no escribió un segundo archivo de datos. En React cambió la fecha de consulta mientras captura, procesamiento anterior y periodo observado se mantuvieron. Al regenerar, la fecha de procesamiento avanzó y el periodo real quedó en 2026-T3. Se aceptaron 2,148 registros SNIIV y 258 SHF; se produjeron ambas cuarentenas vacías. El corte operativo mostró 384 filas trimestrales y 52,296 viviendas registradas. El corte E3 tiene 383 filas trimestrales y 52,033 viviendas registradas. La corrida corresponde a un ensayo, sin constancia de presentación ante jurado.

## Captura continua de contingencia

La [grabación final](../plan-b-evidencia.mp4) registra una segunda ejecución de cierre en copia aislada. La consulta del 4 de diciembre a las 22:59 h devolvió HTTP 200 y 2,148 registros SNIIV con estado sin cambios. Se conservó la captura del 3 de diciembre. La validación y el pipeline procesaron 2,148 registros SNIIV y 258 SHF, ambos con cero rechazos y con 131 comparaciones Oro. React mostró la nueva fecha de procesamiento y mantuvo 2026-T3 como periodo observado. La salida real de los comandos se lee en la consola de la toma. El archivo completo se decodificó sin errores.
