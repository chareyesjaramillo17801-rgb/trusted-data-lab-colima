# Seguridad y confiabilidad E3

Fecha: 28 de noviembre de 2026.

## Escaneo de secretos

Herramienta: Gitleaks 8.30.1.

| Indicador | Historial Git | Archivos locales |
|---|---:|---:|
| Commits analizados | 85 | No aplica |
| Bytes analizados | 14250791 | 20763818 |
| Duracion en segundos | 1.67 | 0.57 |
| Secretos detectados | 0 | 0 |
| Codigo de salida | 0 | 0 |

Evidencias:

- resultados/calidad_e3/gitleaks_historial.json
- resultados/calidad_e3/gitleaks_local.json

## Automatizacion

Se incorporo .github/workflows/seguridad.yml
para escanear el historial mediante GitHub Actions.

El workflow remoto de seguridad #2 fue aprobado.

## Configuracion segura

Se eliminaron las opciones que desactivaban
CORS y la proteccion XSRF de Streamlit.

## Limitaciones

Un escaneo sin hallazgos no garantiza la
ausencia absoluta de secretos.

La restauracion de respaldo de E1 es evidencia
historica. La reproduccion E3 desde un clon limpio fue aprobada.
Falta la recuperacion por un tercero independiente.

La proteccion obligatoria de ramas y la
verificacion criptografica del instalador
de Gitleaks en CI siguen pendientes.

## Verificacion final de la version candidata

Fecha: 2026-11-28.

| Indicador | Historial Git | Copia candidata |
|---|---:|---:|
| Commits analizados | 86 | No aplica |
| Bytes analizados | 16082442 | 16224163 |
| Duracion en segundos | 2.05 | 0.582 |
| Secretos detectados | 0 | 0 |
| Codigo de salida | 0 | 0 |

Evidencias:

- [Historial](../../../resultados/calidad_e3/gitleaks_historial_final.json)
- [Copia candidata](../../../resultados/calidad_e3/gitleaks_candidato_final.json)

Los resultados corresponden a verificaciones locales.
La ejecucion remota de seguridad fue aprobada.

## Validacion remota

- Workflow: Seguridad - Gitleaks #2.
- Resultado: exitoso.
- Duracion: 9 segundos.
- Commit: `8f2d3bf8f8c586d36e00654f5dfd6ae6caa8deee`.
- Evidencia: [GitHub Actions](https://github.com/chareyesjaramillo17801-rgb/trusted-data-lab-colima/actions).

El escaneo adicional de los 353 archivos de la
seleccion definitiva analizo aproximadamente 16.31 MB
sin detectar secretos y concluyo con codigo 0.

La reproduccion desde un clon limpio fue aprobada.
Esto no sustituye una restauracion de respaldo
realizada por un tercero independiente.

## Escaneo de la candidata complementaria E3

Fecha: 2026-11-29 UTC.
Herramienta: Gitleaks 8.30.1.

| Indicador | Historial | Candidata |
|---|---:|---:|
| Commits | 89 | No aplica |
| Bytes analizados | 16574144 | 17271181 |
| Duracion en segundos | 1.72 | 0.377 |
| Secretos detectados | 0 | 0 |
| Codigo de salida | 0 | 0 |

- [Historial](../../../resultados/calidad_e3/gitleaks_historial_candidata_e3.json)
- [Candidata](../../../resultados/calidad_e3/gitleaks_candidata_e3.json)

Ambos reportes contienen una lista vacia de hallazgos.
El resultado corresponde a un escaneo local, no a
una nueva ejecucion remota.
