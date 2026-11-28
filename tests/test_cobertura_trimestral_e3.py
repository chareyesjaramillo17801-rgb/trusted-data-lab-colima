from pathlib import Path

import pandas as pd

from extractores import cobertura_trimestral_e3 as cobertura


def test_cobertura_trimestral(monkeypatch, tmp_path):
    monkeypatch.setattr(cobertura, "SALIDA", tmp_path)

    cobertura.principal()

    ruta = Path(tmp_path) / "cobertura_trimestral_sniiv.csv"
    tabla = pd.read_csv(ruta)

    assert len(tabla) == 383
    assert tabla["meses_observados"].between(1, 3).all()
    assert (tabla["meses_observados"] == 3).sum() == 192
    assert (tabla["meses_observados"] < 3).sum() == 191
    assert tabla["viviendas_registradas"].sum() == 52033

    assert not tabla.duplicated(
        ["municipio", "anio", "trimestre"]
    ).any()

    assert (
        tabla["meses_observados"]
        + tabla["meses_sin_registro"]
        == 3
    ).all()
