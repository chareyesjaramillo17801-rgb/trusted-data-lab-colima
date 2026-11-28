"""Pruebas de calidad de los datasets publicados en E3."""

from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
PUBLICACION = ROOT / "data/publicacion/e3"

DATASETS = [
    ("registros_trimestrales", 383),
    ("indice_shf_colima", 258),
    ("comparacion_municipal", 131),
]


@pytest.mark.parametrize("nombre,filas", DATASETS)
def test_dataset_publicado(nombre, filas):
    tabla = pd.read_parquet(
        PUBLICACION / f"{nombre}.parquet"
    )

    assert len(tabla) == filas
    assert tabla.duplicated().sum() == 0
    assert tabla["id_registro_oro"].is_unique
    assert tabla["id_registro_oro"].notna().all()


@pytest.mark.parametrize("nombre,filas", DATASETS)
def test_csv_publicado(nombre, filas):
    csv = pd.read_csv(
        PUBLICACION / f"{nombre}.csv",
        encoding="utf-8-sig",
    )

    parquet = pd.read_parquet(
        PUBLICACION / f"{nombre}.parquet"
    )

    assert len(csv) == filas
    assert list(csv.columns) == list(parquet.columns)


def test_comparacion_municipal():
    tabla = pd.read_parquet(
        PUBLICACION / "comparacion_municipal.parquet"
    )

    assert tabla.isna().sum().sum() == 0
    assert tabla["viviendas"].gt(0).all()
    assert tabla["indice_shf"].gt(0).all()
    assert tabla["municipio"].nunique() == 2


def test_total_publicado():
    total = sum(
        len(pd.read_parquet(
            PUBLICACION / f"{nombre}.parquet"
        ))
        for nombre, _ in DATASETS
    )

    assert total == 772


def test_documentacion_publicacion():
    assert (PUBLICACION / "LICENSE.md").exists()
    assert (PUBLICACION / "README.md").exists()
    assert (ROOT / "docs/E3/datasheet.md").exists()
