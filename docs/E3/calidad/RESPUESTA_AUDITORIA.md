# E3 - Respuesta a la auditoría cruzada recibida

Fecha de recepción y revisión: 2026-11-28.

Equipo auditor: Leslie Valadez Macías y Eimy Melissa Urbina Meza.

Proyecto auditado: Observatorio inmobiliario de Colima.

Versión auditada: 65c80cc0f7bd9b82706ece7ac7bcc1bad3cf7522.

Fuente:
https://github.com/Leslie581/tdl-turistico-colima/blob/main/docs/E2/auditoria-cruzada-realizada.md

## Resumen

- Hallazgos críticos: 0.
- Hallazgos mayores: 1.
- Hallazgos menores: 8.
- Total: 9.

La auditoría fue realizada sobre una versión anterior a E3.
Los hallazgos se conservan con sus identificadores originales.

## Matriz inicial de respuesta y seguimiento

| ID | Severidad | Acción requerida | Evidencia inicial | Estado |
|---|---|---|---|---|
| IN-01 | Mayor | Medir tasa de éxito, MTBF, MTTR y disponibilidad de captura | Historial GitHub Actions | Pendiente de medición actualizada |
| IN-02 | Menor | Medir meses observados y documentar ausencias SNIIV | Productos SNIIV | Pendiente |
| IN-03 | Menor | Identificar capturas con contenido repetido mediante hash canónico | Capturas Bronce | Pendiente |
| IN-04 | Menor | Añadir reintentos y validar antes de publicar | extractores y captura.yml | Pendiente |
| IN-05 | Menor | Ampliar pruebas y corregir reproducibilidad | 24 pruebas pasan; cobertura E3 de 28% | En proceso |
| IN-06 | Menor | Conciliar cifras, estados y enlaces históricos | Documentación E0-E3 | Pendiente |
| IN-07 | Menor | Completar y verificar diccionario de datos Oro | Diccionario publicado E3 de 41 campos | Parcialmente atendido; falta comprobar alcance completo |
| IN-08 | Menor | Completar PSP con fases, tiempos y defectos trazables | docs/psp.md y registros PSP | Pendiente |
| IN-09 | Menor | Integrar revisión de secretos, respaldos y configuración segura | CI y documentación de seguridad | Pendiente |

## Criterios para cerrar un hallazgo

Un hallazgo solo pasará a CERRADO cuando:

1. Exista una corrección o una justificación técnica verificable.
2. Se identifique la evidencia concreta.
3. Se ejecute una comprobación adecuada.
4. Se registre el resultado real.
5. Se indiquen las limitaciones restantes.

## Observaciones

El resultado inicial de cobertura era 28% para el paquete
pipeline, con 24 pruebas automatizadas aprobadas.

La ausencia de hallazgos críticos en la auditoría E2
no demuestra por sí sola la ausencia de nuevos riesgos E3.

Este documento no constituye una certificación ISO.

## Seguimiento de acciones correctivas E3

Corte: 28 de noviembre de 2026.

| ID | Accion realizada | Evidencia | Estado |
|---|---|---|---|
| IN-01 | Medicion actualizada de ejecuciones programadas | DIAGNOSTICO_CAPTURA.md | Abierto: tasa de exito 92.86% en ventana evaluada |
| IN-02 | Identificacion de meses observados y cobertura parcial | resultados/calidad_e3/cobertura_trimestral_sniiv.csv | Atendido localmente; persisten ausencias de la fuente |
| IN-03 | Hash canonico, deduplicacion consecutiva y regresion A-B-A | extractores/registro_sniiv.py y tests/test_extractor_e3.py | Correccion verificada en CI; seguimiento operativo |
| IN-04 | Reintentos HTTP, validacion previa y concurrencia | extractores/ y captura.yml | Parcialmente atendido |
| IN-05 | Ampliacion de pruebas, cobertura superior al 60% y reproduccion exacta | COBERTURA.md y pipeline/reproducir_e3.py | Pruebas, cobertura y reproduccion verificadas |
| IN-06 | Actualizacion documental de E2 y conciliacion de resultados | docs/E2/ENTREGA.md y docs/relatoria-E2.md | Parcialmente atendido |
| IN-07 | Diccionario ampliado de siete productos y 113 campos | resultados/calidad_e3/diccionario_oro_ampliado.csv | Atendido localmente |
| IN-08 | Reconstruccion retrospectiva de tiempos y defectos PSP | RETROSPECTIVA_PSP.md y calidad/psp-*.csv | Parcialmente atendido |
| IN-09 | Escaneo Gitleaks, workflow de seguridad y restauracion de protecciones Streamlit | SEGURIDAD_E3.md | CI aprobado; recuperacion por tercero pendiente |

## Verificacion adicional del 28 de noviembre

- IN-05: 55 pruebas aprobadas en Windows y Docker Linux,
  cobertura de 68.07% y reproduccion exacta de 772 registros.
  CI remoto aprobado y clon limpio reproducido.
- IN-08: siete defectos documentados en el corte inicial. El tiempo de correccion
  individual y el review yield formal siguen sin acreditarse.
- IN-09: Gitleaks no detecto secretos en 86 commits ni en
  la copia candidata. CI aprobado; recuperacion por tercero pendiente.

El defecto DEF-E3-003 corresponde a E3 y no modifica
el conteo original de hallazgos de la auditoria recibida.

## Balance

- Hallazgos criticos de la auditoria recibida: 0.
- Hallazgos mayores: 1.
- Hallazgos menores: 8.
- Hallazgos con acciones de seguimiento: 9 de 9.

No se declara el cierre definitivo de los
hallazgos cuya comprobacion remota sigue pendiente.

La tasa de ejecuciones exitosas no equivale
directamente a disponibilidad medida en tiempo.

## Dictamen actualizado de seguimiento

| ID | Estado al cierre E3 |
|---|---|
| IN-01 | Abierto: disponibilidad del 95% no acreditada |
| IN-02 | Parcial: cobertura temporal documentada; ausencias de origen |
| IN-03 | Correccion implementada y CI aprobado; seguimiento operativo |
| IN-04 | Parcial: reintentos y validaciones implementados |
| IN-05 | Acciones principales verificadas mediante CI y clon limpio |
| IN-06 | Parcial: conciliacion documental realizada |
| IN-07 | Diccionario ampliado y comprobado |
| IN-08 | Parcial: tiempos retrospectivos y review yield no acreditado |
| IN-09 | Parcial: Gitleaks remoto aprobado; recuperacion por tercero pendiente |

Los nueve hallazgos cuentan con seguimiento.
No existen hallazgos criticos abiertos de la auditoria recibida.

No se declara el cierre total de la auditoria.
La evidencia remota se registra en VALIDACION_REMOTA.md.

## Seguimiento complementario previo a la entrega definitiva

Corte de evaluacion: 2026-11-29 UTC.

| ID | Evidencia complementaria | Estado actualizado |
|---|---|---|
| IN-01 | 13 de 14 ejecuciones exitosas; 12 de 14 dias con captura exitosa | Abierto: disponibilidad temporal del 95% no acreditada |
| IN-02 | 191 de 383 observaciones trimestrales con menos de tres meses observados | Parcial: limitaciones de origen documentadas |
| IN-03 | Benchmark controlado: 20 archivos de datos antes y uno despues; reduccion del 95% | Correccion verificada; seguimiento operativo |
| IN-04 | Cinco entradas invalidas rechazadas y recuperacion ante HTTP 503 | Parcial: falta ampliar controles de todos los extractores |
| IN-05 | Validacion previa de 55 pruebas, cobertura de 68.07%, CI aprobado y reproduccion de 772 registros | Acciones principales verificadas; validacion definitiva pendiente |
| IN-06 | README, datasheet, licencia, estadistica y documentos de calidad actualizados | Parcial: conciliacion historica y revision definitiva pendientes |
| IN-07 | Diccionario ampliado de siete productos tabulares y 113 campos | Atendido en el alcance evaluado |
| IN-08 | Diez defectos documentados y retrospectiva PSP E0-E3 | Parcial: tiempos retrospectivos y review yield no acreditado |
| IN-09 | Gitleaks local y remoto aprobado en la version previa | Parcial: recuperacion independiente pendiente |

### Evidencias complementarias

- [Disponibilidad actualizada](DISPONIBILIDAD_E3.md).
- [Optimizacion del pipeline y extractor](../optimizacion.md).
- [Completitud integral de Oro](COMPLETITUD_ORO.md).
- [Retrospectiva PSP](RETROSPECTIVA_PSP.md).
- [Datasheet actualizado](../datasheet.md).
- [README principal](../../../README.md).
- [Benchmark del extractor](../../../resultados/calidad_e3/benchmark_extractor_e3.json).
- [Diccionario ampliado](../../../resultados/calidad_e3/diccionario_oro_ampliado.csv).
- [Validacion remota previa](VALIDACION_REMOTA.md).

### Balance actualizado

Se conservan los nueve hallazgos originales:
cero criticos, uno mayor y ocho menores.

Los nueve cuentan con acciones y evidencias de seguimiento.

El benchmark del extractor utiliza respuestas controladas
en un servidor local. No demuestra disponibilidad real
del servicio externo.

La completitud aplicable del 100% no implica cobertura
temporal o geografica exhaustiva.

Los diez defectos PSP corresponden al desarrollo del
proyecto y no sustituyen los nueve hallazgos de auditoria.

No se declara el cierre total de la auditoria ni se
considera acreditado el umbral de disponibilidad.

La version definitiva requiere una nueva verificacion
integral antes de su publicacion.
