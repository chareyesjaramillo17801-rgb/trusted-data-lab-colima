# Entrega E3 - TRUSTED DATA LAB

## Ficha del proyecto

- **Observatorio:** Observatorio inmobiliario de Colima.
- **Sector:** mercado habitacional e inmobiliario.
- **Region:** Colima, Mexico.
- **Modalidad:** individual.
- **Version:** 1.0.0-e3.
- **Fecha de preparacion:** 28 de noviembre de 2026.
- **Estado:** publicado y validado; pendiente de etiquetado e3.

**Repositorio:**
https://github.com/chareyesjaramillo17801-rgb/trusted-data-lab-colima

**Dashboard:**
https://trusted-data-lab-colima-8dbknfsg2lhzub8uvrrhqo.streamlit.app

La version E3 del dashboard fue probada localmente
y en Streamlit. Las ocho pruebas funcionales
del servicio publicado fueron aprobadas.

## 1. Ingenieria de Datos

### Optimizacion del pipeline

| Indicador | Antes | Despues | Reduccion |
|---|---:|---:|---:|
| Tiempo promedio (s) | 6.046 | 3.707 | 38.69% |
| Memoria pico promedio (MiB) | 129.78 | 125.18 | 3.55% |
| Ejecuciones fallidas | 0 | 0 | Sin cambio |
| Casos sinteticos no resueltos correctamente | 7 | 0 | 100% |

Se realizaron diez ejecuciones por version en un
experimento alternado. Los siete productos evaluados
conservaron exactamente sus resultados.

### Publicacion de datos

| Dataset | Registros | Campos |
|---|---:|---:|
| Registros trimestrales | 383 | 10 |
| Indice SHF Colima | 258 | 15 |
| Comparacion municipal | 131 | 16 |
| Total | 772 | 41 |

Los datasets se prepararon en CSV y Parquet, con
diccionario de datos, metadatos, manifiesto SHA-256
y licencia CC BY 4.0 para las aportaciones propias,
respetando las condiciones de las fuentes originales.

### Evidencias

- [Informe de optimizacion](optimizacion.md)
- [Benchmark alternado](../../resultados/rendimiento_e3/resumen_alternado.json)
- [Datasets](../../data/publicacion/e3/)
- [Datasheet](datasheet.md)
- [Licencia](../../data/publicacion/e3/LICENSE.md)
- [Diccionario](../../data/publicacion/e3/diccionario_datos.csv)
- [Reproduccion](../../pipeline/reproducir_e3.py)
- [Integridad](../../data/publicacion/e3/SHA256SUMS.txt)

## 2. Estadistica

### Analisis multivariado

- Observaciones: 123.
- Variables numericas: 6.
- Grupos: Manzanillo y Villa de Alvarez.
- Observaciones excluidas por falta de antecedentes: 8.
- Estandarizacion mediante StandardScaler.
- Diagnostico de normalidad mediante Mardia.
- Evaluacion de distancias de Mahalanobis.

### Analisis de componentes principales

| Componente | Varianza explicada |
|---|---:|
| PC1 | 46.43% |
| PC2 | 23.55% |
| Acumulada PC1 y PC2 | 69.98% |

PC1 representa el nivel de precios y la concentracion
habitacional frente al volumen de registros.

PC2 representa el dinamismo del mercado habitacional.

### MANOVA

- Lambda de Wilks: 0.708145.
- Traza de Pillai: 0.291855.
- Estadistico F: 7.968026.
- Valor p nominal: 3.3195e-7.

Los resultados son exploratorios debido a la falta
de normalidad multivariada y la dependencia temporal.
No constituyen evidencia causal.

### Evidencias

- [Informe estadistico](estadistica/ANALISIS_MULTIVARIADO.md)
- [Resultados estadisticos](../../resultados/estadistica_e3/)
- [Construccion de matriz](../../pipeline/estadistica_e3.py)
- [Diagnostico estadistico](../../pipeline/diagnostico_estadistico_e3.py)
- [PCA](../../pipeline/pca_e3.py)
- [MANOVA](../../pipeline/manova_e3.py)
- [Dashboard E3](../../dashboard/seccion_e3.py)

## 3. Calidad de Software

### Resultados locales

| Indicador | Resultado |
|---|---:|
| Pruebas aprobadas | 55 |
| Pruebas fallidas | 0 |
| Cobertura integral | 68.07% |
| Umbral requerido | 60% |
| Errores Ruff | 0 |
| Vulnerabilidades conocidas segun pip-audit | 0 |
| Secretos detectados por Gitleaks | 0 |
| Hallazgos criticos de auditoria | 0 |
| Hallazgos con seguimiento | 9 de 9 |

### Evidencias

- [Respuesta de auditoria](calidad/RESPUESTA_AUDITORIA.md)
- [Cobertura](calidad/COBERTURA.md)
- [Autoevaluacion MoProSoft](calidad/AUTOEVALUACION_MOPROSOFT.md)
- [Autoevaluacion CMMI](calidad/AUTOEVALUACION_CMMI.md)
- [Comparativa de modelos](calidad/COMPARATIVA_MODELOS.md)
- [Retrospectiva PSP](calidad/RETROSPECTIVA_PSP.md)
- [Tendencias de calidad](calidad/TENDENCIAS_CALIDAD.md)
- [Seguridad](calidad/SEGURIDAD_E3.md)
- [Pruebas funcionales](calidad/PRUEBAS_FUNCIONALES.md)
- [Diagnostico de captura](calidad/DIAGNOSTICO_CAPTURA.md)
- [Solicitud del Sello TDL](calidad/SOLICITUD_SELLO_TDL.md)

## Relatoria

[Relatoria E3](../relatoria-E3.md)

## Instrucciones de reproduccion

Desde la raiz del repositorio:

    python -m pip install -r requirements-e3.txt
    python -m pipeline.reproducir_e3
    python -m ruff check pipeline extractores tests
    python -m pytest -q --cov=pipeline --cov=extractores --cov-fail-under=60

Para iniciar el dashboard:

    python -m streamlit run dashboard/app.py

## Estado de cierre

- Reproduccion local exacta: 772 registros.
- Integridad del paquete: 10 archivos verificados.
- Publicacion y correccion final realizadas.
- GitHub Actions: calidad #19 y seguridad #2 aprobados.
- Clon limpio desde GitHub: reproduccion exacta aprobada.
- Reproduccion por un tercero independiente: pendiente.
- Tag e3: pendiente.
- Sello TDL: solicitud preparada, no otorgado.

La tasa de ejecuciones programadas exitosas en la
ventana evaluada fue de 92.86%. No acredita por si
misma el requisito de disponibilidad del 95%.

## Verificacion previa al cierre definitivo

La version E3 fue enviada inicialmente a GitHub,
pero el workflow de calidad detecto una diferencia
de integridad en la fuente SNIIV.

El defecto DEF-E3-003 fue corregido y verificado
en Windows y Docker Linux con Python 3.11.18.

- 63 huellas SHA-256 verificadas.
- 55 pruebas aprobadas y cero fallidas.
- Cobertura integral del 68.07%.
- Reproduccion exacta de 772 registros.
- Cero secretos detectados por Gitleaks.
- Cero vulnerabilidades conocidas segun pip-audit.

Evidencias:

- [Defecto DEF-E3-003](calidad/DEF-E3-003.md)
- [Verificacion Linux](../../resultados/calidad_e3/verificacion_linux_e3.log)
- [Seguridad final](calidad/SEGURIDAD_E3.md)

La correccion fue publicada y confirmada
mediante GitHub Actions.

## Evidencia de validacion remota

Fecha: 28 de noviembre de 2026.

Commit tecnico verificado: `8f2d3bf8f8c586d36e00654f5dfd6ae6caa8deee`.

| Comprobacion | Resultado |
|---|---|
| GitHub Actions calidad #19 | Aprobada, 73 segundos |
| GitHub Actions seguridad #2 | Aprobada, 9 segundos |
| Reproduccion desde clon limpio | 772 registros exactos |
| Dashboard publicado | 8 de 8 pruebas aprobadas |
| Integridad posterior al rebase | Correccion conservada |

La reproduccion se ejecuto a las 21:40:28 UTC.
Las dos fuentes Bronce conservaron sus huellas originales.

La validacion del dashboard y del clon limpio fue
realizada por la desarrolladora, no por un tercero.

- [GitHub Actions](https://github.com/chareyesjaramillo17801-rgb/trusted-data-lab-colima/actions)
- [Commit tecnico](https://github.com/chareyesjaramillo17801-rgb/trusted-data-lab-colima/commit/8f2d3bf8f8c586d36e00654f5dfd6ae6caa8deee)
- [Evidencia de cierre remoto](calidad/VALIDACION_REMOTA.md)

La disponibilidad del 95% permanece sin acreditarse.
