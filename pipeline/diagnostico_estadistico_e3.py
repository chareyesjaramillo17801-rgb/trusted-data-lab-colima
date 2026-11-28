"""Diagnostico estadistico multivariado E3."""

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from pipeline.estadistica_e3 import VARIABLES

ROOT = Path(__file__).resolve().parents[1]
SALIDA = ROOT / "resultados/estadistica_e3"


def mardia(x):
    n, p = x.shape

    centrado = x - x.mean(axis=0)

    cov = centrado.T @ centrado / n

    if np.linalg.matrix_rank(cov) != p:
        raise ValueError("Matriz de covarianza singular")

    inversa = np.linalg.inv(cov)

    productos = centrado @ inversa @ centrado.T

    distancias = np.diag(productos)

    asimetria = np.mean(productos ** 3)
    curtosis = np.mean(distancias ** 2)

    chi = n * asimetria / 6
    grados = p * (p + 1) * (p + 2) / 6

    z = (
        curtosis - p * (p + 2)
    ) / np.sqrt(8 * p * (p + 2) / n)

    return {
        "n": n,
        "variables": p,
        "asimetria_mardia": float(asimetria),
        "chi_cuadrada": float(chi),
        "grados_libertad": float(grados),
        "p_asimetria": float(stats.chi2.sf(chi, grados)),
        "curtosis_mardia": float(curtosis),
        "curtosis_esperada": p * (p + 2),
        "z_curtosis": float(z),
        "p_curtosis": float(2 * stats.norm.sf(abs(z))),
    }, distancias


def evaluar(nombre, df, variables):
    x = df[variables].to_numpy(dtype=float)

    assert np.isfinite(x).all()

    df[variables].cov().to_csv(
        SALIDA / f"covarianza_{nombre}.csv",
        encoding="utf-8-sig",
    )

    df[variables].corr().to_csv(
        SALIDA / f"correlacion_{nombre}.csv",
        encoding="utf-8-sig",
    )

    normalidad = []

    for variable in variables:
        serie = df[variable]

        w, p = stats.shapiro(serie)

        normalidad.append({
            "variable": variable,
            "media": serie.mean(),
            "mediana": serie.median(),
            "asimetria": serie.skew(),
            "curtosis_exceso": serie.kurt(),
            "shapiro_w": w,
            "shapiro_p": p,
        })

    normalidad = pd.DataFrame(normalidad)

    normalidad.to_csv(
        SALIDA / f"normalidad_{nombre}.csv",
        index=False,
        encoding="utf-8-sig",
    )

    resultado, distancias = mardia(x)

    limite = stats.chi2.ppf(0.975, len(variables))

    mahalanobis = df[
        ["municipio", "anio", "trimestre", "periodo"]
    ].copy()

    mahalanobis["distancia_d2"] = distancias
    mahalanobis["umbral_chi2"] = limite
    mahalanobis["atipico_potencial"] = distancias > limite

    mahalanobis.to_csv(
        SALIDA / f"mahalanobis_{nombre}.csv",
        index=False,
        encoding="utf-8-sig",
    )

    ordenadas = np.sort(distancias)

    cuantiles = stats.chi2.ppf(
        (np.arange(1, len(df) + 1) - 0.5) / len(df),
        len(variables),
    )

    pd.DataFrame({
        "cuantil_teorico": cuantiles,
        "distancia_observada": ordenadas,
    }).to_csv(
        SALIDA / f"qq_{nombre}.csv",
        index=False,
    )

    resultado["atipicos_potenciales"] = int(
        mahalanobis["atipico_potencial"].sum()
    )

    resultado["umbral_mahalanobis"] = float(limite)

    print(f"\n=== NORMALIDAD: {nombre.upper()} ===")

    print(normalidad.round(5).to_string(index=False))

    print("\nMARDIA:")
    print(json.dumps(resultado, indent=2))

    print("\nMAYORES DISTANCIAS DE MAHALANOBIS:")

    print(
        mahalanobis.nlargest(5, "distancia_d2")
        .to_string(index=False)
    )

    return resultado


def principal():
    df = pd.read_parquet(
        SALIDA / "matriz_multivariada.parquet"
    )

    transformada = df.copy()

    transformada["log_viviendas"] = np.log1p(
        df["viviendas"]
    )

    transformada["log_variacion_viviendas"] = np.log1p(
        df["variacion_anual_viviendas"] / 100
    )

    variables_transformadas = [
        "log_viviendas",
        "indice_shf",
        "variacion_anual_indice",
        "log_variacion_viviendas",
        "proporcion_media",
        "concentracion_hhi",
    ]

    resultados = {
        "original": evaluar("original", df, VARIABLES),
        "transformada": evaluar(
            "transformada",
            transformada,
            variables_transformadas,
        ),
    }

    transformada.to_parquet(
        SALIDA / "matriz_transformada.parquet",
        index=False,
    )

    dependencia = []

    for municipio, grupo in transformada.groupby("municipio"):
        grupo = grupo.sort_values(
            ["anio", "trimestre"]
        ).copy()

        grupo["periodo_numero"] = (
            grupo["anio"] * 4 + grupo["trimestre"]
        )

        for variable in variables_transformadas:
            actual = grupo[
                ["periodo_numero", variable]
            ].copy()

            anterior = actual.copy()
            anterior["periodo_numero"] += 1

            anterior = anterior.rename(
                columns={variable: "rezago"}
            )

            pares = actual.merge(
                anterior,
                on="periodo_numero",
                validate="one_to_one",
            )

            dependencia.append({
                "municipio": municipio,
                "variable": variable,
                "pares_consecutivos": len(pares),
                "autocorrelacion_lag1": (
                    pares[variable].corr(pares["rezago"])
                ),
            })

    dependencia = pd.DataFrame(dependencia)

    dependencia.to_csv(
        SALIDA / "dependencia_temporal.csv",
        index=False,
        encoding="utf-8-sig",
    )

    print("\n=== DEPENDENCIA TEMPORAL ===")

    print(dependencia.round(4).to_string(index=False))

    (SALIDA / "diagnostico_normalidad.json").write_text(
        json.dumps(resultados, indent=2),
        encoding="utf-8",
    )

    print("\nDIAGNOSTICO MULTIVARIADO COMPLETADO.")


if __name__ == "__main__":
    principal()
