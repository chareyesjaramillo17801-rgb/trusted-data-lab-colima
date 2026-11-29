# Relatoria E3 - Observatorio inmobiliario de Colima

**Proyecto:** TRUSTED DATA LAB.
**Modalidad:** individual.
**Periodo:** 27 y 28 de noviembre de 2026.

## 1. Que objetivo medible se establecio?

Optimizar el pipeline de procesamiento sin alterar sus
resultados, publicar datasets reproducibles, identificar
patrones multivariados del mercado habitacional y mejorar
la calidad del software conforme a los hallazgos de auditoria.

Se establecieron metas internas de reduccion del tiempo
de procesamiento del 20% y de memoria del 10%, ademas
del umbral docente de cobertura de pruebas del 60%.

## 2. Como se desarrollo el trabajo?

El 27 de noviembre se realizaron las mediciones iniciales,
la optimizacion del pipeline y las pruebas de robustez.

El 28 de noviembre se completaron los experimentos
comparativos, la preparacion de datasets, el analisis
multivariado, las visualizaciones, las pruebas de calidad,
las acciones correctivas y la documentacion.

El trabajo fue realizado individualmente.

Al corte de las 13:03 del 28 de noviembre, se estimaron
6 horas y 3 minutos de trabajo E3 y un acumulado de
28 horas y 18 minutos entre E0 y E3.

Los tiempos son retrospectivos y no cronometrados.

## 3. Que decisiones tecnicas se tomaron?

- Se sustituyo la lectura de Excel mediante openpyxl
  por python-calamine, despues de comprobar la equivalencia
  de los datos y medir el rendimiento.
- Se sustituyeron validaciones iterativas por operaciones
  vectorizadas. Se rechazo eliminar validaciones para
  conseguir una mejora artificial del rendimiento.
- Se estandarizaron seis variables para PCA y se transformo
  la variacion anual de registros habitacionales.
  Se conservaron los valores atipicos y se rechazo
  eliminarlos sin una justificacion estadistica.

## 4. Que errores se encontraron y como se corrigieron?

DEF-E3-001: la optimizacion de validaciones produjo
alteraciones de tipos numericos en lotes mixtos.
Se corrigio la conversion de tipos y se incorporaron
pruebas de regresion.

DEF-E3-002: se identificaron incumplimientos de estilo
en extractores historicos. Se corrigieron mediante Ruff.

La auditoria recibida identifico nueve hallazgos:
uno mayor, ocho menores y ninguno critico.
Todos cuentan con acciones de seguimiento, aunque
algunos permanecen abiertos o pendientes de verificacion.

## 5. Como se integraron las tres materias?

**Ingenieria de Datos:** se optimizo el pipeline mediante
validaciones vectorizadas, filtrado anticipado y un motor
de lectura Excel mas eficiente. En diez ejecuciones por
version se redujo el tiempo promedio de 6.046 a 3.707
segundos (38.69%) y la memoria pico promedio de 129.78
a 125.18 MiB (3.55%). Los siete productos comparados
fueron identicos. Se alcanzo la meta temporal, pero no
la meta interna de reduccion de memoria.

**Estadistica:** se analizaron 123 observaciones
municipales-trimestrales y seis variables numericas.
Los dos primeros componentes principales explicaron
el 69.98% de la varianza. MANOVA permitio explorar
diferencias conjuntas entre Manzanillo y Villa de Alvarez.
La falta de normalidad multivariada y la dependencia
temporal limitan la interpretacion inferencial.

**Calidad de Software:** se aprobaron 55 pruebas
automatizadas y se alcanzo una cobertura integral
del 68.07% en Windows y Linux. Ruff no reporto errores y pip-audit no
identifico vulnerabilidades conocidas. Gitleaks no
detecto secretos. Se elaboraron autoevaluaciones
MoProSoft y CMMI, una retrospectiva PSP y una
solicitud de evaluacion del Sello TDL.

DEF-E3-003: Git altero los saltos de linea de Bronce.
Se preservaron los bytes originales mediante atributos Git.
La correccion fue verificada en Linux y GitHub Actions.

## 6. Donde se encuentran las evidencias?

- [Optimizacion](E3/optimizacion.md)
- [Datasheet](E3/datasheet.md)
- [Datasets](../data/publicacion/e3/)
- [Analisis multivariado](E3/estadistica/ANALISIS_MULTIVARIADO.md)
- [Cobertura](E3/calidad/COBERTURA.md)
- [Defecto DEF-E3-003](E3/calidad/DEF-E3-003.md)
- [Auditoria](E3/calidad/RESPUESTA_AUDITORIA.md)
- [Retrospectiva PSP](E3/calidad/RETROSPECTIVA_PSP.md)
- [Solicitud del Sello TDL](E3/calidad/SOLICITUD_SELLO_TDL.md)
- [Validacion remota](E3/calidad/VALIDACION_REMOTA.md)

## Declaracion de uso de inteligencia artificial

Se utilizo ChatGPT como apoyo para generar y revisar
codigo, interpretar resultados, disenar pruebas,
estructurar documentacion y resolver errores.

La ejecucion de comandos y la comprobacion de los
resultados locales fueron realizadas por el estudiante.

## Limitaciones pendientes

La disponibilidad del 95% no se encuentra acreditada.
CI de calidad y seguridad fueron aprobados. El clon limpio
reprodujo 772 registros y el dashboard publicado aprobo
ocho pruebas manuales. Falta la reproduccion por un tercero.
Los tiempos PSP corresponden a un corte retrospectivo.
