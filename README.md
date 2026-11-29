# TRUSTED DATA LAB - Observatorio inmobiliario de Colima

Proyecto academico individual de Ingenieria en Sistemas Computacionales.

**Responsable:** Christian Aylen Reyes Jaramillo.

**Institucion:** Tecnologico Nacional de Mexico, Campus Colima.

**Sector:** Vivienda y mercado inmobiliario.

**Estado:** E3 en revision final.

## Objetivo

Analizar la evolucion del mercado habitacional de Colima
mediante datos institucionales, procesos reproducibles,
indicadores estadisticos y visualizaciones interactivas.

El observatorio busca apoyar a agentes inmobiliarios,
desarrolladores, valuadores e investigadores en la
identificacion de tendencias y oportunidades de analisis.

## Dashboard interactivo

[Consultar el observatorio](https://trusted-data-lab-colima-8dbknfsg2lhzub8uvrrhqo.streamlit.app)

El dashboard integra:

- Indicadores historicos de vivienda.
- Pronosticos exploratorios.
- Mapa interactivo de los municipios de Colima.
- Comparaciones municipales.
- Analisis de componentes principales.
- Mapa factorial interactivo.
- Resultados MANOVA.
- Descarga de datasets curados.

## Resultados principales

| Indicador | Resultado documentado |
|---|---:|
| Registros originales SNIIV procesados | 2140 |
| Registros SHF de Colima | 258 |
| Observaciones trimestrales SNIIV | 383 |
| Comparaciones municipales | 131 |
| Observaciones del paquete de publicacion | 772 |
| Municipios con geometria oficial | 10 |
| Observaciones del analisis multivariado | 123 |
| Variables numericas del PCA | 6 |
| Varianza explicada por PC1 y PC2 | 69.98% |
| Reduccion del tiempo medio del pipeline | 38.69% |
| Reduccion de memoria pico media | 3.55% |
| Pruebas aprobadas en la validacion integral previa | 55 |
| Cobertura previa de pipeline y extractores | 68.07% |
| Completitud bruta global de Oro | 99.3781% |
| Completitud aplicable de Oro | 100% |

Las mediciones corresponden a las evidencias documentadas
en las entregas. La cobertura y las pruebas se actualizaran
tras la verificacion integral de la version definitiva.

## Arquitectura de datos

    Fuentes institucionales
              |
              v
    Bronce: archivos originales y metadatos
              |
              v
    Plata: limpieza, normalizacion y validacion
              |
              +----> Cuarentena
              |
              v
    Oro: agregaciones e integracion
              |
              v
    Analisis estadistico y control de calidad
              |
              v
    Dashboard y publicacion de datasets

## Entregables

| Entrega | Contenido | Documentacion |
|---|---|---|
| E0 | Propuesta, fuentes y captura automatizada | [E0](docs/E0/ENTREGA.md) |
| E1 | Limpieza, validacion y cuarentena | [E1](docs/E1/ENTREGA.md) |
| E2 | Experimentacion, calidad y analisis geoespacial | [E2](docs/E2/ENTREGA.md) |
| E3 | Optimizacion, PCA, MANOVA y publicacion | [E3](docs/E3/ENTREGA.md) |

## Evidencias E3

- [Optimizacion del pipeline](docs/E3/optimizacion.md)
- [Analisis multivariado](docs/E3/estadistica/ANALISIS_MULTIVARIADO.md)
- [Completitud de Oro](docs/E3/calidad/COMPLETITUD_ORO.md)
- [Disponibilidad](docs/E3/calidad/DISPONIBILIDAD_E3.md)
- [Cobertura de pruebas](docs/E3/calidad/COBERTURA.md)
- [Respuesta a la auditoria](docs/E3/calidad/RESPUESTA_AUDITORIA.md)
- [Retrospectiva PSP](docs/E3/calidad/RETROSPECTIVA_PSP.md)
- [Validacion remota previa](docs/E3/calidad/VALIDACION_REMOTA.md)
- [Solicitud del Sello TDL](docs/E3/calidad/SOLICITUD_SELLO_TDL.md)
- [Relatoria E3](docs/relatoria-E3.md)

## Dataset abierto

[Consultar paquete de publicacion](data/publicacion/e3/README.md)

Se distribuyen tres tablas en CSV y Parquet,
con diccionario, metadatos y manifiesto SHA256.

- [Datasheet](docs/E3/datasheet.md)
- [Diccionario](data/publicacion/e3/diccionario_datos.csv)
- [Metadatos](data/publicacion/e3/metadatos.json)
- [Licencia](data/publicacion/e3/LICENSE.md)
- [Integridad SHA256](data/publicacion/e3/SHA256SUMS.txt)

Las aportaciones originales se ofrecen bajo CC BY 4.0.
Los datos institucionales conservan sus condiciones
originales de reutilizacion y atribucion.

## Reproduccion exacta de E3

Entorno de referencia: Python 3.11.

Desde la raiz del repositorio:

    python -m pip install -r requirements-e3.txt
    python -m pipeline.reproducir_e3

El procedimiento utiliza las fuentes Bronce fijas,
verifica sus hashes y compara los tres datasets
reproducidos con los publicados.

Para ejecutar las pruebas:

    python -m pytest -q

Para iniciar el dashboard:

    python -m streamlit run dashboard/app.py

## Automatizacion

- [Captura de fuentes](.github/workflows/captura.yml)
- [Integracion continua y calidad](.github/workflows/e1-calidad.yml)
- [Seguridad y Gitleaks](.github/workflows/seguridad.yml)

## Fuentes institucionales

- [SEDATU / SNIIV](https://sniiv.sedatu.gob.mx/)
- [Sociedad Hipotecaria Federal](https://www.gob.mx/shf)
- [INEGI](https://www.inegi.org.mx/)

[Declaracion de etica y legalidad](docs/etica-datos.md)

## Limitaciones

- Los registros SNIIV no representan toda la oferta inmobiliaria.
- El indice SHF no representa precios monetarios ni alquileres.
- La comparacion conjunta se limita a Manzanillo y Villa de Alvarez.
- La ausencia de registros no equivale a cero viviendas.
- Existen periodos con cobertura mensual incompleta.
- Los resultados MANOVA son exploratorios por las limitaciones
  de normalidad multivariada y dependencia temporal.
- La disponibilidad temporal del 95% no esta acreditada.
- La reproduccion por un tercero independiente esta pendiente.
- No se identifico una licencia individual explicita del Excel SHF.

El proyecto no constituye una publicacion oficial de las
instituciones proveedoras ni una recomendacion financiera.
