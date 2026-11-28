# Dataset abierto — Observatorio inmobiliario de Colima

**Versión:** 1.0.0-e3

**Proyecto:** TRUSTED DATA LAB

**Región:** Colima, México.

## Descripción

Colección de datos curados sobre registros de vivienda y evolución
del índice de precios de la vivienda en Colima.

El paquete integra información institucional mediante un pipeline
reproducible con validación, limpieza, agregación y trazabilidad.

## Archivos disponibles

| Dataset | Filas | Columnas | Cobertura |
|---|---:|---:|---|
| registros_trimestrales | 383 | 10 | 2010-T1 a 2026-T3 |
| indice_shf_colima | 258 | 15 | 2005-T1 a 2026-T2 |
| comparacion_municipal | 131 | 16 | 2010-T1 a 2026-T2 |

Cada dataset se distribuye en dos formatos:

- CSV UTF-8 con BOM.
- Parquet para procesamiento analítico.

Los tres conjuntos contienen 772 observaciones tabulares.
No representan 772 viviendas individuales.

## Documentación

- [Diccionario de datos](diccionario_datos.csv)
- [Metadatos técnicos](metadatos.json)
- [Licencia y atribución](LICENSE.md)
- [Datasheet](../../../docs/E3/datasheet.md)
- [Optimización del pipeline](../../../docs/E3/optimizacion.md)

## Ejemplo de utilización

Desde la raíz del repositorio, mediante Python:

    import pandas as pd
    df = pd.read_parquet("data/publicacion/e3/comparacion_municipal.parquet")
    print(df.head())

## Calidad

- Cero registros completamente duplicados.
- Cero claves dimensionales duplicadas.
- Cero nulos inesperados.
- Completitud de campos aplicables: 100%.
- Conservación de nulos estructurales de SHF.
- Conservación de identificadores y hashes de procedencia.

## Limitaciones

El índice SHF no representa precios monetarios ni rentas.

Los registros SNIIV no equivalen a toda la oferta inmobiliaria.

El tercer trimestre de 2026 de SNIIV es parcial:
la cobertura mensual disponible termina en agosto.

La comparación municipal únicamente incluye Manzanillo
y Villa de Álvarez.

La ausencia de registros no implica ausencia de actividad.

## Licencia

Consultar LICENSE.md para conocer las condiciones de reutilización
de las fuentes institucionales y las aportaciones originales.
