# Entrega E4 · TDL Habitat, Observatorio Inmobiliario de Colima

**Integrante:** Christian Aylen Reyes Jaramillo · **Modalidad:** individual · **Carrera:** Ingeniería en Sistemas Computacionales · **Institución:** Tecnológico Nacional de México, Campus Colima
**Fecha:** 4 de diciembre de 2026 · **Etiqueta de entrega:** `e4` · **Registro oficial:** una vez en el formulario del Proyecto Integrador antes de las 23:59 h de Colima, con el enlace a la etiqueta verificada
**Observatorio público:** [TDL Habitat en Render](https://trusted-data-lab-colima.onrender.com/).
**Tablero de respaldo:** [Streamlit histórico](https://trusted-data-lab-colima-8dbknfsg2lhzub8uvrrhqo.streamlit.app/~/+/). El respaldo corresponde a la versión histórica. Para reproducir la interfaz React localmente, consulta la [guía de arranque](../../frontend/README.md).

## Resumen en tres líneas

TDL Habitat conecta registros SNIIV, índice SHF y límites INEGI para priorizar estudios de vivienda en Colima.
El corte E3 se reproduce en 772 filas y el corte operativo se regenera con el pipeline histórico.
La extensión conserva la trazabilidad y presenta los hallazgos con su cobertura, supuestos y límites.

## Ingeniería de Datos

| Criterio | Evidencia | Estado |
|---|---|---|
| Fuentes, captura automatizada y puerta de calidad | [Reporte técnico](../reporte-final.pdf), [workflow de captura](../../.github/workflows/captura.yml), [pipeline](../../pipeline/ejecutar.py) | Verificado. La consulta SNIIV de ensayo documentó contenido repetido. |
| Capas, linaje y producto abierto | [Linaje](../E2/LINAJE.md), [ficha de datos](../E3/datasheet.md), [manifiesto E3](../../data/publicacion/e3/SHA256SUMS.txt) | 772 filas y diez huellas verificadas. |
| Demo hasta el tablero | [Guía en vivo](demo-en-vivo.md), [ensayo](evidencias/flujo-resumen.md) | Ensayo técnico documentado. [Grabación continua del ensayo de contingencia](plan-b-evidencia.mp4). Presentación ante jurado sin constancia. |

## Análisis Estadístico

| Criterio | Evidencia | Estado |
|---|---|---|
| Tres hallazgos con límites y acciones | [Reporte de inteligencia de dos páginas](reporte-inteligencia.pdf) | Preparado con el corte fijo E3. |
| Pronósticos, experimento, PCA y MANOVA | [Reporte final](../reporte-final.pdf), [E1](../E1/ENTREGA.md), [experimento E2](../E2/estadistica/INFORME_ESTADISTICA_E2.md), [multivariado E3](../E3/estadistica/ANALISIS_MULTIVARIADO.md), [cuadernos reproducibles](#laboratorio-estadístico-reproducible) | Evidencia histórica preservada. Análisis multivariado exploratorio. |
| Comunicación de resultados | [Presentación](presentacion.pptx), [guion de siete minutos](guion-pitch.md), [defensa](preguntas-defensa.md) | Materiales preparados para exposición individual. |

## Calidad en los Sistemas de Información

| Criterio | Evidencia | Estado |
|---|---|---|
| SQA, auditoría, pruebas y seguridad | [Plan SQA](../E1/PLAN_SQA.md), [respuesta a la auditoría](../E3/calidad/RESPUESTA_AUDITORIA.md), [verificación](evidencias/flujo-resumen.md) | 55 pruebas históricas, 68.09% de cobertura, seis pruebas de API y navegación verificada. El cierre no cambia los estados históricos de auditoría. |
| Sello TDL | [Solicitud y evidencias](../E3/calidad/SOLICITUD_SELLO_TDL.md) | Solicitado. Disponibilidad temporal y reproducción formal por tercero pendientes. |

## Relatoría final y proyecto

[Relatoría E0 a E4](../relatoria-E4.md) · [Modelo de negocio](modelo-negocio.md) · [Guion de video](guion-video.md) · [Video de portafolio](video-portafolio.mp4) · [Matriz de rúbrica](matriz-rubrica.md)

## Issues de la entrega anterior

Se respetaron los estados de los hallazgos E3 escritos en la [respuesta de auditoría](../E3/calidad/RESPUESTA_AUDITORIA.md). El cierre E4 corrigió el procedimiento de instalación y la referencia al favicon; su evidencia está en la [validación E4](evidencias/flujo-resumen.md). La búsqueda de issues abiertos y cerrados del repositorio devolvió cero issues visibles al cierre. Los hallazgos de auditoría son una evidencia distinta y sus estados siguen en la respuesta original. No se atribuye un cierre a un commit E4 inexistente.

## Uso de IA generativa

Se utilizó ChatGPT/Codex para apoyar la revisión, redacción, maquetación y automatización de verificaciones. El video de portafolio incluye la voz de Christian Aylen Reyes Jaramillo y grabaciones del observatorio. ChatGPT/Codex apoyó la sincronización y la edición. Toda cifra se cotejó con productos y verificaciones existentes. Los supuestos del piloto económico se presentan como estimaciones. La evidencia del ensayo se distingue de la presentación ante jurado.

## Laboratorio estadístico reproducible

- [E1 · Series y pronósticos](../../laboratorio/01-pronosticos-e1.ipynb)
- [E2 · Experimento factorial y ANOVA](../../laboratorio/02-experimento-e2.ipynb)
- [E3 · PCA y MANOVA](../../laboratorio/03-multivariado-e3.ipynb)

En el entorno Python 3.11 de un clon, instalar las dependencias con `python -m pip install -r requirements-e3.txt jupyterlab`, ejecutar `python -m jupyterlab` y abrir cada cuaderno desde `laboratorio/`. Seleccionar el mismo kernel y ejecutar todas las celdas. Los cálculos trabajan en copias temporales y conservan las evidencias históricas.

## Alojamiento conjunto de React y FastAPI

El [Dockerfile](../../Dockerfile) compila React y regenera Plata, Oro y pronósticos a partir del Bronce versionado en cada compilación. Una aplicación sirve el portal y el API en el mismo origen. En Render, conectar el repositorio de GitHub y crear un Web Service **Free**, rama `main`, entorno **Docker**, directorio raíz vacío y health check `/healthz`. Activar **On Commit**. Al entrar en `main` una captura automática nueva, el siguiente build vuelve a generar los productos; el servicio conserva los productos de su imagen al reiniciar. El [despliegue público en Render](https://trusted-data-lab-colima.onrender.com/) se verificó por HTTPS sin iniciar sesión; se comprobaron el Centro Técnico y los cortes histórico y operativo.