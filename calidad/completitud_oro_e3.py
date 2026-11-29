"""Evaluacion integral de completitud de la capa Oro en E3."""

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path

import geopandas as gpd
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
ORO = ROOT / "data" / "oro"
SALIDA = ROOT / "resultados" / "calidad_e3"

PRODUCTOS = [
    "registros_trimestrales.parquet",
    "indice_shf_colima.parquet",
    "comparacion_municipal.parquet",
    "variables_analiticas_sniiv.parquet",
    "comparacion_modelos.csv",
    "pronosticos_exploratorios.csv",
    "diagnostico_ampliado.csv",
    "municipios_colima.geojson",
]

REPORTES = [
    "diagnostico_preprocesamiento.json",
    "diagnostico_series.json",
    "reporte_calidad.json",
]


def sha256(ruta):
    return hashlib.sha256(ruta.read_bytes()).hexdigest()


def porcentaje(numerador, denominador):
    return 100 * numerador / denominador if denominador else None


def leer(ruta):
    if ruta.suffix == ".parquet":
        return pd.read_parquet(ruta)

    if ruta.suffix == ".geojson":
        return gpd.read_file(ruta)

    return pd.read_csv(ruta)


def evaluar(nombre):
    ruta = ORO / nombre

    assert ruta.is_file(), nombre

    datos = leer(ruta)

    assert not datos.empty, nombre

    faltantes = datos.isna().copy()

    for columna in datos.columns:
        if pd.api.types.is_numeric_dtype(datos[columna]):
            faltantes[columna] |= datos[columna].isin(
                [float("inf"), float("-inf")]
            )

        if pd.api.types.is_string_dtype(datos[columna]):
            vacios = (
                datos[columna]
                .astype("string")
                .str.strip()
                .eq("")
                .fillna(False)
            )

            faltantes[columna] |= vacios

    estructurales = pd.DataFrame(
        False,
        index=datos.index,
        columns=datos.columns,
    )

    if nombre == "indice_shf_colima.parquet":
        nivel = (
            datos["nivel_geografico"]
            .astype("string")
            .str.lower()
            .str.strip()
        )

        estatal = nivel.isin(["estado", "estatal"])
        municipal = nivel.isin(["municipio", "municipal"])

        estructurales["Global"] = estatal | municipal
        estructurales["Municipio"] = estatal

    if nombre == "comparacion_modelos.csv":
        metricas = ["mae", "rmse", "mape"]

        exitosos = ~faltantes[metricas].any(axis=1)

        estructurales["error"] = exitosos

    if nombre == "pronosticos_exploratorios.csv":
        modelo = datos["modelo"].astype("string")
        metodo = datos["metodo_banda"].astype("string")

        arima = modelo.str.startswith("ARIMA").fillna(False)
        parametrico = metodo.str.contains(
            "ARIMA", regex=False
        ).fillna(False)

        intervalos_validos = ~faltantes[
            [
                "pronostico",
                "banda_inferior_aproximada",
                "banda_superior_aproximada",
            ]
        ].any(axis=1)

        estructurales["origenes_backtesting"] = (
            arima & parametrico & intervalos_validos
        )

    geometria = None

    if nombre.endswith(".geojson"):
        vacias = datos.geometry.is_empty
        invalidas = ~datos.geometry.is_valid

        faltantes["geometry"] |= vacias

        geometria = {
            "registros": len(datos),
            "geometrias_nulas": int(datos.geometry.isna().sum()),
            "geometrias_vacias": int(vacias.sum()),
            "geometrias_invalidas": int(invalidas.sum()),
            "crs": str(datos.crs),
        }

    celdas = int(datos.shape[0] * datos.shape[1])

    nulos = int(faltantes.sum().sum())

    excepciones = faltantes & estructurales

    excluidos = int(excepciones.sum().sum())

    aplicables = celdas - excluidos

    faltantes_aplicables = nulos - excluidos

    completas = celdas - nulos

    resumen = {
        "producto": nombre,
        "filas": len(datos),
        "columnas": len(datos.columns),
        "celdas_totales": celdas,
        "celdas_completas": completas,
        "faltantes_totales": nulos,
        "nulos_estructurales_justificados": excluidos,
        "celdas_aplicables": aplicables,
        "faltantes_aplicables": faltantes_aplicables,
        "completitud_bruta_pct": porcentaje(completas, celdas),
        "completitud_aplicable_pct": porcentaje(
            completas, aplicables
        ),
        "sha256": sha256(ruta),
    }

    detalle = []

    for columna in datos.columns:
        cantidad = int(faltantes[columna].sum())
        excepcion = int(excepciones[columna].sum())

        detalle.append({
            "producto": nombre,
            "campo": columna,
            "registros": len(datos),
            "faltantes": cantidad,
            "estructurales": excepcion,
            "faltantes_aplicables": cantidad - excepcion,
        })

    return resumen, detalle, geometria


def principal():
    resumen = []
    detalle = []
    geoespacial = None

    inventario = {
        p.name for p in ORO.iterdir()
        if p.is_file() and p.name != ".gitkeep"
    }

    esperados = set(PRODUCTOS + REPORTES)

    assert inventario == esperados, {
        "inesperados": sorted(inventario - esperados),
        "ausentes": sorted(esperados - inventario),
    }

    huellas_antes = {
        nombre: sha256(ORO / nombre)
        for nombre in esperados
    }

    for nombre in PRODUCTOS:
        producto, campos, geometria = evaluar(nombre)

        resumen.append(producto)
        detalle.extend(campos)

        if geometria is not None:
            geoespacial = geometria

    reportes = []

    for nombre in REPORTES:
        ruta = ORO / nombre

        contenido = json.loads(
            ruta.read_text(encoding="utf-8-sig")
        )

        reportes.append({
            "archivo": nombre,
            "json_valido": True,
            "contenido_no_vacio": bool(contenido),
            "sha256": sha256(ruta),
        })

    celdas = sum(r["celdas_totales"] for r in resumen)
    completas = sum(r["celdas_completas"] for r in resumen)
    aplicables = sum(r["celdas_aplicables"] for r in resumen)

    resultado = {
        "ejecutado_utc": datetime.now(UTC).isoformat(),
        "productos_evaluados": len(resumen),
        "reportes_auxiliares": reportes,
        "geoespacial": geoespacial,
        "filas_totales": sum(r["filas"] for r in resumen),
        "celdas_totales": celdas,
        "celdas_completas": completas,
        "celdas_aplicables": aplicables,
        "faltantes_totales": celdas - completas,
        "faltantes_aplicables": aplicables - completas,
        "completitud_bruta_pct": porcentaje(completas, celdas),
        "completitud_aplicable_pct": porcentaje(
            completas, aplicables
        ),
        "productos": resumen,
        "umbral_pct": 95,
        "productos_bajo_umbral_bruto": [
            r["producto"] for r in resumen
            if r["completitud_bruta_pct"] < 95
        ],
        "productos_bajo_umbral_aplicable": [
            r["producto"] for r in resumen
            if r["completitud_aplicable_pct"] < 95
        ],
        "limitaciones": [
            "Completitud de celdas existentes, no cobertura temporal.",
            "No equivale a una certificacion ISO/IEC 25012.",
            "Los reportes JSON auxiliares se verifican por separado.",
            "Backtesting no aplica a intervalos parametricos ARIMA.",
            "La completitud global puede ocultar productos deficientes.",
        ],
    }

    assert huellas_antes == {
        nombre: sha256(ORO / nombre)
        for nombre in esperados
    }

    resultado["archivos_oro_intactos"] = True

    SALIDA.mkdir(parents=True, exist_ok=True)

    pd.DataFrame(resumen).to_csv(
        SALIDA / "completitud_oro_e3.csv",
        index=False,
        encoding="utf-8-sig",
    )

    pd.DataFrame(detalle).to_csv(
        SALIDA / "completitud_campos_oro_e3.csv",
        index=False,
        encoding="utf-8-sig",
    )

    (SALIDA / "completitud_oro_e3.json").write_text(
        json.dumps(resultado, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print(json.dumps(resultado, indent=2, ensure_ascii=False))
    print("EVALUACION INTEGRAL DE ORO COMPLETADA")


if __name__ == "__main__":
    principal()
