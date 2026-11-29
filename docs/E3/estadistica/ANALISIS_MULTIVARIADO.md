# E3 - Analisis multivariado del mercado inmobiliario

## 1. Objetivo

Identificar relaciones y diferencias multivariadas entre los registros
de vivienda, los indices de precios y la composicion habitacional
de Manzanillo y Villa de Alvarez.

El analisis responde a la pregunta multivariada definida en E0.

## 2. Fuentes y unidad de analisis

- SEDATU / SNIIV: Registro de Vivienda.
- Sociedad Hipotecaria Federal: Indice de Precios de la Vivienda.
- Unidad de analisis: municipio-anio-trimestre.
- Periodo analizado: 2011-T1 a 2026-T2.
- Observaciones iniciales: 131.
- Observaciones excluidas: 8.
- Observaciones finales: 123.
- Manzanillo: 61 observaciones.
- Villa de Alvarez: 62 observaciones.

Las exclusiones corresponden a observaciones sin informacion
suficiente para calcular las variaciones anuales.

No se imputaron periodos faltantes ni se eliminaron observaciones
por presentar valores extremos.

## 3. Variables analiticas

| Variable | Unidad | Interpretacion |
|---|---|---|
| viviendas | Viviendas | Volumen trimestral de registros |
| indice_shf | Puntos de indice | Nivel relativo de precios |
| variacion_anual_indice | Porcentaje | Cambio interanual de precios |
| log_variacion_viviendas | Logaritmo de razon | Cambio interanual de registros |
| proporcion_media | Proporcion de 0 a 1 | Participacion del segmento medio |
| concentracion_hhi | Indice de 0 a 1 | Concentracion entre segmentos |

El HHI se calcula como la suma de los cuadrados de las
participaciones de los segmentos habitacionales.

La variacion anual se calcula respecto al mismo trimestre
del anio anterior.

La transformacion del crecimiento de viviendas corresponde
al logaritmo natural de la razon entre el volumen actual
y el volumen del mismo trimestre del anio anterior.

## 4. Covarianza y correlacion

Se calcularon matrices de covarianza y correlacion de Pearson.

En la matriz original destacan las siguientes relaciones:

- Indice SHF y variacion anual del indice: r = 0.7823.
- Proporcion media y concentracion HHI: r = 0.5972.
- Viviendas y proporcion media: r = -0.4953.
- Viviendas e indice SHF: r = -0.3164.

Estas asociaciones no implican causalidad.

Evidencias:

- [Covarianza definitiva](../../../resultados/estadistica_e3/covarianza_definitiva.csv)
- [Correlacion definitiva](../../../resultados/estadistica_e3/correlacion_definitiva.csv)
- [Correlacion original](../../../resultados/estadistica_e3/correlacion_original.csv)

![Matriz de correlacion](../../../resultados/estadistica_e3/02_correlacion.png)

## 5. Normalidad multivariada

Se aplico la prueba de Mardia y se calcularon distancias
de Mahalanobis al cuadrado.

| Indicador | Original | Transformada definitiva |
|---|---:|---:|
| Asimetria de Mardia | 42.4392 | 16.1248 |
| Curtosis de Mardia | 87.8534 | 59.8694 |
| Curtosis esperada | 48 | 48 |
| Atipicos potenciales | 7 | 8 |

Resultados definitivos:

- Chi-cuadrada de asimetria: 330.5588.
- Grados de libertad: 56.
- Valor p de asimetria: 1.4186e-40.
- Valor p de curtosis: 1.8474e-11.
- Umbral de Mahalanobis: 14.4494.

Los resultados nominales rechazan la normalidad multivariada.

La transformacion logaritmica del crecimiento de viviendas
redujo su asimetria individual de 5.29994 a 0.25111.

Se conservo el volumen original de viviendas porque su
transformacion logaritmica empeoraba la asimetria individual.

Los atipicos potenciales se conservaron debido a que una
distancia elevada no demuestra un error de captura.

El umbral chi-cuadrada se utiliza como referencia exploratoria,
dada la falta de normalidad y la dependencia temporal.

![Q-Q multivariado](../../../resultados/estadistica_e3/03_qq_mahalanobis.png)

## 6. Analisis de componentes principales

Se estandarizaron las seis variables mediante StandardScaler.

El PCA se utilizo como herramienta descriptiva de reduccion
de dimensiones.

| Componente | Varianza explicada | Acumulada |
|---|---:|---:|
| PC1 | 46.4286% | 46.4286% |
| PC2 | 23.5531% | 69.9818% |
| PC3 | 13.9548% | 83.9365% |
| PC4 | 6.8191% | 90.7556% |
| PC5 | 5.9190% | 96.6747% |
| PC6 | 3.3253% | 100% |

Los primeros dos componentes representan el 69.98%
de la variabilidad total.

Para superar el 80% se requieren tres componentes.

Se conservan los dos primeros para la representacion
factorial bidimensional solicitada.

![Scree plot](../../../resultados/estadistica_e3/01_scree_plot.png)

### 6.1. Cargas de los componentes

| Variable | PC1 | PC2 |
|---|---:|---:|
| Viviendas | -0.7163 | 0.4702 |
| Indice SHF | 0.7507 | 0.5255 |
| Variacion anual del indice | 0.6891 | 0.5422 |
| Crecimiento logaritmico de viviendas | -0.3578 | 0.7659 |
| Proporcion media | 0.7557 | -0.1866 |
| Concentracion HHI | 0.7316 | -0.0222 |

### 6.2. Interpretacion de PC1

Nombre: Nivel de precios y concentracion habitacional
frente al volumen de registros.

Representa un contraste entre periodos asociados con
mayores indices de precios, concentracion y participacion
del segmento medio, frente a periodos con mayor volumen
de registros habitacionales.

### 6.3. Interpretacion de PC2

Nombre: Dinamismo del mercado habitacional.

Se relaciona principalmente con el crecimiento de los
registros de vivienda, acompanado por el crecimiento
del indice de precios y el volumen habitacional.

Los nombres son interpretaciones descriptivas de las cargas,
no indicadores oficiales ni medidas directas de rentabilidad.

![Cargas factoriales](../../../resultados/estadistica_e3/06_cargas_componentes.png)

### 6.4. Mapa factorial

| Municipio | PC1 promedio | PC2 promedio |
|---|---:|---:|
| Manzanillo | 0.5005 | -0.2313 |
| Villa de Alvarez | -0.4924 | 0.2275 |

Manzanillo presenta una posicion promedio orientada hacia
el componente de precios y concentracion habitacional.

Villa de Alvarez presenta una posicion promedio orientada
hacia el componente de dinamismo habitacional.

Estas posiciones son relativas al conjunto analizado.

![Mapa factorial](../../../resultados/estadistica_e3/04_mapa_factorial.png)

![Biplot](../../../resultados/estadistica_e3/05_biplot.png)

## 7. MANOVA

Se utilizo MANOVA para comparar conjuntamente las seis
variables entre los dos municipios.

Se prefirio MANOVA frente a seis ANOVA independientes
porque las variables presentan correlaciones y el objetivo
es evaluar el perfil multivariado conjunto.

Hipotesis nula: igualdad de los vectores de medias.

Hipotesis alternativa: diferencia entre los vectores de medias.

Nivel de significancia nominal: 0.05.

| Estadistico | Resultado |
|---|---:|
| Lambda de Wilks | 0.708145 |
| Traza de Pillai | 0.291855 |
| F | 7.968026 |
| Grados de libertad numerador | 6 |
| Grados de libertad denominador | 116 |
| Valor p nominal | 3.319478e-07 |

El resultado nominal es incompatible con la hipotesis nula
bajo los supuestos del MANOVA clasico.

Sin embargo, se identificaron incumplimientos de normalidad
multivariada e independencia temporal.

Por tanto, el resultado se interpreta como exploratorio,
no como una demostracion inferencial definitiva.

Las matrices de covarianza de ambos grupos tienen rango 6.
Esto acredita rango completo, pero no igualdad de covarianzas.
La homogeneidad de covarianzas no fue verificada formalmente.

## 8. Diferencias descriptivas entre municipios

| Variable | Manzanillo | Villa de Alvarez |
|---|---:|---:|
| Viviendas promedio | 195.9016 | 293.6613 |
| Indice SHF promedio | 120.9954 | 121.8355 |
| Variacion anual del indice (%) | 7.2047 | 7.0823 |
| Crecimiento logaritmico de viviendas | -0.1642 | -0.0082 |
| Proporcion media | 0.3724 | 0.1289 |
| Concentracion HHI | 0.5554 | 0.4345 |

Las mayores diferencias estandarizadas se observaron en:

- Proporcion media: d = 1.0362.
- Concentracion HHI: d = 0.7134.
- Viviendas registradas: d = -0.5767.

Los valores d corresponden a diferencias descriptivas
estandarizadas entre Manzanillo y Villa de Alvarez.

## 9. Utilidad para el cliente

Los agentes y desarrolladores inmobiliarios pueden utilizar
estos resultados para explorar diferencias en la composicion
habitacional y la actividad de registro de ambos municipios.

Villa de Alvarez presenta mayor volumen trimestral promedio
de registros y menor concentracion habitacional.

Manzanillo presenta mayor participacion promedio del
segmento medio.

Los indices SHF promedio y sus tasas de crecimiento
presentan diferencias descriptivas pequenas.

La principal oportunidad del observatorio consiste en
proporcionar perfiles municipales comparables y trazables.

Los resultados no constituyen recomendaciones de inversion
ni estimaciones directas de demanda, rentabilidad o renta.

## 10. Limitaciones

- Solo dos municipios cuentan con cobertura municipal
  comparable en ambas fuentes.
- Las observaciones trimestrales presentan dependencia temporal.
- El indice SHF tiene autocorrelacion de primer orden de
  aproximadamente 0.9998 en ambos municipios.
- La normalidad multivariada no se cumple.
- Los valores p de MANOVA son nominales y exploratorios.
- El PCA puede reflejar tendencias temporales.
- Los dos primeros componentes no representan el 100%
  de la variabilidad.
- Los registros de vivienda no equivalen a ventas realizadas.
- El indice SHF no representa precios absolutos en pesos.
- No se dispone de datos suficientes sobre rentas estudiantiles.
- No se establecen relaciones causales.

## 11. Reproducibilidad

Ejecutar desde la raiz del repositorio:

1. python -m pipeline.ejecutar
2. python -m pipeline.estadistica_e3
3. python -m pipeline.diagnostico_estadistico_e3
4. python -m pipeline.pca_e3
5. python -m pipeline.manova_e3

La matriz estadistica requiere la captura fija SNIIV
del 27 de noviembre de 2026, verificada mediante SHA256.

El pipeline operativo selecciona la captura mas reciente.
Por ello, esta secuencia requiere preparar previamente
las fuentes correspondientes a la version E3.

## 12. Evidencias

- [Matriz multivariada](../../../resultados/estadistica_e3/matriz_multivariada.csv)
- [Observaciones excluidas](../../../resultados/estadistica_e3/observaciones_excluidas.csv)
- [Diagnostico de normalidad](../../../resultados/estadistica_e3/diagnostico_normalidad.json)
- [Dependencia temporal](../../../resultados/estadistica_e3/dependencia_temporal.csv)
- [Varianza PCA](../../../resultados/estadistica_e3/pca_varianza.csv)
- [Cargas PCA](../../../resultados/estadistica_e3/pca_cargas.csv)
- [Puntuaciones PCA](../../../resultados/estadistica_e3/pca_puntuaciones.csv)
- [Resumen PCA](../../../resultados/estadistica_e3/resumen_pca.json)
- [Resultados MANOVA](../../../resultados/estadistica_e3/manova_resultados.csv)
- [Diferencias MANOVA](../../../resultados/estadistica_e3/manova_diferencias.csv)
- [Resumen MANOVA](../../../resultados/estadistica_e3/resumen_manova.json)

## Precisiones metodologicas E3

El analisis multivariado utiliza una referencia
Plata fija y versionada, correspondiente a la
captura SNIIV del 27 de noviembre de 2026.

Las proporciones por segmento y el indice HHI
describen la composicion de los registros
observados, no la totalidad del mercado.

Los segmentos sin registros se representan
con cero dentro de la tabla de agregacion.
Esto no demuestra que no exista actividad
habitacional en dichos segmentos.

Las comparaciones y variaciones anuales
tambien estan condicionadas por la cobertura
temporal disponible.


## Interpretacion complementaria de los seis componentes

Complemento de cumplimiento de la rubrica E3.

Los nombres de negocio se asignan a los seis componentes
a partir de las cargas factoriales observadas.
No se modifica el PCA ni se recalculan sus resultados.

| Componente | Nombre de negocio | Varianza explicada | Acumulada |
|---|---|---:|---:|
| PC1 | Nivel de precios y concentracion habitacional frente al volumen de registros | 46.4286% | 46.4286% |
| PC2 | Dinamismo del mercado habitacional | 23.5531% | 69.9818% |
| PC3 | Concentracion y crecimiento habitacional frente al aumento anual de precios | 13.9548% | 83.9365% |
| PC4 | Concentracion habitacional frente a participacion del segmento medio | 6.8191% | 90.7556% |
| PC5 | Volumen de registros frente al crecimiento habitacional | 5.9190% | 96.6747% |
| PC6 | Nivel de precios frente a su crecimiento anual | 3.3253% | 100.0000% |

### PC1: Nivel de precios y concentracion habitacional frente al volumen de registros

Contrasta los niveles de precios, la participacion del segmento medio y la concentracion habitacional con el volumen de registros. Permite distinguir perfiles municipales de composicion y escala.

Cargas factoriales ordenadas por magnitud absoluta:

- `proporcion_media`: +0.7557.
- `indice_shf`: +0.7507.
- `concentracion_hhi`: +0.7316.
- `viviendas`: -0.7163.
- `variacion_anual_indice`: +0.6891.
- `log_variacion_viviendas`: -0.3578.

### PC2: Dinamismo del mercado habitacional

Representa el dinamismo de los registros y de los precios. Permite identificar periodos con mayor actividad relativa en las variables analizadas.

Cargas factoriales ordenadas por magnitud absoluta:

- `log_variacion_viviendas`: +0.7659.
- `variacion_anual_indice`: +0.5422.
- `indice_shf`: +0.5255.
- `viviendas`: +0.4702.
- `proporcion_media`: -0.1866.
- `concentracion_hhi`: -0.0222.

### PC3: Concentracion y crecimiento habitacional frente al aumento anual de precios

Relaciona positivamente la concentracion HHI, la participacion del segmento medio y el crecimiento de registros, en contraste con la variacion anual del indice SHF. Permite explorar perfiles de crecimiento y composicion distintos del encarecimiento anual.

Cargas factoriales ordenadas por magnitud absoluta:

- `concentracion_hhi`: +0.5304.
- `proporcion_media`: +0.4230.
- `log_variacion_viviendas`: +0.3894.
- `variacion_anual_indice`: -0.3617.
- `viviendas`: +0.2182.
- `indice_shf`: -0.2169.

### PC4: Concentracion habitacional frente a participacion del segmento medio

Contrasta la concentracion habitacional con la participacion del segmento medio y el crecimiento de registros. Una puntuacion elevada no implica necesariamente mayor participacion del segmento medio.

Cargas factoriales ordenadas por magnitud absoluta:

- `concentracion_hhi`: +0.4062.
- `proporcion_media`: -0.3783.
- `log_variacion_viviendas`: -0.2339.
- `viviendas`: +0.1917.
- `indice_shf`: +0.0907.
- `variacion_anual_indice`: -0.0374.

### PC5: Volumen de registros frente al crecimiento habitacional

Contrasta el volumen de registros con su crecimiento anual transformado. Permite distinguir periodos con un volumen relativamente alto, pero menor crecimiento relativo.

Cargas factoriales ordenadas por magnitud absoluta:

- `viviendas`: +0.4250.
- `log_variacion_viviendas`: -0.2797.
- `proporcion_media`: +0.2653.
- `variacion_anual_indice`: +0.1251.
- `concentracion_hhi`: -0.1005.
- `indice_shf`: -0.0116.

### PC6: Nivel de precios frente a su crecimiento anual

Contrasta el nivel del indice SHF con su variacion anual. Permite explorar diferencias entre el nivel acumulado de precios y su ritmo de crecimiento reciente.

Cargas factoriales ordenadas por magnitud absoluta:

- `indice_shf`: +0.3238.
- `variacion_anual_indice`: -0.2887.
- `concentracion_hhi`: -0.0892.
- `proporcion_media`: +0.0418.
- `viviendas`: +0.0284.
- `log_variacion_viviendas`: -0.0276.

### Alcance de la interpretacion

Las cargas expresan asociaciones entre las variables y los
componentes; no demuestran relaciones causales.
El signo de un componente principal puede invertirse sin
alterar su significado estadistico.

PC1 y PC2 explican conjuntamente el 69.9818% de la varianza
y son los utilizados en el mapa factorial del tablero.
PC3 eleva la varianza acumulada al 83.9365%.
PC3 a PC6 complementan la interpretacion, pero no forman
parte de la proyeccion bidimensional publicada.

Los componentes de menor varianza deben interpretarse
con cautela. Sus nombres son descriptivos y no constituyen
indicadores oficiales ni recomendaciones de inversion.

### Interpretacion del biplot

Las flechas representan las cargas de las variables en
los dos primeros componentes. Las orientaciones similares
sugieren asociaciones positivas en esta proyeccion;
las orientaciones opuestas sugieren contrastes.

La proyeccion muestra que el indice SHF y su variacion anual
presentan orientaciones similares. El segmento medio y el
HHI se relacionan principalmente con PC1, mientras que el
crecimiento de registros presenta una carga positiva
destacada en PC2.

Estas relaciones deben contrastarse con la matriz de
correlaciones, porque la proyeccion conserva aproximadamente
el 70% de la variabilidad y no toda la informacion original.

### Evidencias

- [Cargas factoriales](../../../resultados/estadistica_e3/pca_cargas.csv)
- [Varianza explicada](../../../resultados/estadistica_e3/pca_varianza.csv)
- [Biplot](../../../resultados/estadistica_e3/05_biplot.png)
- [Scree plot](../../../resultados/estadistica_e3/01_scree_plot.png)
