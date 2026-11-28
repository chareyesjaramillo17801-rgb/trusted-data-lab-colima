"""Analisis de componentes principales E3."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

from pipeline.diagnostico_estadistico_e3 import evaluar

ROOT = Path(__file__).resolve().parents[1]
SALIDA = ROOT / "resultados/estadistica_e3"

VARIABLES = [
    "viviendas",
    "indice_shf",
    "variacion_anual_indice",
    "log_variacion_viviendas",
    "proporcion_media",
    "concentracion_hhi",
]

ETIQUETAS = [
    "Viviendas registradas",
    "Indice SHF",
    "Crecimiento de precios",
    "Crecimiento log. viviendas",
    "Proporcion media",
    "Concentracion HHI",
]


def guardar_figura(nombre):
    plt.tight_layout()
    plt.savefig(
        SALIDA / nombre,
        dpi=200,
        bbox_inches="tight",
    )
    plt.close()


def principal():
    df = pd.read_parquet(
        SALIDA / "matriz_transformada.parquet"
    )

    diagnostico = evaluar(
        "definitiva", df, VARIABLES
    )

    x = df[VARIABLES].to_numpy(dtype=float)

    assert np.isfinite(x).all()

    escalador = StandardScaler()
    z = escalador.fit_transform(x)

    pca = PCA()
    puntuaciones = pca.fit_transform(z)

    componentes = [
        f"PC{i + 1}" for i in range(len(VARIABLES))
    ]

    varianza = pd.DataFrame({
        "componente": componentes,
        "autovalor": pca.explained_variance_,
        "varianza_explicada_pct":
            pca.explained_variance_ratio_ * 100,
        "varianza_acumulada_pct":
            pca.explained_variance_ratio_.cumsum() * 100,
    })

    coeficientes = pd.DataFrame(
        pca.components_.T,
        index=VARIABLES,
        columns=componentes,
    )

    cargas = pd.DataFrame(
        np.corrcoef(z.T, puntuaciones.T)[
            :len(VARIABLES), len(VARIABLES):
        ],
        index=VARIABLES,
        columns=componentes,
    )

    scores = df[
        ["municipio", "anio", "trimestre", "periodo"]
    ].copy()

    for i, componente in enumerate(componentes):
        scores[componente] = puntuaciones[:, i]

    varianza.to_csv(
        SALIDA / "pca_varianza.csv",
        index=False,
    )

    cargas.to_csv(
        SALIDA / "pca_cargas.csv",
        encoding="utf-8-sig",
    )

    coeficientes.to_csv(
        SALIDA / "pca_coeficientes.csv",
        encoding="utf-8-sig",
    )

    scores.to_csv(
        SALIDA / "pca_puntuaciones.csv",
        index=False,
        encoding="utf-8-sig",
    )

    scores.to_parquet(
        SALIDA / "pca_puntuaciones.parquet",
        index=False,
    )

    pd.DataFrame({
        "variable": VARIABLES,
        "media": escalador.mean_,
        "escala": escalador.scale_,
    }).to_csv(
        SALIDA / "pca_estandarizacion.csv",
        index=False,
    )

    # 1. Scree plot
    plt.figure(figsize=(10, 6))

    plt.bar(
        componentes,
        varianza["varianza_explicada_pct"],
        color="#3978bc",
        label="Varianza individual",
    )

    plt.plot(
        componentes,
        varianza["varianza_acumulada_pct"],
        color="#e67e22",
        marker="o",
        label="Varianza acumulada",
    )

    plt.axhline(
        80, color="gray", linestyle="--",
        label="Referencia 80%",
    )

    plt.ylabel("Varianza explicada (%)")
    plt.title("Scree plot - Observatorio inmobiliario")
    plt.legend()
    plt.grid(axis="y", alpha=0.2)

    guardar_figura("01_scree_plot.png")

    # 2. Matriz de correlacion
    correlacion = df[VARIABLES].corr()

    fig, ax = plt.subplots(figsize=(11, 8))

    imagen = ax.imshow(
        correlacion,
        cmap="RdBu",
        vmin=-1,
        vmax=1,
    )

    ax.set_xticks(
        range(len(VARIABLES)),
        ETIQUETAS,
        rotation=40,
        ha="right",
    )

    ax.set_yticks(
        range(len(VARIABLES)),
        ETIQUETAS,
    )

    for i in range(len(VARIABLES)):
        for j in range(len(VARIABLES)):
            valor = correlacion.iloc[i, j]

            ax.text(
                j, i, f"{valor:.2f}",
                ha="center",
                va="center",
                color=(
                    "white" if abs(valor) > 0.65
                    else "black"
                ),
            )

    fig.colorbar(imagen, ax=ax)
    ax.set_title("Correlacion de Pearson")

    guardar_figura("02_correlacion.png")

    # 3. Grafico Q-Q multivariado
    qq = pd.read_csv(
        SALIDA / "qq_definitiva.csv"
    )

    plt.figure(figsize=(8, 7))

    plt.scatter(
        qq["cuantil_teorico"],
        qq["distancia_observada"],
        color="#3978bc",
        alpha=0.7,
    )

    limite = qq.to_numpy().max()

    plt.plot(
        [0, limite],
        [0, limite],
        "--",
        color="#c0392b",
    )

    plt.xlabel("Cuantiles teoricos chi-cuadrada")
    plt.ylabel("Distancias de Mahalanobis al cuadrado")
    plt.title("Q-Q de normalidad multivariada")

    guardar_figura("03_qq_mahalanobis.png")

    # 4. Mapa factorial PC1 y PC2
    plt.figure(figsize=(10, 7))

    for municipio, grupo in scores.groupby("municipio"):
        plt.scatter(
            grupo["PC1"],
            grupo["PC2"],
            label=municipio,
            alpha=0.75,
        )

    plt.axhline(0, color="gray", linewidth=0.8)
    plt.axvline(0, color="gray", linewidth=0.8)

    plt.xlabel(
        f"PC1 ({varianza.iloc[0, 2]:.2f}%)"
    )

    plt.ylabel(
        f"PC2 ({varianza.iloc[1, 2]:.2f}%)"
    )

    plt.title("Mapa factorial de municipios y trimestres")
    plt.legend()
    plt.grid(alpha=0.2)

    guardar_figura("04_mapa_factorial.png")

    # 5. Biplot: escalamiento simetrico
    singular = pca.singular_values_[:2]

    puntos = (
        puntuaciones[:, :2] / np.sqrt(singular)
    )

    flechas = (
        pca.components_[:2].T * np.sqrt(singular)
    )

    plt.figure(figsize=(12, 9))

    for municipio in scores["municipio"].unique():
        mascara = scores["municipio"].eq(
            municipio
        ).to_numpy()

        plt.scatter(
            puntos[mascara, 0],
            puntos[mascara, 1],
            label=municipio,
            alpha=0.65,
        )

    for i, etiqueta in enumerate(ETIQUETAS):
        a, b = flechas[i]

        plt.annotate(
            "",
            xy=(a, b),
            xytext=(0, 0),
            arrowprops={
                "arrowstyle": "->",
                "color": "#c0392b",
                "lw": 1.8,
            },
        )

        plt.text(
            a * 1.08,
            b * 1.08,
            etiqueta,
            fontsize=9,
            color="#922b21",
        )

    plt.axhline(0, color="gray", linewidth=0.8)
    plt.axvline(0, color="gray", linewidth=0.8)
    plt.xlabel("PC1")
    plt.ylabel("PC2")
    plt.title("Biplot del mercado inmobiliario")
    plt.legend()
    plt.grid(alpha=0.2)
    plt.margins(0.25)

    guardar_figura("05_biplot.png")

    # 6. Cargas de los primeros componentes
    fig, ax = plt.subplots(figsize=(11, 7))

    posiciones = np.arange(len(VARIABLES))

    ax.barh(
        posiciones - 0.18,
        cargas["PC1"],
        height=0.35,
        label="PC1",
        color="#3978bc",
    )

    ax.barh(
        posiciones + 0.18,
        cargas["PC2"],
        height=0.35,
        label="PC2",
        color="#e67e22",
    )

    ax.set_yticks(posiciones, ETIQUETAS)
    ax.set_xlim(-1, 1)
    ax.axvline(0, color="gray")
    ax.set_xlabel("Correlacion con el componente")
    ax.set_title("Cargas de los componentes principales")
    ax.legend()
    ax.grid(axis="x", alpha=0.2)

    guardar_figura("06_cargas_componentes.png")

    resumen = {
        "observaciones": len(df),
        "variables": VARIABLES,
        "normalidad": diagnostico,
        "varianza_pc1_pct": float(
            varianza.iloc[0, 2]
        ),
        "varianza_pc2_pct": float(
            varianza.iloc[1, 2]
        ),
        "varianza_pc1_pc2_pct": float(
            varianza.iloc[1, 3]
        ),
        "componentes_para_80_pct": int(
            np.searchsorted(
                varianza["varianza_acumulada_pct"],
                80,
            ) + 1
        ),
    }

    (SALIDA / "resumen_pca.json").write_text(
        json.dumps(resumen, indent=2),
        encoding="utf-8",
    )

    print("\n=== VARIANZA EXPLICADA ===")
    print(varianza.round(4).to_string(index=False))

    print("\n=== CARGAS DE PC1 Y PC2 ===")
    print(cargas[["PC1", "PC2"]].round(4).to_string())

    print("\n=== PROMEDIOS POR MUNICIPIO ===")
    print(
        scores.groupby("municipio")[["PC1", "PC2"]]
        .mean().round(4).to_string()
    )

    print("\n=== RESUMEN PCA ===")
    print(json.dumps(resumen, indent=2))

    print("\nPCA Y SEIS GRAFICAS GENERADAS.")


if __name__ == "__main__":
    principal()
