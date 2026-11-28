"""Construccion de la matriz multivariada E3."""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SALIDA = ROOT / "resultados/estadistica_e3"

VARIABLES = [
    "viviendas",
    "indice_shf",
    "variacion_anual_indice",
    "variacion_anual_viviendas",
    "proporcion_media",
    "concentracion_hhi",
]


def principal():
    SALIDA.mkdir(parents=True, exist_ok=True)

    sniiv = pd.read_parquet(
        ROOT / "resultados/rendimiento_e3/referencia_plata/sniiv.parquet"
    )

    comparacion = pd.read_parquet(
        ROOT / "data/publicacion/e3/comparacion_municipal.parquet"
    )

    assert len(sniiv) == 2140
    assert len(comparacion) == 131

    assert sniiv["sha256_bronce"].nunique() == 1

    assert sniiv["sha256_bronce"].iloc[0] == (
        "d147db5df6ae7ac835532b84d45041a315a21e50e897ba78e434b8b7cd5a4273"
    )

    sniiv = sniiv.rename(columns={"a\u00f1o": "anio"})

    comparacion = comparacion.rename(
        columns={"a\u00f1o": "anio"}
    )

    claves = ["municipio", "anio", "trimestre"]

    municipios = comparacion["municipio"].unique()

    sniiv = sniiv.loc[
        sniiv["municipio"].isin(municipios)
    ].copy()

    segmentos = sniiv.pivot_table(
        index=claves,
        columns="segmento",
        values="viviendas",
        aggfunc="sum",
        fill_value=0,
    )

    totales = segmentos.sum(axis=1)

    proporciones = segmentos.div(
        totales.replace(0, np.nan),
        axis=0,
    )

    composicion = pd.DataFrame({
        "viviendas_segmentos": totales,
        "proporcion_media": proporciones["Media"],
        "concentracion_hhi": (
            proporciones.pow(2).sum(axis=1, min_count=1)
        ),
    }).reset_index()

    matriz = comparacion[
        claves + ["viviendas", "indice_shf"]
    ].merge(
        composicion,
        on=claves,
        how="left",
        validate="one_to_one",
    )

    assert matriz["viviendas"].eq(
        matriz["viviendas_segmentos"]
    ).all()

    matriz = matriz.drop(columns="viviendas_segmentos")

    anterior = matriz[
        claves + ["viviendas", "indice_shf"]
    ].copy()

    anterior["anio"] += 1

    anterior = anterior.rename(columns={
        "viviendas": "viviendas_anterior",
        "indice_shf": "indice_anterior",
    })

    matriz = matriz.merge(
        anterior,
        on=claves,
        how="left",
        validate="one_to_one",
    )

    matriz["variacion_anual_indice"] = (
        matriz["indice_shf"]
        / matriz["indice_anterior"].replace(0, np.nan)
        - 1
    ) * 100

    matriz["variacion_anual_viviendas"] = (
        matriz["viviendas"]
        / matriz["viviendas_anterior"].replace(0, np.nan)
        - 1
    ) * 100

    matriz = matriz.replace(
        [np.inf, -np.inf], np.nan
    )

    matriz["periodo"] = (
        matriz["anio"].astype(str)
        + "-T"
        + matriz["trimestre"].astype(str)
    )

    faltantes = matriz[VARIABLES].isna().any(axis=1)

    excluidos = matriz.loc[faltantes].copy()

    excluidos["motivo"] = excluidos[VARIABLES].apply(
        lambda fila: "; ".join(
            fila.index[fila.isna()].tolist()
        ),
        axis=1,
    )

    matriz = matriz.loc[
        ~faltantes,
        claves + ["periodo"] + VARIABLES,
    ].copy()

    matriz = matriz.sort_values(
        claves
    ).reset_index(drop=True)

    assert not matriz.duplicated(claves).any()
    assert not matriz[VARIABLES].isna().any().any()

    matriz.to_csv(
        SALIDA / "matriz_multivariada.csv",
        index=False,
        encoding="utf-8-sig",
    )

    matriz.to_parquet(
        SALIDA / "matriz_multivariada.parquet",
        index=False,
    )

    excluidos.to_csv(
        SALIDA / "observaciones_excluidas.csv",
        index=False,
        encoding="utf-8-sig",
    )

    print("=== MATRIZ MULTIVARIADA ===")
    print("Observaciones iniciales:", len(comparacion))
    print("Observaciones excluidas:", len(excluidos))
    print("Observaciones finales:", len(matriz))
    print("Variables numericas:", len(VARIABLES))

    print("\n=== OBSERVACIONES POR MUNICIPIO ===")
    print(matriz["municipio"].value_counts().to_string())

    print("\n=== PERIODOS POR MUNICIPIO ===")
    print(
        matriz.groupby("municipio")["periodo"]
        .agg(["min", "max"])
        .to_string()
    )

    print("\n=== ESTADISTICA DESCRIPTIVA ===")
    print(
        matriz[VARIABLES]
        .describe()
        .round(4)
        .to_string()
    )

    print("\n=== VARIANZAS ===")
    print(matriz[VARIABLES].var().to_string())

    print("\n=== PRIMERAS OBSERVACIONES ===")
    print(matriz.head(10).to_string(index=False))

    print("\n=== CORRELACIONES PRELIMINARES ===")
    print(
        matriz[VARIABLES]
        .corr()
        .round(4)
        .to_string()
    )

    print("\nMATRIZ MULTIVARIADA GENERADA.")


if __name__ == "__main__":
    principal()
