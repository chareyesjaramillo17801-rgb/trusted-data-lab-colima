# E3 - Evaluacion de cobertura de pruebas

Fecha: 2026-11-28.

## Objetivo

Alcanzar una cobertura minima del 60% de las
sentencias del paquete pipeline, conforme al
requisito del Sello TRUSTED DATA LAB.

## Evolucion

| Etapa | Sentencias totales | Cubiertas | Cobertura |
|---|---:|---:|---:|
| Inicial | 1013 | 282 | 27.84% |
| Integracion del pipeline | 1013 | 355 | 35.04% |
| Integracion completa E3 | 1013 | 872 | 86.08% |

## Resultado historico: cobertura del pipeline

- Pruebas automatizadas: 41.
- Pruebas aprobadas: 41.
- Pruebas fallidas: 0.
- Advertencias: 14.
- Tiempo de ejecucion: 30.24 segundos.
- Sentencias sin cubrir: 141.
- Mejora: 58.24 puntos porcentuales.
- Margen sobre el objetivo: 26.08 puntos porcentuales.

Dictamen del indicador de cobertura: CUMPLE.

## Mejoras implementadas

- Pruebas de integracion Bronce-Plata-Oro.
- Pruebas de integridad de datasets publicados.
- Pruebas negativas de publicacion.
- Verificacion del manifiesto SHA256 original.
- Reproduccion exacta de la captura fija E3.
- Pruebas de normalidad multivariada.
- Pruebas de PCA y MANOVA.
- Uso de directorios temporales para los flujos E3.

## Advertencias y limitaciones

Las 14 advertencias corresponden a funciones
obsoletas utilizadas internamente por Matplotlib
en su interaccion con Pyparsing.

La cobertura mide sentencias ejecutadas, no todas
las ramas ni todos los escenarios posibles.

El alcance de esta medicion historica es el paquete pipeline.
No incluye dashboard ni extractores.

En esta etapa historica, la reproduccion desde
un clon limpio estaba pendiente.

## Evidencias

- resultados/calidad_e3/cobertura.json
- resultados/calidad_e3/cobertura_etapa_02.json
- resultados/calidad_e3/cobertura_etapa_03.json
- resultados/calidad_e3/cobertura_html/index.html
- tests/test_integracion_e3.py
- tests/test_publicacion_e3.py
- tests/test_flujos_e3.py

## Comando de reproduccion

python -m pytest -q --cov=pipeline --cov-report=term-missing

## Medicion ampliada: pipeline y extractores

Fecha: 2026-11-28.

| Indicador | Resultado |
|---|---:|
| Sentencias totales | 1371 |
| Sentencias cubiertas | 943 |
| Sentencias sin cubrir | 428 |
| Cobertura ampliada | 68.78% |
| Objetivo minimo | 60% |
| Margen sobre el objetivo | 8.78 pp |
| Pruebas aprobadas | 52 |
| Pruebas fallidas | 0 |
| Advertencias | 14 |
| Tiempo de ejecucion | 35.20 s |
| Cobertura extractor SNIIV | 91% |

Dictamen: CUMPLE.

Se adopta la cobertura ampliada como indicador
principal por incluir pipeline y extractores.

No se excluyeron los extractores opcionales
ni los modulos auxiliares sin pruebas.

Evidencias:

- resultados/calidad_e3/cobertura_ampliada.json
- tests/test_extractor_e3.py

Comando:

python -m pytest -q --cov=pipeline --cov=extractores --cov-fail-under=60

Limitaciones:

La cobertura corresponde a sentencias y no
garantiza la ausencia de defectos.

En esta etapa historica, CI remoto y reproduccion
desde clon limpio estaban pendientes.

## Verificacion posterior a las correcciones de Ruff

Fecha: 2026-11-28.

- Sentencias totales: 1375.
- Sentencias cubiertas: 943.
- Sentencias sin cubrir: 432.
- Cobertura ampliada: 68.58%.
- Margen sobre el objetivo: 8.58 puntos porcentuales.
- Pruebas aprobadas: 52.
- Pruebas fallidas: 0.
- Advertencias: 14.
- Tiempo: 33.66 segundos.
- Ruff: All checks passed.
- Git diff --check: sin errores de espacios.

La puerta de cobertura del 60% fue aprobada
localmente.

Esta medicion sustituye a la cifra anterior
de 68.78% como resultado vigente.

En esta etapa historica, CI remoto estaba pendiente.

## Medicion integral de cierre local E3

Fecha: 28 de noviembre de 2026.

| Indicador | Resultado |
|---|---:|
| Pruebas aprobadas | 55 |
| Pruebas fallidas | 0 |
| Advertencias de dependencias | 14 |
| Instrucciones analizadas | 1450 |
| Instrucciones cubiertas | 987 |
| Instrucciones sin cubrir | 463 |
| Cobertura integral | 68.07% |
| Umbral requerido | 60% |
| Margen sobre el umbral | 8.07 puntos porcentuales |
| Tiempo de pruebas | 32.80 segundos |

Alcance: pipeline y extractores.

Evidencia: resultados/calidad_e3/cobertura_final.json.

Ruff: aprobado.
pip-audit: sin vulnerabilidades conocidas.

La primera ejecucion remota E3 fallo por DEF-E3-003.

## Verificacion multiplataforma de la correccion

| Indicador | CI inicial | Windows corregido | Docker Linux corregido |
|---|---:|---:|---:|
| Pruebas aprobadas | 52 | 55 | 55 |
| Pruebas fallidas | 3 | 0 | 0 |
| Cobertura | 59.45% | 68.07% | 68.07% |

La correccion preserva la integridad de la fuente Bronce.
No se redujo el umbral de cobertura ni se excluyeron pruebas.

La simulacion Linux utilizo Python 3.11.18 y concluyo
con codigo de salida 0.

Evidencias:

- [DEF-E3-003](DEF-E3-003.md)
- [Registro Linux](../../../resultados/calidad_e3/verificacion_linux_e3.log)

La confirmacion remota de la correccion fue aprobada.

## Confirmacion de la puerta de calidad remota

Fecha: 28 de noviembre de 2026.

- Workflow: E1 E2 y E3 calidad #19.
- Commit: `8f2d3bf8f8c586d36e00654f5dfd6ae6caa8deee`.
- Resultado: aprobado.
- Duracion total del workflow: 73 segundos.
- Umbral configurado de cobertura: 60%.
- Cobertura local verificada: 68.07%.
- Pruebas locales aprobadas: 55.

La ejecucion exitosa confirma la aprobacion de la
puerta de calidad configurada en GitHub Actions.

El porcentaje exacto de cobertura remota no se
consigna sin consultar el reporte correspondiente.

La reproduccion desde un clon limpio de GitHub
tambien fue aprobada con 772 registros exactos.

Evidencia: [GitHub Actions](https://github.com/chareyesjaramillo17801-rgb/trusted-data-lab-colima/actions).

## Validacion integral de la candidata complementaria

Fecha: 2026-11-29 UTC.

| Indicador | Resultado |
|---|---:|
| Pruebas aprobadas | 55 |
| Pruebas fallidas | 0 |
| Advertencias | 14 |
| Sentencias totales | 1451 |
| Sentencias cubiertas | 988 |
| Sentencias sin cubrir | 463 |
| Cobertura | 68.09% |
| Umbral | 60% |
| Margen | 8.09 puntos porcentuales |
| Tiempo de pruebas en Linux | 25.87 s |

Alcance: pipeline y extractores.
Entorno: Docker Linux, Python 3.11.18.
Codigo de salida: 0.

Esta medicion sustituye al 68.07% como indicador
vigente de la candidata complementaria, sin modificar
los resultados historicos.

- [Cobertura candidata](../../../resultados/calidad_e3/cobertura_candidata_e3.json)
- [Pruebas](../../../resultados/calidad_e3/pruebas_candidata_e3.xml)
- [Registro Linux](../../../resultados/calidad_e3/verificacion_linux_candidata_e3.log)

La confirmacion remota de esta candidata permanece
pendiente de publicacion.
