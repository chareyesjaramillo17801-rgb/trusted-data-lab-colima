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

La primera ejecucion remota sigue pendiente.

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
