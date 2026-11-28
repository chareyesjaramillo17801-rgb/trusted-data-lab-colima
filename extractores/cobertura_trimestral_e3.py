"""Cobertura trimestral de los registros SNIIV."""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SALIDA = ROOT / "resultados/calidad_e3"


def principal():
    plata = pd.read_parquet(
        ROOT / "resultados/rendimiento_e3/referencia_plata/sniiv.parquet"
    )

    fechas = pd.to_datetime(plata["fecha"])

    plata["anio"] = fechas.dt.year
    plata["trimestre"] = fechas.dt.quarter
    plata["mes_observado"] = fechas.dt.month

    tabla = (
        plata.groupby(
            ["municipio", "anio", "trimestre"],
            as_index=False,
        )
        .agg(
            meses_observados=("mes_observado", "nunique"),
            viviendas_registradas=("viviendas", "sum"),
        )
    )

    tabla["meses_esperados"] = 3

    tabla["meses_sin_registro"] = (
        tabla["meses_esperados"] - tabla["meses_observados"]
    )

    tabla["cobertura_pct"] = (
        tabla["meses_observados"] / 3 * 100
    ).round(2)

    tabla["estado"] = tabla["meses_observados"].map(
        lambda n: (
            "Tres meses observados"
            if n == 3
            else "Cobertura parcial"
        )
    )

    tabla["advertencia"] = tabla["meses_observados"].map(
        lambda n: (
            "No garantiza exhaustividad"
            if n == 3
            else "Ausencia de registros no equivale a cero viviendas"
        )
    )

    SALIDA.mkdir(parents=True, exist_ok=True)

    tabla.to_csv(
        SALIDA / "cobertura_trimestral_sniiv.csv",
        index=False,
        encoding="utf-8-sig",
    )

    print("Trimestres municipales:", len(tabla))
    print(tabla["estado"].value_counts().to_string())
    print("\nCobertura por municipio:")
    print(
        pd.crosstab(
            tabla["municipio"],
            tabla["estado"],
        ).to_string()
    )

    assert len(tabla) == 383
    assert tabla["meses_observados"].between(1, 3).all()
    assert tabla["viviendas_registradas"].sum() == 52033

    print("\nVALIDACION APROBADA")


if __name__ == "__main__":
    principal()
