"""Verificacion de integridad del paquete E3."""

import hashlib
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PAQUETE = ROOT / "data/publicacion/e3"


def sha256(ruta):
    return hashlib.sha256(ruta.read_bytes()).hexdigest()


def principal():
    metadatos = json.loads(
        (PAQUETE / "metadatos.json").read_text(
            encoding="utf-8-sig"
        )
    )

    diccionario = pd.read_csv(
        PAQUETE / "diccionario_datos.csv",
        encoding="utf-8-sig",
    )

    total = 0
    campos = 0

    for config in metadatos["datasets"]:
        nombre = config["nombre"]

        parquet = pd.read_parquet(
            PAQUETE / f"{nombre}.parquet"
        )

        csv = pd.read_csv(
            PAQUETE / f"{nombre}.csv",
            encoding="utf-8-sig",
            float_precision="round_trip",
            keep_default_na=False,
            na_values=[""],
        )

        for columna in parquet.columns:
            if pd.api.types.is_datetime64_any_dtype(
                parquet[columna]
            ):
                csv[columna] = pd.to_datetime(csv[columna])

        pd.testing.assert_frame_equal(
            parquet,
            csv,
            check_dtype=False,
            check_exact=True,
        )

        assert len(parquet) == config["filas"]
        assert len(parquet.columns) == config["columnas"]

        assert not parquet.duplicated().any()
        assert not parquet.duplicated(config["clave"]).any()

        campos_doc = diccionario.loc[
            diccionario["dataset"].eq(nombre)
        ]

        assert campos_doc["campo"].is_unique

        assert set(campos_doc["campo"]) == set(
            parquet.columns
        )

        for columna in parquet.columns:
            if columna.startswith("origen_bronce"):
                sufijo = columna.removeprefix("origen_bronce")
                columna_hash = "sha256_bronce" + sufijo

                referencias = parquet[
                    [columna, columna_hash]
                ].drop_duplicates()

                for origen, huella in referencias.itertuples(
                    index=False, name=None
                ):
                    ruta = ROOT / origen

                    assert ruta.exists(), origen
                    assert sha256(ruta) == huella, origen

        total += len(parquet)
        campos += len(parquet.columns)

        print(f"OK: {nombre}")
        print("  CSV y Parquet equivalentes")
        print("  Diccionario completo")
        print("  Integridad Bronce verificada")

    assert total == 772
    assert campos == 41
    assert len(diccionario) == 41

    for campo in ["descripcion", "unidad", "rol"]:
        assert diccionario[campo].notna().all()
        assert diccionario[campo].str.strip().ne("").all()

    documentos = [
        PAQUETE / "README.md",
        PAQUETE / "LICENSE.md",
        ROOT / "docs/E3/datasheet.md",
    ]

    for documento in documentos:
        assert documento.exists(), str(documento)
        assert documento.stat().st_size > 0

    manifiesto = PAQUETE / "SHA256SUMS.txt"

    archivos = sorted(
        ruta for ruta in PAQUETE.iterdir()
        if ruta.is_file() and ruta != manifiesto
    )

    lineas = [
        f"{sha256(ruta)}  {ruta.name}"
        for ruta in archivos
    ]

    manifiesto.write_text(
        "\n".join(lineas) + "\n",
        encoding="utf-8",
    )

    for linea in manifiesto.read_text(
        encoding="utf-8"
    ).splitlines():
        huella, nombre = linea.split("  ", 1)
        assert sha256(PAQUETE / nombre) == huella

    print("\nTOTAL DE REGISTROS:", total)
    print("TOTAL DE CAMPOS:", campos)
    print("DOCUMENTOS VERIFICADOS:", len(documentos))
    print("ARCHIVOS CON SHA256:", len(archivos))
    print("VERIFICACION COMPLETADA CORRECTAMENTE.")


if __name__ == "__main__":
    principal()
