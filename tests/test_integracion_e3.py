"""Prueba aislada de integracion Bronce-Plata-Oro."""

import json
import os
import shutil
from datetime import datetime
from pathlib import Path

import pandas as pd

from pipeline import ejecutar, reproducir_e3

ROOT = Path(__file__).resolve().parents[1]


def test_pipeline_e3_integracion(tmp_path, monkeypatch):
    for relativa, esperado in reproducir_e3.FUENTES.items():
        origen = ROOT / relativa

        assert reproducir_e3.sha256(origen) == esperado

        destino = tmp_path / relativa
        destino.parent.mkdir(parents=True, exist_ok=True)

        shutil.copy2(origen, destino)

        meta = origen.with_name(
            origen.stem + ".metadata.json"
        )

        if meta.exists():
            shutil.copy2(meta, destino.parent / meta.name)

        if destino.suffix == ".xlsx":
            marca = datetime.fromisoformat(
                reproducir_e3.FECHA_SHF
            ).timestamp()

            os.utime(destino, (marca, marca))

    monkeypatch.setattr(ejecutar, "ROOT", tmp_path)

    ejecutar.principal()

    oro = tmp_path / "data/oro"

    esperados = {
        "registros_trimestrales.parquet": 383,
        "indice_shf_colima.parquet": 258,
        "comparacion_municipal.parquet": 131,
    }

    for archivo, filas in esperados.items():
        tabla = pd.read_parquet(oro / archivo)

        assert len(tabla) == filas
        assert tabla["id_registro_oro"].is_unique

        referencia = pd.read_parquet(
            ROOT / "data/publicacion/e3" / archivo
        )

        pd.testing.assert_frame_equal(
            tabla, referencia, check_exact=True
        )

    reporte = json.loads(
        (oro / "reporte_calidad.json").read_text(
            encoding="utf-8"
        )
    )

    assert reporte["sniiv_validos"] == 2140
    assert reporte["shf_validos"] == 258
    assert reporte["sniiv_rechazados"] == 0
    assert reporte["shf_rechazados"] == 0
