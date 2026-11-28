import pandas as pd

from pipeline import diccionario_oro_ampliado as diccionario


def test_diccionario_oro_ampliado():
    ruta = (
        diccionario.ROOT
        / "resultados/calidad_e3/diccionario_oro_ampliado.csv"
    )

    tabla = pd.read_csv(ruta)

    assert len(tabla) == 113
    assert tabla["producto"].nunique() == 7
    assert tabla["descripcion"].notna().all()
    assert tabla["descripcion"].str.strip().ne("").all()

    assert not tabla.duplicated(
        ["producto", "campo"]
    ).any()

    for campo in tabla["campo"]:
        assert diccionario.describir(campo)
