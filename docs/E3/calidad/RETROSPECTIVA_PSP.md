# Retrospectiva PSP - E0 a E3

Proyecto: Observatorio inmobiliario de Colima.
Modalidad: individual.
Fecha de corte: 28 de noviembre de 2026.

## 1. Objetivo

Evaluar la evolucion del proceso personal de
desarrollo mediante el registro de tiempos,
defectos, fases, acciones correctivas y resultados
de las pruebas automatizadas.

## 2. Registro de tiempo

| Entrega | Horas retrospectivas | Minutos |
|---|---:|---:|
| E0 | 8.25 | 495 |
| E1 | 8 | 480 |
| E2 | 6 | 360 |
| E3 (corte 13:03) | 6.05 | 363 |
| Subtotal E0-E2 | 22.25 | 1335 |
| Total provisional E0-E3 | 28.30 | 1698 |

Los tiempos de E0, E1 y E2 son estimaciones
retrospectivas. No fueron medidos con cronometro.

No existe una distribucion verificable por fase
para E1 y E2, por lo que se registran como
actividades multifase.

Tampoco existen estimaciones previas completas
que permitan calcular desviaciones entre tiempo
planeado y tiempo ejecutado.

## 3. Evolucion de las pruebas

| Entrega | Pruebas aprobadas |
|---|---:|
| E1 | 7 |
| E2 | 12 |
| E3 | 55 |

En E3 se alcanzo una cobertura ampliada de
68.07%, considerando pipeline y extractores.

El objetivo minimo de 60% fue superado
por 8.07 puntos porcentuales.

## 4. Defectos introducidos y removidos

Se consolidaron siete registros documentales
de defectos o grupos de incumplimientos:

- E0: dos defectos.
- E1: dos registros retrospectivos.
- E2: sin conteo PSP verificable.
- E3: tres registros.

La ausencia de registros E2 no significa
que no hayan existido defectos.

Los identificadores asignados retrospectivamente
permiten relacionar las incidencias con sus
evidencias originales.

## 5. Analisis por fases

| Fase | Incidencia | Accion correctiva |
|---|---|---|
| Configuracion | Exclusiones incorrectas de Git | Ajustar gitignore |
| Desarrollo | Seleccion incorrecta de JSON | Filtrar archivos auxiliares |
| Dependencias | Restriccion de pytest | Actualizar dependencia |
| Optimizacion | Alteracion de tipos numericos | Restaurar tipos tras validacion |
| Analisis estatico | Incumplimientos de estilo | Aplicar Ruff y verificar |
| Pruebas | Cobertura insuficiente | Incorporar pruebas de integracion |
| Configuracion Git | Alteracion de integridad Bronce | Preservar bytes originales y verificar SHA256 |

La cobertura insuficiente se registra como
una brecha del proceso y no como un defecto
funcional adicional del software.

## 6. Rendimiento de las revisiones

No es posible calcular el review yield formal
de PSP porque no existe un registro completo
de defectos introducidos y removidos por fase.

Tampoco se dispone de tiempos individuales
de correccion para calcular productividad
o costo de remocion de defectos.

Los registros consolidados muestran acciones
correctivas documentadas, pero no representan
la totalidad de los defectos del proyecto.

## 7. Aprendizajes

E0 permitio identificar la importancia de
configurar correctamente el repositorio y
seleccionar las fuentes de datos.

E1 incorporo validaciones, cuarentena,
pruebas y auditoria de dependencias.

E2 amplio el alcance hacia experimentacion,
linaje, geoespacial y evaluacion de calidad.

E3 fortalecio la prevencion de regresiones
mediante pruebas de robustez, integracion,
reproduccion y una puerta de cobertura.

## 8. Plan de mejora personal

- Registrar tiempos al iniciar y finalizar
  cada actividad.
- Separar tiempo estimado y tiempo ejecutado.
- Registrar interrupciones.
- Asignar identificadores a los defectos
  desde el momento de su deteccion.
- Documentar fases de introduccion y remocion.
- Registrar el tiempo de correccion.
- Mantener pruebas de regresion.
- Revisar cobertura y calidad en cada cambio.

## 9. Evidencias

- calidad/tiempo-individual.csv
- calidad/defectos-individual.csv
- calidad/psp-tiempos-e0-e3.csv
- calidad/psp-defectos-e0-e3.csv
- docs/psp.md
- docs/relatoria-E1.md
- docs/relatoria-E2.md
- docs/E3/DEF-E3-001.md
- docs/E3/calidad/DEF-E3-003.md
- docs/E3/calidad/COBERTURA.md
- resultados/calidad_e3/cobertura_ampliada.json

## 10. Conclusion

Se observa una evolucion favorable en la
formalizacion de pruebas y controles de calidad.

La principal debilidad del proceso personal
es la ausencia de registros contemporaneos
y completos de tiempos y defectos.

El hallazgo IN-08 se atiende parcialmente
mediante la consolidacion de evidencias y
la definicion de un registro estructurado.

No se declara cumplimiento integral de PSP
ni se presentan metricas sin evidencia.

## Actualizacion del tiempo E3

- Inicio: 11/27/2026 21:00:00
- Corte provisional: 11/28/2026 12:31:40
- Descanso aproximado: 10 horas.
- Trabajo efectivo estimado E3: 6 horas.
- Minutos efectivos E3: 360.
- Tiempo acumulado E0-E3: 28.25 horas.
- Minutos acumulados: 1695.

La estimacion fue proporcionada por la estudiante
y calculada descontando el descanso reportado.

El tiempo es provisional porque E3 continua
en desarrollo. No corresponde a un cronometraje
formal por actividad o fase.

## Correccion del calculo retrospectivo

Corte: 2026-11-28 12:31:40, hora local.

- Tiempo efectivo estimado E3: 332 minutos.
- Tiempo acumulado E0-E3: 1667 minutos.
- Equivalente acumulado: 27 horas y 47 minutos.

Esta correccion sustituye el calculo anterior
de 360 minutos. El tiempo sigue siendo provisional.

## Actualizacion del registro temporal

Corte: 28 de noviembre de 2026, 13:03 hora local.

- Inicio E3: 27 de noviembre, 21:00.
- Descanso aproximado: 10 horas.
- Tiempo estimado E3: 363 minutos (6 h 3 min).
- Tiempo acumulado E0-E3: 1698 minutos (28 h 18 min).

Este registro sustituye los cortes temporales anteriores.
Los tiempos son estimaciones retrospectivas, no mediciones
continuas mediante cronometro.

Resultados de calidad al corte:

- 55 pruebas aprobadas.
- Cobertura integral: 68.07%.
- 1450 instrucciones analizadas.
- 987 instrucciones cubiertas.
- 463 instrucciones sin cubrir.
- Cero vulnerabilidades conocidas segun pip-audit.
- Analisis estatico Ruff aprobado.
