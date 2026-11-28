"""Pruebas aisladas de los flujos completos E3."""

import hashlib
import json
import shutil
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from pipeline import (
    diagnostico_estadistico_e3,
    diccionario_e3,
    estadistica_e3,
    manova_e3,
    pca_e3,
    publicacion_e3,
    reproducir_e3,
    verificar_publicacion_e3,
)

ROOT = Path(__file__).resolve().parents[1]
PUBLICACION = ROOT / "data/publicacion/e3"

NOMBRES = [
    "registros_trimestrales",
    "indice_shf_colima",
    "comparacion_municipal",
]


@pytest.fixture
def entorno_publicacion(tmp_path, monkeypatch):
    oro = tmp_path / "data/oro"
    salida = tmp_path / "data/publicacion/e3"

    oro.mkdir(parents=True)
    salida.mkdir(parents=True)

    for nombre in NOMBRES:
        shutil.copy2(
            PUBLICACION / f"{nombre}.parquet",
            oro / f"{nombre}.parquet",
        )

    for nombre in ["README.md", "LICENSE.md"]:
        shutil.copy2(
            PUBLICACION / nombre,
            salida / nombre,
        )

    docs = tmp_path / "docs/E3"
    docs.mkdir(parents=True)

    shutil.copy2(
        ROOT / "docs/E3/datasheet.md",
        docs / "datasheet.md",
    )

    for relativa in reproducir_e3.FUENTES:
        destino = tmp_path / relativa
        destino.parent.mkdir(
            parents=True, exist_ok=True
        )

        shutil.copy2(
            ROOT / relativa,
            destino,
        )

    monkeypatch.setattr(
        publicacion_e3, "ORO", oro
    )

    monkeypatch.setattr(
        publicacion_e3, "SALIDA", salida
    )

    monkeypatch.setattr(
        diccionario_e3,
        "RUTA",
        salida / "diccionario_datos.csv",
    )

    monkeypatch.setattr(
        verificar_publicacion_e3, "ROOT", tmp_path
    )

    monkeypatch.setattr(
        verificar_publicacion_e3, "PAQUETE", salida
    )

    return oro, salida


def test_flujo_publicacion_completo(entorno_publicacion):
    _, salida = entorno_publicacion

    publicacion_e3.principal()
    diccionario_e3.principal()
    verificar_publicacion_e3.principal()

    metadata = json.loads(
        (salida / "metadatos.json").read_text(
            encoding="utf-8"
        )
    )

    assert sum(
        d["filas"] for d in metadata["datasets"]
    ) == 772

    for nombre in NOMBRES:
        pd.testing.assert_frame_equal(
            pd.read_parquet(
                salida / f"{nombre}.parquet"
            ),
            pd.read_parquet(
                PUBLICACION / f"{nombre}.parquet"
            ),
            check_exact=True,
        )

    diccionario = pd.read_csv(
        salida / "diccionario_datos.csv"
    )

    assert len(diccionario) == 41

    for campo in ["descripcion", "unidad", "rol"]:
        assert diccionario[campo].notna().all()

    assert (salida / "SHA256SUMS.txt").exists()


def test_publicacion_rechaza_conteo_incorrecto(
    entorno_publicacion,
):
    oro, _ = entorno_publicacion

    ruta = oro / "registros_trimestrales.parquet"

    df = pd.read_parquet(ruta)
    df.iloc[:-1].to_parquet(ruta, index=False)

    with pytest.raises(
        ValueError, match="Conteo inesperado"
    ):
        publicacion_e3.principal()


def test_publicacion_rechaza_duplicados(
    entorno_publicacion,
):
    oro, _ = entorno_publicacion

    ruta = oro / "registros_trimestrales.parquet"

    df = pd.read_parquet(ruta)
    df.iloc[1] = df.iloc[0]
    df.to_parquet(ruta, index=False)

    with pytest.raises(
        ValueError, match="Duplicados completos"
    ):
        publicacion_e3.principal()


def test_diccionario_rechaza_campo_desconocido(
    entorno_publicacion,
):
    _, salida = entorno_publicacion

    publicacion_e3.principal()

    ruta = salida / "diccionario_datos.csv"

    df = pd.read_csv(ruta)
    df.loc[0, "campo"] = "campo_inexistente"
    df.to_csv(ruta, index=False)

    with pytest.raises(
        ValueError, match="Campo sin documentar"
    ):
        diccionario_e3.principal()


def test_manifiesto_original():
    manifiesto = PUBLICACION / "SHA256SUMS.txt"

    lineas = manifiesto.read_text(
        encoding="utf-8"
    ).splitlines()

    assert len(lineas) >= 10

    nombres = set()

    for linea in lineas:
        esperado, nombre = linea.split("  ", 1)

        ruta = PUBLICACION / nombre

        obtenido = hashlib.sha256(
            ruta.read_bytes()
        ).hexdigest()

        assert obtenido == esperado, nombre
        assert nombre not in nombres
        nombres.add(nombre)

    assert nombres == {
        ruta.name
        for ruta in PUBLICACION.iterdir()
        if ruta.is_file() and ruta != manifiesto
    }


def test_reproduccion_fija():
    reproducir_e3.principal()


def test_flujo_estadistico_completo(
    tmp_path, monkeypatch
):
    plata = tmp_path / "resultados/rendimiento_e3/referencia_plata"
    publicacion = tmp_path / "data/publicacion/e3"
    salida = tmp_path / "resultados/estadistica_e3"

    plata.mkdir(parents=True)
    publicacion.mkdir(parents=True)
    salida.mkdir(parents=True)

    shutil.copy2(
        ROOT / (
            "resultados/rendimiento_e3/"
            "referencia_plata/sniiv.parquet"
        ),
        plata / "sniiv.parquet",
    )

    shutil.copy2(
        PUBLICACION / "comparacion_municipal.parquet",
        publicacion / "comparacion_municipal.parquet",
    )

    monkeypatch.setattr(
        estadistica_e3, "ROOT", tmp_path
    )

    for modulo in [
        estadistica_e3,
        diagnostico_estadistico_e3,
        pca_e3,
        manova_e3,
    ]:
        monkeypatch.setattr(
            modulo, "SALIDA", salida
        )

    estadistica_e3.principal()

    matriz = pd.read_parquet(
        salida / "matriz_multivariada.parquet"
    )

    assert len(matriz) == 123
    assert matriz["municipio"].nunique() == 2

    assert np.isfinite(
        matriz[estadistica_e3.VARIABLES]
        .to_numpy()
    ).all()

    excluidos = pd.read_csv(
        salida / "observaciones_excluidas.csv"
    )

    assert len(excluidos) == 8

    diagnostico_estadistico_e3.principal()

    transformada = pd.read_parquet(
        salida / "matriz_transformada.parquet"
    )

    assert len(transformada) == 123

    assert np.isfinite(
        transformada[pca_e3.VARIABLES].to_numpy()
    ).all()

    pca_e3.principal()

    resumen_pca = json.loads(
        (salida / "resumen_pca.json").read_text(
            encoding="utf-8"
        )
    )

    assert resumen_pca["observaciones"] == 123

    assert resumen_pca[
        "varianza_pc1_pc2_pct"
    ] == pytest.approx(69.98177779, abs=0.0001)

    varianza = pd.read_csv(
        salida / "pca_varianza.csv"
    )

    assert varianza[
        "varianza_explicada_pct"
    ].sum() == pytest.approx(100)

    puntuaciones = pd.read_parquet(
        salida / "pca_puntuaciones.parquet"
    )

    assert len(puntuaciones) == 123

    assert len(list(salida.glob("*.png"))) == 6

    manova_e3.principal()

    resumen = json.loads(
        (salida / "resumen_manova.json").read_text(
            encoding="utf-8"
        )
    )

    assert resumen["observaciones"] == 123

    assert resumen["pillai"]["valor"] == pytest.approx(
        0.29185454, abs=0.000001
    )

    assert resumen["wilks"]["valor"] == pytest.approx(
        0.70814546, abs=0.000001
    )

    assert resumen["interpretacion"] == "Exploratoria"
    assert len(resumen["limitaciones"]) >= 5
