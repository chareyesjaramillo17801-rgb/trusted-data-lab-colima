"""MANOVA exploratorio del mercado inmobiliario E3."""

import json
from pathlib import Path

import numpy as np
import pandas as pd
from statsmodels.multivariate.manova import MANOVA

from pipeline.diagnostico_estadistico_e3 import mardia
from pipeline.pca_e3 import VARIABLES

ROOT = Path(__file__).resolve().parents[1]
SALIDA = ROOT / "resultados/estadistica_e3"


def principal():
    df = pd.read_parquet(
        SALIDA / "matriz_transformada.parquet"
    )

    assert len(df) == 123
    assert df["municipio"].nunique() == 2
    assert not df[VARIABLES].isna().any().any()

    formula = (
        " + ".join(VARIABLES)
        + " ~ C(municipio)"
    )

    modelo = MANOVA.from_formula(
        formula,
        data=df,
    )

    resultado = modelo.mv_test()

    print("=== MANOVA EXPLORATORIO ===")
    print(resultado)

    tabla = resultado.results[
        "C(municipio)"
    ]["stat"].copy()

    tabla.to_csv(
        SALIDA / "manova_resultados.csv",
        encoding="utf-8-sig",
    )

    descriptivos = df.groupby("municipio")[
        VARIABLES
    ].agg(["mean", "std", "median"])

    descriptivos.to_csv(
        SALIDA / "manova_descriptivos.csv",
        encoding="utf-8-sig",
    )

    diagnosticos = {}

    for municipio, grupo in df.groupby("municipio"):
        x = grupo[VARIABLES].to_numpy(dtype=float)

        normalidad, _ = mardia(x)

        cov = grupo[VARIABLES].cov()

        cov.to_csv(
            SALIDA / (
                "manova_covarianza_"
                + str(len(grupo))
                + ".csv"
            ),
            encoding="utf-8-sig",
        )

        diagnosticos[municipio] = {
            "observaciones": len(grupo),
            "normalidad": normalidad,
            "rango_covarianza": int(
                np.linalg.matrix_rank(cov)
            ),
        }

    # Diferencias estandarizadas de medias.
    # Se usan como indicadores descriptivos.

    grupos = list(df.groupby("municipio"))

    nombre_a, a = grupos[0]
    nombre_b, b = grupos[1]

    diferencias = []

    for variable in VARIABLES:
        var_combinada = (
            (len(a) - 1) * a[variable].var()
            + (len(b) - 1) * b[variable].var()
        ) / (len(a) + len(b) - 2)

        diferencia = (
            a[variable].mean()
            - b[variable].mean()
        )

        d = diferencia / np.sqrt(var_combinada)

        diferencias.append({
            "variable": variable,
            "grupo_a": nombre_a,
            "grupo_b": nombre_b,
            "media_a": a[variable].mean(),
            "media_b": b[variable].mean(),
            "diferencia_medias": diferencia,
            "d_cohen_descriptivo": d,
        })

    diferencias = pd.DataFrame(diferencias)

    diferencias.to_csv(
        SALIDA / "manova_diferencias.csv",
        index=False,
        encoding="utf-8-sig",
    )

    pillai = tabla.loc["Pillai's trace"]
    wilks = tabla.loc["Wilks' lambda"]

    resumen = {
        "observaciones": len(df),
        "variables": VARIABLES,
        "formula": formula,
        "alfa": 0.05,
        "pillai": {
            "valor": float(pillai["Value"]),
            "f": float(pillai["F Value"]),
            "p": float(pillai["Pr > F"]),
        },
        "wilks": {
            "valor": float(wilks["Value"]),
            "f": float(wilks["F Value"]),
            "p": float(wilks["Pr > F"]),
        },
        "diagnosticos_por_grupo": diagnosticos,
        "interpretacion": "Exploratoria",
        "limitaciones": [
            "Normalidad multivariada rechazada.",
            "Dependencia temporal entre trimestres.",
            "Observaciones repetidas por municipio.",
            "Valores p nominales, no concluyentes.",
            "No se establece causalidad.",
        ],
    }

    (SALIDA / "resumen_manova.json").write_text(
        json.dumps(
            resumen,
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    print("\n=== DIFERENCIAS ESTANDARIZADAS ===")

    print(
        diferencias.round(4)
        .to_string(index=False)
    )

    print("\n=== RESUMEN MANOVA ===")

    print(
        json.dumps(
            resumen,
            indent=2,
            ensure_ascii=False,
        )
    )

    print("\nMANOVA EXPLORATORIO COMPLETADO.")


if __name__ == "__main__":
    principal()
