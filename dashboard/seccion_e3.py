"""Modulo interactivo de analisis multivariado E3."""

import json
from pathlib import Path

import altair as alt
import folium
import pandas as pd
import streamlit as st
from streamlit_folium import st_folium

ROOT = Path(__file__).resolve().parents[1]
RESULTADOS = ROOT / "resultados/estadistica_e3"
PUBLICACION = ROOT / "data/publicacion/e3"

NOMBRE_PC1 = "Precios y concentracion habitacional"
NOMBRE_PC2 = "Dinamismo del mercado habitacional"


def normalizar(nombre):
    return str(nombre).strip().casefold()


def mostrar_e3():
    st.divider()
    st.header("Analisis multivariado del mercado inmobiliario - E3")

    st.caption(
        "Version historica fija E3 | SNIIV y SHF | "
        "2011-T1 a 2026-T2"
    )

    requeridos = [
        "pca_puntuaciones.parquet",
        "matriz_transformada.parquet",
        "resumen_pca.json",
        "resumen_manova.json",
        "pca_varianza.csv",
        "manova_diferencias.csv",
    ]

    faltantes = [
        nombre for nombre in requeridos
        if not (RESULTADOS / nombre).exists()
    ]

    if faltantes:
        st.warning(
            "Faltan resultados E3: " + ", ".join(faltantes)
        )
        return

    scores = pd.read_parquet(
        RESULTADOS / "pca_puntuaciones.parquet"
    )

    matriz = pd.read_parquet(
        RESULTADOS / "matriz_transformada.parquet"
    )

    pca = json.loads(
        (RESULTADOS / "resumen_pca.json").read_text(
            encoding="utf-8"
        )
    )

    manova = json.loads(
        (RESULTADOS / "resumen_manova.json").read_text(
            encoding="utf-8"
        )
    )

    datos = scores.merge(
        matriz,
        on=["municipio", "anio", "trimestre", "periodo"],
        validate="one_to_one",
    )

    columnas = st.columns(4)

    columnas[0].metric("Observaciones", len(datos))
    columnas[1].metric("Variables", len(pca["variables"]))
    columnas[2].metric("Municipios", datos["municipio"].nunique())
    columnas[3].metric(
        "Varianza PC1 + PC2",
        f'{pca["varianza_pc1_pc2_pct"]:.2f}%',
    )

    st.subheader("Filtros del analisis")

    filtros = st.columns(3)

    municipios = sorted(datos["municipio"].unique())

    seleccionados = filtros[0].multiselect(
        "Municipios",
        municipios,
        default=municipios,
        key="e3_municipios",
    )

    anios = filtros[1].slider(
        "Periodo de analisis",
        min_value=int(datos["anio"].min()),
        max_value=int(datos["anio"].max()),
        value=(
            int(datos["anio"].min()),
            int(datos["anio"].max()),
        ),
        key="e3_anios",
    )

    trimestres = filtros[2].multiselect(
        "Trimestres",
        [1, 2, 3, 4],
        default=[1, 2, 3, 4],
        key="e3_trimestres",
    )

    filtrado = datos.loc[
        datos["municipio"].isin(seleccionados)
        & datos["anio"].between(*anios)
        & datos["trimestre"].isin(trimestres)
    ].copy()

    st.caption(
        f"Observaciones seleccionadas: {len(filtrado)}. "
        "Los componentes fueron ajustados con la muestra "
        "completa; los filtros no recalculan el PCA."
    )

    if filtrado.empty:
        st.warning("No hay observaciones para estos filtros.")
        return

    pestanas = st.tabs([
        "Mapa geografico",
        "Mapa factorial",
        "Graficas estadisticas",
        "MANOVA",
        "Descargas",
    ])

    with pestanas[0]:
        mostrar_mapa(filtrado)

    with pestanas[1]:
        mostrar_factorial(filtrado)

    with pestanas[2]:
        mostrar_graficas()

    with pestanas[3]:
        mostrar_manova(manova)

    with pestanas[4]:
        mostrar_descargas()

    st.info(
        "Los resultados son exploratorios. No representan "
        "precios absolutos, rentas, ventas realizadas "
        "ni recomendaciones de inversion."
    )


def mostrar_mapa(datos):
    st.subheader("Distribucion geografica de componentes")

    componente = st.radio(
        "Componente representado",
        ["PC1", "PC2"],
        horizontal=True,
        key="e3_componente",
    )

    st.caption(
        NOMBRE_PC1 if componente == "PC1"
        else NOMBRE_PC2
    )

    resumen = datos.groupby("municipio").agg(
        PC1=("PC1", "mean"),
        PC2=("PC2", "mean"),
        viviendas=("viviendas", "mean"),
        indice_shf=("indice_shf", "mean"),
        observaciones=("periodo", "count"),
    ).reset_index()

    geo_path = ROOT / "data/oro/municipios_colima.geojson"

    if not geo_path.exists():
        st.warning("No se encontraron las geometrias INEGI.")
        return

    geo = json.loads(
        geo_path.read_text(encoding="utf-8")
    )

    lookup = {
        normalizar(fila["municipio"]): fila
        for _, fila in resumen.iterrows()
    }

    for feature in geo["features"]:
        propiedades = feature["properties"]

        nombre = normalizar(
            propiedades.get("municipio_inegi", "")
        )

        fila = lookup.get(nombre)

        if fila is None:
            propiedades["valor_e3"] = None
            propiedades["pc1_e3"] = "Sin datos"
            propiedades["pc2_e3"] = "Sin datos"
            propiedades["observaciones_e3"] = 0
        else:
            propiedades["valor_e3"] = float(
                fila[componente]
            )

            propiedades["pc1_e3"] = f'{fila["PC1"]:.4f}'
            propiedades["pc2_e3"] = f'{fila["PC2"]:.4f}'

            propiedades["observaciones_e3"] = int(
                fila["observaciones"]
            )

    def estilo(feature):
        valor = feature["properties"]["valor_e3"]

        if valor is None:
            color = "#b0b8c1"
        elif valor > 0:
            color = "#2563eb"
        elif valor < 0:
            color = "#e58b37"
        else:
            color = "#f5f5f5"

        return {
            "fillColor": color,
            "color": "#334155",
            "weight": 1.5,
            "fillOpacity": 0.65,
        }

    mapa = folium.Map(
        location=[19.15, -103.9],
        zoom_start=9,
        tiles="OpenStreetMap",
    )

    folium.TileLayer(
        tiles=(
            "https://server.arcgisonline.com/ArcGIS/rest/"
            "services/World_Imagery/MapServer/tile/{z}/{y}/{x}"
        ),
        attr="Esri, Maxar, Earthstar Geographics",
        name="Vista satelital",
        overlay=False,
    ).add_to(mapa)

    folium.GeoJson(
        geo,
        name="Componentes principales E3",
        style_function=estilo,
        tooltip=folium.GeoJsonTooltip(
            fields=[
                "municipio_inegi",
                "pc1_e3",
                "pc2_e3",
                "observaciones_e3",
            ],
            aliases=[
                "Municipio:",
                "PC1 promedio:",
                "PC2 promedio:",
                "Observaciones:",
            ],
            sticky=True,
        ),
        popup=folium.GeoJsonPopup(
            fields=[
                "municipio_inegi",
                "pc1_e3",
                "pc2_e3",
                "observaciones_e3",
            ],
            aliases=[
                "Municipio:",
                "PC1 promedio:",
                "PC2 promedio:",
                "Observaciones:",
            ],
        ),
    ).add_to(mapa)

    folium.LayerControl().add_to(mapa)

    st_folium(
        mapa,
        height=550,
        width=None,
        key="mapa_geografico_e3",
        returned_objects=[],
    )

    st.markdown(
        "Azul: puntuacion positiva. "
        "Naranja: puntuacion negativa. "
        "Blanco: cero. Gris: sin datos seleccionados."
    )

    st.caption(
        "Una puntuacion positiva no significa necesariamente "
        "un mercado mejor. Los colores representan el signo "
        "del componente, no niveles de riesgo o rentabilidad."
    )

    st.dataframe(
        resumen.round(4),
        hide_index=True,
        width="stretch",
    )


def mostrar_factorial(datos):
    st.subheader("Mapa factorial interactivo")

    grafico = alt.Chart(datos).mark_circle(
        size=85,
        opacity=0.75,
    ).encode(
        x=alt.X("PC1:Q", title=NOMBRE_PC1),
        y=alt.Y("PC2:Q", title=NOMBRE_PC2),
        color=alt.Color("municipio:N", title="Municipio"),
        tooltip=[
            "municipio:N",
            "periodo:N",
            alt.Tooltip("PC1:Q", format=".4f"),
            alt.Tooltip("PC2:Q", format=".4f"),
            "viviendas:Q",
            alt.Tooltip("indice_shf:Q", format=".2f"),
            alt.Tooltip("proporcion_media:Q", format=".2%"),
        ],
    ).properties(
        height=480,
    ).interactive()

    st.altair_chart(
        grafico,
        use_container_width=True,
    )

    st.caption(
        "Cada punto representa un municipio en un trimestre. "
        "Puedes acercar, desplazar y consultar sus indicadores."
    )

    st.dataframe(
        datos[
            ["municipio", "periodo", "PC1", "PC2",
             "viviendas", "indice_shf"]
        ].round(4),
        hide_index=True,
        width="stretch",
    )


def mostrar_graficas():
    st.subheader("Evidencias estadisticas de la muestra completa")

    st.caption(
        "Estas graficas corresponden al modelo E3 completo. "
        "No cambian con los filtros superiores."
    )

    varianza = pd.read_csv(
        RESULTADOS / "pca_varianza.csv"
    )

    grafico = alt.Chart(varianza).mark_bar().encode(
        x="componente:N",
        y=alt.Y(
            "varianza_explicada_pct:Q",
            title="Varianza explicada (%)",
        ),
        tooltip=[
            "componente",
            "varianza_explicada_pct",
            "varianza_acumulada_pct",
        ],
    )

    st.altair_chart(
        grafico,
        use_container_width=True,
    )

    imagenes = {
        "Scree plot": "01_scree_plot.png",
        "Correlacion": "02_correlacion.png",
        "Normalidad multivariada": "03_qq_mahalanobis.png",
        "Mapa factorial": "04_mapa_factorial.png",
        "Biplot": "05_biplot.png",
        "Cargas factoriales": "06_cargas_componentes.png",
    }

    opcion = st.selectbox(
        "Visualizacion",
        list(imagenes),
        key="e3_grafica",
    )

    ruta = RESULTADOS / imagenes[opcion]

    if ruta.exists():
        st.image(str(ruta))
    else:
        st.warning("No se encontro la imagen.")


def mostrar_manova(manova):
    st.subheader("Comparacion multivariada municipal")

    st.caption(
        "Resultados de la muestra completa de 123 observaciones."
    )

    columnas = st.columns(3)

    columnas[0].metric(
        "Lambda de Wilks",
        f'{manova["wilks"]["valor"]:.4f}',
    )

    columnas[1].metric(
        "Traza de Pillai",
        f'{manova["pillai"]["valor"]:.4f}',
    )

    columnas[2].metric(
        "Valor p nominal",
        f'{manova["pillai"]["p"]:.3e}',
    )

    diferencias = pd.read_csv(
        RESULTADOS / "manova_diferencias.csv"
    )

    st.dataframe(
        diferencias.round(4),
        hide_index=True,
        width="stretch",
    )

    grafico = alt.Chart(diferencias).mark_bar().encode(
        y=alt.Y("variable:N", title="Variable"),
        x=alt.X(
            "d_cohen_descriptivo:Q",
            title="Diferencia estandarizada",
        ),
        color=alt.condition(
            alt.datum.d_cohen_descriptivo > 0,
            alt.value("#2563eb"),
            alt.value("#e58b37"),
        ),
        tooltip=[
            "variable",
            "media_a",
            "media_b",
            "d_cohen_descriptivo",
        ],
    )

    st.altair_chart(
        grafico,
        use_container_width=True,
    )

    st.warning(
        "MANOVA exploratorio: no se cumplen plenamente "
        "los supuestos de normalidad e independencia. "
        "Los valores p nominales no son concluyentes."
    )

    st.markdown(
        "**Hallazgo comercial:** las principales diferencias "
        "descriptivas se encuentran en la composicion "
        "habitacional y el volumen de registros, no en "
        "el indice SHF promedio."
    )


def mostrar_descargas():
    st.subheader("Dataset abierto - Version E3")

    st.caption(
        "CC BY 4.0 para las aportaciones originales. "
        "Las fuentes institucionales conservan sus condiciones."
    )

    archivos = [
        "registros_trimestrales.csv",
        "indice_shf_colima.csv",
        "comparacion_municipal.csv",
        "diccionario_datos.csv",
        "LICENSE.md",
    ]

    for nombre in archivos:
        ruta = PUBLICACION / nombre

        if ruta.exists():
            st.download_button(
                label=f"Descargar {nombre}",
                data=ruta.read_bytes(),
                file_name=nombre,
                mime=(
                    "text/csv" if nombre.endswith(".csv")
                    else "text/plain"
                ),
                key=f"e3_descarga_{nombre}",
            )

    ficha = ROOT / "docs/E3/datasheet.md"

    if ficha.exists():
        st.download_button(
            "Descargar ficha tecnica del dataset",
            data=ficha.read_bytes(),
            file_name="datasheet.md",
            mime="text/plain",
            key="e3_datasheet",
        )
