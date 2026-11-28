"""Pruebas E3 de validacion con lotes mixtos."""

from pathlib import Path

import pandas as pd
import pytest

from pipeline.validacion import (
    COLUMNAS_SHF,
    COLUMNAS_SNIIV,
    validar_shf,
    validar_sniiv,
)

ROOT = Path(__file__).resolve().parents[1]
REFERENCIA = ROOT / "resultados/rendimiento_e3/referencia_plata"


def cargar_referencia(columnas):
    for ruta in sorted(REFERENCIA.glob("*.parquet")):
        df = pd.read_parquet(ruta)
        if set(columnas).issubset(df.columns):
            return df[columnas].head(5).copy()

    raise FileNotFoundError(
        "No se encontro la referencia requerida."
    )


def construir_lote(base, columna, valor):
    defectuoso = base.iloc[[0]].copy()

    if columna is not None:
        defectuoso[columna] = valor

    return pd.concat(
        [base, defectuoso],
        ignore_index=True,
    )


@pytest.mark.parametrize(
    ("columna", "valor", "motivo"),
    [
        ("a\u00f1o", float("inf"), "a\u00f1o inv\u00e1lido"),
        ("viviendas", -10, "viviendas inv\u00e1lidas"),
        ("viviendas", 2.5, "viviendas inv\u00e1lidas"),
        ("estado", pd.NA, "estado inv\u00e1lido"),
        ("municipio", "Inexistente", "municipio desconocido"),
        (None, None, "clave dimensional duplicada"),
    ],
)
def test_lote_mixto_sniiv(columna, valor, motivo):
    base = cargar_referencia(COLUMNAS_SNIIV)
    lote = construir_lote(base, columna, valor)

    validos, rechazados = validar_sniiv(lote)

    assert len(validos) == len(base)
    assert len(rechazados) == 1
    assert motivo in rechazados.iloc[0]["motivo_rechazo"]

    pd.testing.assert_frame_equal(
        base.reset_index(drop=True),
        validos[base.columns].reset_index(drop=True),
        check_dtype=False,
        check_exact=True,
    )


@pytest.mark.parametrize(
    ("columna", "valor", "motivo"),
    [
        ("A\u00f1o", float("inf"), "a\u00f1o inv\u00e1lido"),
        ("Trimestre", 5, "trimestre inv\u00e1lido"),
        ("Indice", float("inf"), "\u00edndice inv\u00e1lido"),
        ("Indice", -1.0, "\u00edndice inv\u00e1lido"),
        ("Estado", pd.NA, "estado fuera del alcance"),
        (None, None, "clave dimensional duplicada"),
    ],
)
def test_lote_mixto_shf(columna, valor, motivo):
    base = cargar_referencia(COLUMNAS_SHF)
    lote = construir_lote(base, columna, valor)

    validos, rechazados = validar_shf(lote)

    assert len(validos) == len(base)
    assert len(rechazados) == 1
    assert motivo in rechazados.iloc[0]["motivo_rechazo"]

    pd.testing.assert_frame_equal(
        base.reset_index(drop=True),
        validos[base.columns].reset_index(drop=True),
        check_dtype=False,
        check_exact=True,
    )
