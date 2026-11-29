# Validacion remota E3

Fecha: 28 de noviembre de 2026.

Commit tecnico validado:

`8f2d3bf8f8c586d36e00654f5dfd6ae6caa8deee`

## Integracion continua

| Workflow | Ejecucion | Resultado | Duracion |
|---|---:|---|---:|
| E1 E2 y E3 calidad | 19 | Exitoso | 73 s |
| Seguridad - Gitleaks | 2 | Exitoso | 9 s |

Fuente: https://github.com/chareyesjaramillo17801-rgb/trusted-data-lab-colima/actions

## Reproduccion desde clon limpio

El repositorio fue clonado desde GitHub en un
directorio temporal y fijado al commit validado.

Comando: python -m pipeline.reproducir_e3

Fecha de ejecucion UTC: 2026-11-28T21:40:28.492357+00:00.

| Indicador | Resultado |
|---|---:|
| SNIIV entrada | 2140 |
| SNIIV validos | 2140 |
| SNIIV rechazados | 0 |
| SHF Colima entrada | 258 |
| SHF Colima validos | 258 |
| SHF rechazados | 0 |
| Comparacion municipal reproducida | 131 |
| Indice SHF reproducido | 258 |
| Registros trimestrales reproducidos | 383 |
| Total reproducido exactamente | 772 |

Las fuentes originales fueron verificadas y
los archivos originales no fueron modificados.

Resultado reportado:

    REPRODUCCION EXACTA E3 VERIFICADA.
    LOS ARCHIVOS ORIGINALES NO FUERON MODIFICADOS.
    REPRODUCCION DESDE CLON LIMPIO APROBADA

## Dashboard publicado

Ocho pruebas funcionales manuales aprobadas.

Detalle: [Pruebas funcionales](PRUEBAS_FUNCIONALES.md).

## Integridad posterior al rebase

El parche f4fd458 fue conservado en 8f2d3bf,
segun la comprobacion git range-diff.

La unica diferencia del arbol respecto al candidato
anterior fue el archivo de metadatos:

data/bronce/sniiv_registro/consulta_20261128T205458316127Z.metadata.json

## Limitaciones

La reproduccion y las pruebas funcionales fueron
realizadas por la desarrolladora.

No se acredita disponibilidad del 95%, validacion
por un tercero independiente ni otorgamiento del
Sello TDL.

## Validacion local de la candidata complementaria

Fecha: 2026-11-29 UTC.

Se conserva la evidencia remota del commit anterior.
La candidata complementaria fue verificada mediante
Docker Linux con Python 3.11.18.

Arbol Git evaluado:

`09033d6220936d2c64f13f537c85063dcce696c9`

| Comprobacion | Resultado |
|---|---|
| Pruebas | 55 aprobadas, 0 fallidas |
| Cobertura | 68.09% |
| Reproduccion exacta | 772 registros |
| Completitud Oro bruta | 99.3781% |
| Completitud Oro aplicable | 100% |
| Integridad de publicacion | 10 de 10 archivos |
| Geometrias validas | 10 de 10 |
| Codigo de salida Docker | 0 |
| Secretos detectados | 0 |

Registro de ejecucion:

[Verificacion Linux candidata](../../../resultados/calidad_e3/verificacion_linux_candidata_e3.log)

SHA-256 del registro:

`0bf92ed3375fe509a5d6b23ee3875e4bbcaae4f2b6c6108ed9f64981edb0f955`

La candidata aun no cuenta con una nueva ejecucion
remota. Las actualizaciones documentales posteriores
deben conservar los archivos tecnicos evaluados.
