# Relatoría final E4 · TDL Habitat

Christian Aylen Reyes Jaramillo · Modalidad individual · TecNM Campus Colima · 4 de diciembre de 2026

## 1. ¿Qué me propuse?

Integrar E0 a E3 en un observatorio que pueda reproducir las 772 filas históricas, conservar el inventario SHA256 y mostrar de forma verificable qué sucede desde una consulta institucional hasta el tablero. Para la extensión React y FastAPI fijé las puertas de 55 pruebas históricas, 68.09% de cobertura y funcionamiento de ambos cortes.

## 2. ¿Qué hice y cuándo?

Responsable de las cuatro etapas históricas y de E4: Christian Aylen Reyes Jaramillo, modalidad individual. Las fechas de los documentos y commits ubican las actividades. Las duraciones de la tabla proceden de la bitácora retrospectiva, sin entradas en la columna de minutos cronometrados.

| Fecha documentada | Actividad y evidencia | Tiempo documentado |
|---|---|---:|
| 9 de noviembre, E0 | Consolidé el planteamiento, configuré GitHub y la captura, integré SNIIV y SHF y documenté las validaciones. La entrevista de seguimiento en Tecomán fue a las 12:07 p. m. y duró aproximadamente 15 minutos; esa estimación de entrevista es distinta del total PSP. | 495 min (8 h 15 min), retrospectivos |
| 13 de noviembre, E1 | Cerré documentalmente el pipeline Bronce–Plata–Oro, la puerta y la cuarentena, las series y la comparación de pronósticos; se registraron las correcciones de dependencia y linter. | 480 min (8 h), retrospectivos |
| 22 de noviembre, E2 | A las 14:36 h quedó el commit geoespacial 1bdd739; luego se comprobó el cruce 10/10 y se documentó en 435c0c4. Se publicaron estadística en 114fddc y calidad en 5b83f12. | 360 min (6 h), retrospectivos consolidados; sin desglose cronometrado |
| 23 y 28 de noviembre, E2 | El 23 se elaboró la auditoría cruzada emitida. El 28 se documentó el cierre E2, la auditoría recibida y la referencia final del tag; el corte inicial del 22 aún identificaba la auditoría como pendiente. | Sin duración adicional separada en la bitácora |
| 27 y 28 de noviembre, E3 | El 27 se midieron tiempos de referencia, optimización y robustez. El 28 se completaron experimentos, publicación, PCA, MANOVA, tablero y evidencias de calidad. | 679 min (11 h 19 min), retrospectivos |
| 4 de diciembre, E4 | Preparé el cierre académico y probé la ampliación. El ensayo guardó el metadato de consulta a las 20:57 h. | Marca de resultado; sin duración PSP registrada |

La suma retrospectiva E0–E3 es **2,014 minutos (33 h 34 min)**. La bitácora conserva vacíos en las duraciones de corrección de los defectos. No se estimaron horas nuevas para esta relatoría.

## 3. ¿Qué decidí y por qué?

- Mantener el corte E3 inmutable y el operativo regenerable. Se descartó sustituir los resultados históricos con la captura más reciente porque alteraría reproducibilidad e interpretación.
- Separar la interfaz React de FastAPI y conservar Streamlit desplegable por sí mismo. Se descartó introducir ejecución de módulos de captura desde la API para que el servicio permanezca en lectura.
- Presentar la deduplicación como resultado demostrable. Se descartó introducir registros nuevos para simular una actualización.

## 4. ¿Qué salió mal y cómo lo corregí?

| Identificador | Fecha | Defecto y corrección documentados |
|---|---|---|
| D-01, E0 | 9 nov | La exclusión de Git impedía incorporar Bronce. Se ajustaron las reglas. |
| D-02, E0 | 9 nov | El validador elegía metadatos en vez del JSON de registros; se acotó la selección. |
| DEF-E0-003 | 9 nov | El validador no reconocía la normalización de la columna de año; se corrigió el reconocimiento, commit 4939e15. |
| DEF-E0-004 | 9 nov | El bloque mensual fuera de main provocaba NameError; se corrigió la ubicación, commit 7d36a33. |
| DEF-E1-001 | 13 nov | La restricción de pytest impedía instalar la versión requerida. Se ajustó la dependencia y se revisó la auditoría posterior. |
| DEF-E1-002 | 13 nov | Se corrigieron observaciones de Ruff documentadas en E1. |
| Incidencias E2 sin ID PSP asignado | 22 nov y cierre | Se ajustaron GeoJSON, selección municipal y linaje. La relatoría E2 distingue las incidencias de los hallazgos por investigar y conserva la incertidumbre sobre la hora de descarga SHF. |
| DEF-E3-001 | 27 nov | Tipos numéricos anómalos en lotes mixtos. Se corrigió la conversión y se verificó con robustez. |
| DEF-E3-002 | 28 nov | Observaciones de estilo en extractores históricos. Se corrigieron y verificaron. |
| DEF-E3-003 | 28 nov | La normalización de saltos de línea alteró el SHA256 de Bronce. Se conservó el contenido binario y se verificó local y remotamente. |
| DEF-E3-004 | 28 nov | Ruff detectó I001, S102 y BLE001 en el benchmark del extractor. Se ajustó y se revalidó localmente. |

En E4, fuera del registro PSP histórico, se corrigió el orden de preparación antes de pytest, el favicon 404 y el entorno de Ruff. Ninguna de esas incidencias recibió un identificador histórico retrospectivo.

## 5. ¿Qué aprendí de cada materia?

### Ingeniería de Datos

La consulta de SNIIV puede tener éxito aun cuando el contenido sea el mismo. El hash y el linaje distinguen esa consulta de una captura nueva y permiten explicar qué lote se procesó.

### Análisis Estadístico

El mapa factorial reduce seis variables a dos ejes visibles, con 69.98% de varianza explicada en conjunto. Aprendí a interpretar los perfiles leyendo también las cargas, los supuestos y los límites de la dependencia temporal.

### Calidad en los Sistemas de Información

Una prueba reproducible depende del punto de partida. La primera ejecución en frío expuso el orden necesario de preparación. Volver al workflow, verificar huellas y probar desde una copia limpia dio evidencia más clara que una ejecución sobre un entorno ya preparado.

## 6. Evidencias

[Relatoría E0](relatoria.md) · [E1](relatoria-E1.md) · [E2](relatoria-E2.md) · [E3](relatoria-E3.md) · [Registro de defectos](../calidad/defectos-individual.csv) · [Registro individual de tiempo](../calidad/tiempo-individual.csv) · [Tiempos consolidados](../calidad/psp-tiempos-e0-e3.csv) · [Defectos consolidados](../calidad/psp-defectos-e0-e3.csv) · [Evidencia E4](E4/evidencias/flujo-resumen.md)

## Uso de IA generativa

Se utilizó ChatGPT/Codex para revisar rúbricas, estructurar materiales, automatizar verificaciones y asistir en la redacción y maquetación. Las afirmaciones se vinculan a fuentes, resultados y bitácoras existentes. Las reflexiones se proponen a partir de decisiones documentadas y deben ser ratificadas por Christian antes de la defensa.
