# Evaluacion actualizada de disponibilidad - E3

## 1. Alcance

Evaluacion UTC: 2026-11-29T02:30:04.611507+00:00.

Inicio inclusivo: 2026-11-15T00:00:00+00:00.
Fin exclusivo: 2026-11-29T00:00:00+00:00.

Fuente: API publica de GitHub Actions.

## 2. Indicadores

| Indicador | Resultado |
|---|---:|
| Ejecuciones historicas | 29 |
| Ejecuciones exitosas | 26 |
| Ejecuciones fallidas | 3 |
| Exito historico global | 89.6552% |
| Exito historico programado | 94.7368% |
| Exito programado en 14 dias | 92.8571% |
| Dias con captura exitosa | 12 de 14 |
| Cobertura diaria | 85.7143% |
| Umbral solicitado | 95% |

## 3. Detalle diario UTC

| Fecha | Ejecuciones | Exitosas | Fallidas |
|---|---:|---:|---:|
| 2026-11-15 | 1 | 1 | 0 |
| 2026-11-16 | 1 | 1 | 0 |
| 2026-11-17 | 1 | 1 | 0 |
| 2026-11-18 | 1 | 0 | 1 |
| 2026-11-19 | 1 | 1 | 0 |
| 2026-11-20 | 1 | 1 | 0 |
| 2026-11-21 | 1 | 1 | 0 |
| 2026-11-22 | 1 | 1 | 0 |
| 2026-11-23 | 0 | 0 | 0 |
| 2026-11-24 | 2 | 2 | 0 |
| 2026-11-25 | 1 | 1 | 0 |
| 2026-11-26 | 1 | 1 | 0 |
| 2026-11-27 | 1 | 1 | 0 |
| 2026-11-28 | 1 | 1 | 0 |

## 4. Acciones correctivas

- Reintentos HTTP con espera incremental.
- Validacion de respuestas antes de persistir.
- Deteccion de contenido redundante.
- Control de concurrencia del workflow.
- Pruebas automatizadas del extractor.
- Experimento controlado de recuperacion HTTP.

## 5. Interpretacion y limitaciones

El 18 de noviembre se registro una ejecucion fallida.
El 23 de noviembre UTC no se inicio ninguna ejecucion.
El 24 de noviembre se registraron dos exitosas.

La tasa de exito mide ejecuciones, no tiempo disponible.
La cobertura diaria mide dias con al menos un exito.
Ninguna equivale directamente a disponibilidad temporal.

No se dispone de monitorizacion continua suficiente
para acreditar disponibilidad temporal del 95%.

No se excluyeron fallos ni se altero el denominador.

IN-01 permanece abierto por falta de evidencia
suficiente del cumplimiento del umbral.

## 6. Plan de seguimiento

- Mantener las capturas automatizadas.
- Registrar fallos y recuperaciones.
- Evaluar diariamente la ventana movil de 14 dias.
- Incorporar monitorizacion temporal del servicio.
- No sustituir capturas programadas por manuales
  para mejorar artificialmente el indicador.

## 7. Evidencias

- [Historial actualizado](../../../resultados/calidad_e3/github_actions_captura_actualizado.json).
- [Calculo actualizado](../../../resultados/calidad_e3/disponibilidad_actualizada_e3.json).
- [Diagnostico anterior](DIAGNOSTICO_CAPTURA.md).
- [Optimizacion del extractor](../optimizacion.md).
- [Workflow de captura](../../../.github/workflows/captura.yml).
