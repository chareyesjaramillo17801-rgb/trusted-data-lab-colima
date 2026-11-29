# Retrospectiva PSP - E0 a E3

Proyecto: Observatorio inmobiliario de Colima.
Modalidad: individual.
Corte: 2026-11-28, 20:19, hora local.

## 1. Objetivo

Evaluar el proceso personal de desarrollo mediante
tiempos, defectos, fases y acciones correctivas.

## 2. Tiempo de desarrollo

| Entrega | Horas y minutos | Minutos |
|---|---:|---:|
| E0 | 8 h 15 min | 495 |
| E1 | 8 h 0 min | 480 |
| E2 | 6 h 0 min | 360 |
| E3 | 11 h 19 min | 679 |
| Total provisional | 33 h 34 min | 2014 |

### Reconstruccion del tiempo E3

- Inicio: 27 de noviembre, 21:00.
- Primer corte: 28 de noviembre, 13:03.
- Descanso inicial estimado: 10 horas.
- Trabajo efectivo inicial: 363 minutos.
- Segundo corte: 28 de noviembre, 20:19.
- Tiempo adicional transcurrido: 436 minutos.
- Descanso adicional informado: 120 minutos.
- Trabajo adicional estimado: 316 minutos.
- Total efectivo E3: 679 minutos.

Los tiempos fueron proporcionados retrospectivamente.
No corresponden a cronometraje continuo.
El trabajo posterior al corte no esta contabilizado.

No existen estimaciones previas completas para
calcular desviaciones entre lo planeado y ejecutado.
No se inventa una distribucion por fases.

## 3. Evolucion de pruebas y cobertura

| Entrega | Pruebas aprobadas |
|---|---:|
| E1 | 7 |
| E2 | 12 |
| E3 | 55 |

Cobertura E3: 68.0689655% de pipeline y extractores.
987 sentencias cubiertas de 1450.
463 sentencias sin cubrir.
Umbral requerido: 60%.
Margen: 8.0689655 puntos porcentuales.

## 4. Defectos registrados y corregidos

| Entrega | Registrados | Corregidos |
|---|---:|---:|
| E0 | 4 | 4 |
| E1 | 2 | 2 |
| E2 | Sin registro verificable | N/D |
| E3 | 4 | 4 |
| Total documentado | 10 | 10 |

La ausencia de registros E2 no demuestra
ausencia de defectos durante esa entrega.

| ID | Defecto | Estado |
|---|---|---|
| D-01 | Reglas gitignore impedian incorporar Bronce | Corregido |
| D-02 | Seleccion incorrecta de archivos JSON | Corregido |
| DEF-E1-001 | Restriccion de version de pytest incompatible con la correccion requerida | Corregido |
| DEF-E1-002 | Observaciones de Ruff | Corregido |
| DEF-E3-001 | Alteracion de tipos numericos en lotes mixtos | Corregido y verificado |
| DEF-E3-002 | Incumplimientos de estilo en extractores historicos | Corregido y verificado |
| DEF-E3-003 | Normalizacion de saltos de linea altero SHA256 de fuente Bronce | Cerrado: verificado local y remotamente |
| DEF-E0-003 | El validador SNIIV no reconocia ano como nombre normalizado de la columna. | Corregido; evidencia historica Git |
| DEF-E0-004 | Bloque de validacion mensual fuera de main; NameError de columna_mes. | Corregido; evidencia historica Git |
| DEF-E3-004 | Observaciones Ruff I001, S102 y BLE001 en el benchmark del extractor SNIIV. | Corregido y revalidado funcionalmente en local |

## 5. Distribucion por fase

### Fases de introduccion registradas

| Fase | Incidencias |
|---|---:|
| Codificacion | 3 |
| Configuracion | 3 |
| Desarrollo | 2 |
| Desarrollo previo | 1 |
| Optimizacion | 1 |

### Fases de deteccion registradas

| Fase | Incidencias |
|---|---:|
| Analisis estatico | 3 |
| Auditoria de dependencias | 1 |
| Integracion | 1 |
| Integracion continua | 1 |
| Pruebas de integracion | 1 |
| Pruebas de robustez | 1 |
| Validacion | 2 |

Las clasificaciones recuperadas son retrospectivas.
La fase de deteccion no equivale necesariamente
a la fase de remocion.

## 6. Indicadores PSP

| Indicador | Resultado |
|---|---|
| Correccion de incidencias documentadas | 10/10 = 100% |
| Defectos documentados pendientes | 0 |
| Desviacion de tiempo planeado frente a real | N/D |
| Tiempo medio de correccion | N/D |
| Review yield formal | N/D |

La tasa de correccion se limita al inventario
documentado y no equivale al review yield.

El review yield requiere conocer los defectos
removidos durante una revision y los existentes
al comenzar dicha revision.

No existen registros completos para calcularlo.
Tampoco se conocen todos los tiempos de remocion.

## 7. Aprendizajes

- E0: configuracion y seleccion correcta de fuentes.
- E1: validaciones, cuarentena y pruebas.
- E2: experimentacion, linaje y calidad.
- E3: robustez, integracion, reproduccion y seguridad.

La recuperacion historica permitio identificar
dos defectos adicionales de E0 y uno de E3.

## 8. Plan de mejora personal

- Estimar tiempos antes de cada actividad.
- Registrar inicio, fin e interrupciones.
- Separar estimaciones y tiempos ejecutados.
- Registrar introduccion, deteccion y remocion.
- Medir el tiempo de correccion de cada defecto.
- Realizar revisiones antes de las pruebas.
- Mantener pruebas de regresion y cobertura.

## 9. Evidencias

- [Tiempos consolidados](../../../calidad/psp-tiempos-e0-e3.csv).
- [Defectos consolidados](../../../calidad/psp-defectos-e0-e3.csv).
- [Registro original PSP](../../psp.md).
- [Relatoria E1](../../relatoria-E1.md).
- [Relatoria E2](../../relatoria-E2.md).
- [Seguridad E1](../../E1/SEGURIDAD_Y_CONFIABILIDAD.md).
- [Cobertura E3](COBERTURA.md).
- [Reporte de cobertura](../../../resultados/calidad_e3/cobertura_final.json).
- [DEF-E3-001](../DEF-E3-001.md).
- [DEF-E3-003](DEF-E3-003.md).
- [Optimizacion y DEF-E3-004](../optimizacion.md).

## 10. Conclusion

Se observa una mejora en las practicas de calidad
y prevencion de regresiones durante E0-E3.

Los diez registros de defectos cuentan con
acciones correctivas documentadas.

El hallazgo IN-08 se atiende parcialmente mediante
la consolidacion de registros y el plan de mejora.

La ausencia de registros contemporaneos completos
impide acreditar el cumplimiento integral de PSP.
