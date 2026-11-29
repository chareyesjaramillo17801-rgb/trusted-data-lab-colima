# Relatoria E3 - Observatorio inmobiliario de Colima

**Integrante:** Christian Aylen Reyes Jaramillo.
**Modalidad:** individual.
**Periodo:** 27 y 28 de noviembre de 2026.

## 1. Que objetivo medible se establecio?

Reducir el tiempo del pipeline al menos 20% y la memoria
10%, conservar sus resultados, alcanzar una cobertura de
pruebas del 60%, publicar datos reproducibles y desarrollar
el analisis multivariado del mercado habitacional.

## 2. Como se desarrollo el trabajo?

El 27 de noviembre se realizaron las mediciones iniciales,
la optimizacion y las pruebas de robustez. El 28 se
completaron los experimentos, datasets, PCA, MANOVA,
dashboard, controles de calidad y documentacion.

El trabajo fue individual. Al corte de las 20:19 del
28 de noviembre se estimaron 11 h 19 min para E3 y
33 h 34 min acumuladas entre E0 y E3.
Son tiempos retrospectivos, no cronometrados.

## 3. Que decisiones tecnicas se tomaron?

- Sustituir openpyxl por python-calamine tras comprobar
  equivalencia y rendimiento; se descarto conservar
  el motor anterior como opcion de produccion.
- Vectorizar las validaciones sin eliminar controles
  para conseguir mejoras artificiales.
- Estandarizar seis variables y transformar el crecimiento
  anual de registros, conservando los atipicos en lugar
  de eliminarlos sin justificacion.

## 4. Que errores se encontraron y como se corrigieron?

DEF-E3-001: tipos numericos en lotes mixtos; conversion
controlada y pruebas de regresion.

DEF-E3-002: incumplimientos de estilo en extractores;
correccion mediante Ruff.

DEF-E3-003: alteracion de bytes Bronce por Git;
atributos de integridad y validacion en Linux y CI.

DEF-E3-004: problemas de analisis estatico del benchmark;
correccion y revalidacion funcional local.

Los nueve hallazgos de auditoria tienen seguimiento;
ninguno es critico, aunque persisten acciones abiertas.

## 5. Como se integraron las tres materias?

**Ingenieria de Datos:** el pipeline redujo su tiempo medio
38.69% y memoria pico media 3.55%, conservando siete
productos. Se cumplio la meta temporal, no la de memoria.
El extractor redujo 95% los archivos de datos redundantes
en pruebas controladas, con mayor latencia.
Se prepararon tres datasets con 772 registros.

**Estadistica:** se analizaron 123 observaciones y seis
variables. PC1 y PC2 explicaron 69.98% de la varianza.
MANOVA permitio explorar diferencias entre Manzanillo y
Villa de Alvarez. La no normalidad y dependencia temporal
limitan las conclusiones inferenciales.

**Calidad de Software:** la candidata aprobo 55
pruebas en Linux con cobertura del 68.09%. Oro alcanzo 99.3781%
de completitud bruta y 100% aplicable. Se documentaron
MoProSoft, CMMI, PSP, seguridad y solicitud del Sello TDL.

## 6. Donde se encuentran las evidencias?

- [Ficha E3](E3/ENTREGA.md).
- [Optimizacion](E3/optimizacion.md).
- [Datasheet](E3/datasheet.md).
- [Estadistica](E3/estadistica/ANALISIS_MULTIVARIADO.md).
- [Auditoria](E3/calidad/RESPUESTA_AUDITORIA.md).
- [PSP](E3/calidad/RETROSPECTIVA_PSP.md).
- [Validacion remota](E3/calidad/VALIDACION_REMOTA.md).

## Declaracion de uso de inteligencia artificial

Se utilizo ChatGPT para apoyar la generacion y revision
de codigo, pruebas, interpretacion estadistica y
documentacion. La ejecucion y comprobacion de resultados
fueron realizadas por la responsable del proyecto.

## Limitaciones

La disponibilidad temporal del 95% no esta acreditada.
La reproduccion propia desde clon limpio fue exitosa,
pero falta un tercero independiente. Los tiempos PSP
son retrospectivos y la candidata complementaria fue validada localmente;
falta su confirmacion remota antes del etiquetado.
