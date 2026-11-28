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

El resultado de la ejecucion remota requiere confirmacion.

## Configuracion segura

Se eliminaron las opciones que desactivaban
CORS y la proteccion XSRF de Streamlit.

## Limitaciones

Un escaneo sin hallazgos no garantiza la
ausencia absoluta de secretos.

La restauracion de respaldo de E1 es evidencia
historica. Falta verificar la recuperacion E3
desde un clon independiente.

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
La ejecucion remota de seguridad requiere confirmacion.
