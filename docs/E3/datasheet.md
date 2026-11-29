# Datasheet for Datasets — Observatorio inmobiliario de Colima

## Ficha de identificación

| Elemento | Descripción |
|---|---|
| Proyecto | TRUSTED DATA LAB |
| Dataset | Observatorio inmobiliario de Colima |
| Versión | 1.0.0-e3 |
| Región | Colima, México |
| Responsable | Christian Aylen Reyes Jaramillo |
| Institución | Tecnológico Nacional de México, Campus Colima |
| Sector | Vivienda y mercado inmobiliario |
| Formatos | CSV y Parquet |
| Idioma | Español |
| Observaciones | 772 distribuidas en tres tablas |
| Estado | Preparado para publicación |

## 1. Motivación

### Propósito

Facilitar el análisis histórico del mercado de vivienda en Colima
mediante la integración de registros habitacionales e indicadores
institucionales de precios.

### Problema atendido

La dispersión de información inmobiliaria entre distintas fuentes
dificulta su consulta, comparación y aprovechamiento analítico.

El observatorio proporciona una base de datos curada, documentada
y reproducible para identificar tendencias temporales y territoriales.

### Usuarios potenciales

- Agentes inmobiliarios.
- Desarrolladores de vivienda.
- Valuadores.
- Investigadores y estudiantes.
- Instituciones de planeación territorial.
- Personas interesadas en tendencias inmobiliarias.

### Financiamiento

Proyecto académico desarrollado individualmente.
No se documenta financiamiento externo.

## 2. Composición

### 2.1 Registros trimestrales SNIIV

- Archivo: registros_trimestrales.
- Unidad de observación: municipio, año y trimestre.
- Registros: 383.
- Columnas: 10.
- Cobertura: 2010-T1 a 2026-T3.
- Viviendas registradas acumuladas: 52,033.
- Municipios representados: 8.
- Duplicados: 0.
- Nulos: 0.

| Municipio | Observaciones trimestrales |
|---|---:|
| Colima | 67 |
| Villa de Álvarez | 67 |
| Manzanillo | 66 |
| Tecomán | 64 |
| Coquimatlán | 43 |
| Armería | 27 |
| Cuauhtémoc | 27 |
| Comala | 22 |

Ixtlahuacán y Minatitlán no presentan registros en el conjunto
analizado. Esto no implica ausencia de actividad habitacional.

El trimestre 2026-T3 es parcial porque la información mensual
disponible llega hasta agosto de 2026.

La evaluacion complementaria identifico 191 de 383 observaciones trimestrales
con menos de tres meses observados (49.87%). Las 192 restantes presentan
registros en los tres meses del trimestre.

Esto mide presencia mensual, no garantiza cobertura exhaustiva del mercado.

Consultar [cobertura trimestral](../../resultados/calidad_e3/cobertura_trimestral_sniiv.csv).

### 2.2 Índice SHF Colima

- Archivo: indice_shf_colima.
- Unidad de observación: territorio, año y trimestre.
- Registros: 258.
- Columnas: 15.
- Cobertura: 2005-T1 a 2026-T2.
- Registros estatales: 86.
- Registros municipales: 172.
- Municipios: Manzanillo y Villa de Álvarez.
- Duplicados: 0.

El índice expresa la evolución de los precios de vivienda
en puntos de índice, no en pesos mexicanos.

### 2.3 Comparación municipal

- Archivo: comparacion_municipal.
- Unidad de observación: municipio, año y trimestre.
- Registros: 131.
- Columnas: 16.
- Cobertura: 2010-T1 a 2026-T2.
- Municipios: Manzanillo y Villa de Álvarez.
- Viviendas registradas acumuladas: 33,584.
- Duplicados: 0.
- Nulos: 0.

Se construyó mediante una unión interna de registros SNIIV
e índices SHF con coincidencia municipal y temporal.

Contiene 66 observaciones de Villa de Álvarez y 65 de Manzanillo.

Las viviendas de esta tabla forman parte del conjunto SNIIV
y no deben sumarse nuevamente al total general.

### 2.4 Calidad y valores faltantes

| Dataset | Completitud bruta | Completitud aplicable |
|---|---:|---:|
| Registros trimestrales | 100% | 100% |
| Índice SHF | 91.1111% | 100% |
| Comparación municipal | 100% | 100% |

SHF contiene 344 nulos estructurales:

- 258 en Global, campo no aplicable al alcance seleccionado.
- 86 en Municipio, correspondientes a observaciones estatales.

No se imputaron estos valores.

La completitud aplicable excluye las celdas estructuralmente
no aplicables del denominador.

Los tres conjuntos presentan cero claves dimensionales duplicadas.

### 2.5 Diccionario de datos

Se proporciona un diccionario con los 41 campos de las tres tablas.

Cada campo incluye nombre, tipo, descripción, unidad, rol,
cantidad de nulos, valores únicos y aplicabilidad de nulos.

### 2.6 Privacidad

El paquete contiene datos institucionales agregados.

No incluye nombres, teléfonos, domicilios particulares,
identificadores personales ni respuestas individuales de entrevistas.

## 3. Proceso de recolección

### 3.1 SNIIV / SEDATU

Fuente: Sistema Nacional de Información e Indicadores de Vivienda.

https://sniiv.sedatu.gob.mx/Reporte/Datos_abiertos

La información se obtiene mediante la API institucional de Registro
de Vivienda y se conserva en la capa Bronce.

Archivo utilizado:

data/bronce/sniiv_registro/registro_20261127T215744Z.json

Fecha de captura registrada: 27 de noviembre de 2026,
21:57:44 UTC.

Método de verificación: metadatos de captura.

Registros originales procesados: 2,140.

SHA256:

d147db5df6ae7ac835532b84d45041a315a21e50e897ba78e434b8b7cd5a4273

### 3.2 Sociedad Hipotecaria Federal

Fuente: Índice SHF de Precios de la Vivienda.

Archivo utilizado:

data/bronce/shf/Indice_SHF_datos_abiertos_2_trim_2026.xlsx

Archivo original: 10,406 registros.

Registros seleccionados de Colima: 258.

Fecha de modificación registrada:

2026-11-09T21:54:01.251196+00:00

Esta fecha procede del sistema de archivos y no constituye
una hora de descarga verificada.

SHA256:

74a86c883f0345d77d3ffd007193b72461ba75c5585009428702bb1c4d543c70

### 3.3 Método de selección

Se seleccionaron registros correspondientes al estado de Colima.

La cobertura territorial depende de la disponibilidad de las
fuentes institucionales. No se trata de una muestra aleatoria
de todas las viviendas existentes en el estado.

## 4. Preprocesamiento, limpieza y transformación

### Capa Bronce

Conservación de archivos originales y metadatos disponibles.

### Capa Plata

- Normalización de textos y espacios.
- Estandarización de claves geográficas.
- Validación de municipios y periodos.
- Validación de cantidades e índices.
- Detección de claves dimensionales duplicadas.
- Separación de registros rechazados en cuarentena.
- Conservación de identificadores originales.
- Tratamiento diferenciado de nulos estructurales.

### Capa Oro

- Agregación trimestral de registros SNIIV.
- Clasificación geográfica de registros SHF.
- Integración municipal y temporal de ambas fuentes.
- Conservación del linaje por registro.
- Generación de identificadores técnicos.

### Optimización E3

Se aplicó filtrado temprano de SHF, validaciones vectorizadas,
consolidación de agregaciones, restauración de tipos numéricos
y sustitución del motor de lectura Excel por Calamine.

| Indicador | Antes | Después | Reducción |
|---|---:|---:|---:|
| Tiempo medio | 6.0458 s | 3.7069 s | 38.69% |
| Media de memoria pico | 129.7836 MiB | 125.1793 MiB | 3.55% |
| Defectos sintéticos no controlados | 7 | 0 | 100% |
| Ejecuciones normales fallidas | 0 | 0 | No aplica |

Se realizaron diez mediciones alternadas por versión.

La reducción de memoria no demuestra por sí sola
una mejora estadísticamente significativa.

Se aprobaron 15 escenarios sintéticos individuales y
12 pruebas adicionales de robustez con lotes mixtos.

En una etapa inicial de optimizacion se aprobaron 24 pruebas automatizadas.

La validacion integral posterior obtuvo 55 pruebas aprobadas y una cobertura
de 68.07% sobre pipeline y extractores. La verificacion final de E3
actualizara estos indicadores.

Se comprobó equivalencia exacta de siete productos Parquet
respecto de la referencia original.

Consultar [optimización](optimizacion.md) para conocer
la metodología, los resultados y sus limitaciones.

## 5. Usos recomendados

- Análisis histórico de registros habitacionales.
- Comparación temporal del índice de precios.
- Visualización de tendencias municipales.
- Estudios exploratorios del mercado inmobiliario.
- Planeación y análisis territorial.
- Desarrollo de modelos estadísticos exploratorios.
- Reproducción de prácticas académicas de ingeniería de datos.

## 6. Usos no recomendados

- Estimar directamente el precio monetario de una vivienda.
- Interpretar el índice SHF como precio de alquiler.
- Determinar disponibilidad actual de inmuebles.
- Identificar propietarios o arrendatarios.
- Extrapolar resultados municipales a todo Colima sin justificación.
- Interpretar asociaciones estadísticas como causalidad.
- Considerar los registros ausentes como cantidades iguales a cero.
- Utilizar el trimestre parcial de 2026 como si fuera completo.
- Tomar decisiones financieras definitivas sin información adicional.

## 7. Distribución y licencia

La distribución prevista se realiza mediante el repositorio público
del proyecto y su versión identificada con el tag e3.

Repositorio:

https://github.com/chareyesjaramillo17801-rgb/trusted-data-lab-colima

Directorio de distribución:

data/publicacion/e3/

Los formatos disponibles son CSV y Parquet.

Las aportaciones originales se ofrecen bajo CC BY 4.0,
en la medida en que existan derechos sobre ellas.

Los datos institucionales conservan sus condiciones originales
de reutilización y atribución.

No se identificó una licencia individual explícita del Excel SHF.

Los metadatos JSON incluyen el alcance de CC BY 4.0, las condiciones
institucionales y los enlaces de atribucion. La licencia de las
aportaciones originales no sustituye los derechos de terceros.

Consultar:

- [Licencia y atribución](../../data/publicacion/e3/LICENSE.md)
- [Declaración ética y legal](../etica-datos.md)
- [Diccionario](../../data/publicacion/e3/diccionario_datos.csv)
- [Metadatos](../../data/publicacion/e3/metadatos.json)

## 8. Mantenimiento

La captura SNIIV se realiza mediante el flujo automatizado
del repositorio.

El índice SHF depende de la disponibilidad de nuevas publicaciones
institucionales.

El paquete E3 corresponde a una versión fija y no debe modificarse
silenciosamente cuando se reciban nuevas capturas.

Las futuras versiones deberán actualizar sus metadatos,
documentación, controles de calidad y huellas de integridad.

No se garantiza mantenimiento permanente después del proyecto académico.

Las observaciones y errores pueden reportarse mediante
el sistema de Issues del repositorio.

## 9. Reproducibilidad

### Reproduccion exacta de la version E3

Instalar las dependencias desde la raiz del repositorio:

    python -m pip install -r requirements-e3.txt

Ejecutar:

    python -m pipeline.reproducir_e3

Este procedimiento utiliza las dos fuentes Bronce fijas,
comprueba sus hashes SHA256 y ejecuta el pipeline
en un directorio temporal.

Se comparan exactamente los tres productos Parquet
reproducidos con los productos publicados.

La validacion previa desde un clon limpio, realizada
por el responsable del proyecto, reprodujo las 772
observaciones sin modificar los archivos originales.

Consultar [validacion remota](calidad/VALIDACION_REMOTA.md).

La reproduccion por un tercero independiente
permanece pendiente.

### Generacion de una nueva version

El pipeline general selecciona las capturas disponibles.
Su ejecucion puede producir resultados diferentes
si se incorporan nuevas fuentes.

Para una nueva version controlada:

    python -m pipeline.ejecutar
    python -m pipeline.publicacion_e3
    python -m pipeline.diccionario_e3
    python -m pipeline.verificar_publicacion_e3

Estos comandos pueden modificar productos generados.
No deben ejecutarse sobre la version fija publicada
sin respaldo y control de version.

### Pruebas automatizadas

    python -m pytest -q

### Integridad

El paquete incluye un manifiesto SHA256 de diez archivos.

La comprobacion independiente debe comparar las huellas
de los archivos contra el manifiesto existente antes
de regenerarlo.

## 10. Referencias

- SEDATU. Sistema Nacional de Información e Indicadores de Vivienda.
- Sociedad Hipotecaria Federal. Índice SHF de Precios de la Vivienda.
- Lineamientos en materia de Datos Abiertos de la Administración
  Pública Federal.
  https://sidof.segob.gob.mx/notas/docFuente/5767742
- Gebru et al. (2021). Datasheets for Datasets.
  https://doi.org/10.1145/3458723
- Documentación de ética, linaje y optimización de TRUSTED DATA LAB.
