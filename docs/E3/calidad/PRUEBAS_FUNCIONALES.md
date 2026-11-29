# Validacion funcional del tablero E3

Fecha: 28 de noviembre de 2026.

Tipo de prueba: funcional manual de caja negra.

Responsable: desarrolladora del observatorio.

## Resultados

| ID | Funcionalidad evaluada | Resultado |
|---|---|---|
| PF-E3-01 | Conservacion de las funcionalidades anteriores | APROBADA |
| PF-E3-02 | Visualizacion del nuevo modulo E3 | APROBADA |
| PF-E3-03 | Filtros de observaciones | APROBADA |
| PF-E3-04 | Zoom y vista satelital | APROBADA |
| PF-E3-05 | Consulta de puntuaciones municipales | APROBADA |
| PF-E3-06 | Interaccion con el mapa factorial | APROBADA |
| PF-E3-07 | Visualizacion de las seis graficas | APROBADA |
| PF-E3-08 | Descarga del dataset | APROBADA |

## Indicadores

- Pruebas realizadas: 8.
- Pruebas aprobadas: 8.
- Pruebas fallidas: 0.
- Tasa de aprobacion: 100%.

## Componentes evaluados

- dashboard/app.py
- dashboard/seccion_e3.py

## Limitaciones

Los resultados corresponden a pruebas manuales reportadas
por la desarrolladora en su entorno local.

No constituyen pruebas de carga, seguridad, accesibilidad
ni disponibilidad del servicio desplegado en produccion.

La validacion automatizada y la cobertura de codigo
se documentan por separado.

## Validacion del dashboard publicado

Fecha: 28 de noviembre de 2026.

Entorno: Streamlit Community Cloud.

| ID | Funcionalidad | Resultado |
|---|---|---|
| PF-REM-01 | Seccion E3 visible | APROBADA |
| PF-REM-02 | Mapa interactivo de componentes principales | APROBADA |
| PF-REM-03 | Filtros de municipio, anio y trimestre | APROBADA |
| PF-REM-04 | Grafica factorial interactiva | APROBADA |
| PF-REM-05 | Seis graficas del analisis multivariado | APROBADA |
| PF-REM-06 | Resultados de MANOVA | APROBADA |
| PF-REM-07 | Descarga de datasets | APROBADA |
| PF-REM-08 | Secciones anteriores E1 y E2 | APROBADA |

Resultado: 8 de 8 pruebas aprobadas.

Las pruebas fueron realizadas y reportadas por la
desarrolladora. No constituyen una medicion de
disponibilidad continua ni una auditoria independiente.

Dashboard:
https://trusted-data-lab-colima-8dbknfsg2lhzub8uvrrhqo.streamlit.app
