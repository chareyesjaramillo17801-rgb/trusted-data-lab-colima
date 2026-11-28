"""Reproduccion aislada de la captura fija E3."""

import hashlib
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

FUENTES = {
    "data/bronce/sniiv_registro/registro_20261127T215744Z.json":
        "d147db5df6ae7ac835532b84d45041a315a21e50e897ba78e434b8b7cd5a4273",
    "data/bronce/shf/Indice_SHF_datos_abiertos_2_trim_2026.xlsx":
        "74a86c883f0345d77d3ffd007193b72461ba75c5585009428702bb1c4d543c70",
}

FECHA_SHF = "2026-11-09T21:54:01.251196+00:00"


def sha256(ruta):
    return hashlib.sha256(ruta.read_bytes()).hexdigest()


def principal():
    with tempfile.TemporaryDirectory(
        prefix="tdl_reproduccion_e3_"
    ) as temporal:
        destino = Path(temporal)

        shutil.copytree(
            ROOT / "pipeline",
            destino / "pipeline",
            ignore=shutil.ignore_patterns("__pycache__"),
        )

        for relativa, esperado in FUENTES.items():
            origen = ROOT / relativa

            assert origen.exists(), relativa
            assert sha256(origen) == esperado, relativa

            copia = destino / relativa
            copia.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(origen, copia)

            meta = origen.with_name(
                origen.stem + ".metadata.json"
            )

            if meta.exists():
                shutil.copy2(meta, copia.parent / meta.name)

            print(f"FUENTE VERIFICADA: {relativa}")

        # Recuperar la fecha historica sin presentarla
        # como una fecha de descarga verificada.
        import os

        shf = destino / next(
            ruta for ruta in FUENTES if ruta.endswith(".xlsx")
        )

        marca = datetime.fromisoformat(FECHA_SHF).timestamp()
        os.utime(shf, (marca, marca))

        subprocess.run(
            [sys.executable, "-m", "pipeline.ejecutar"],
            cwd=destino,
            check=True,
        )

        total = 0

        for referencia in sorted(
            (ROOT / "data/publicacion/e3").glob("*.parquet")
        ):
            esperado = pd.read_parquet(referencia)

            obtenido = pd.read_parquet(
                destino / "data/oro" / referencia.name
            )

            pd.testing.assert_frame_equal(
                esperado,
                obtenido,
                check_dtype=True,
                check_exact=True,
            )

            total += len(obtenido)

            print(
                f"REPRODUCIDO: {referencia.name} | "
                f"{len(obtenido)} registros"
            )

        assert total == 772

        print(f"\nTOTAL REPRODUCIDO: {total}")
        print("REPRODUCCION EXACTA E3 VERIFICADA.")
        print("LOS ARCHIVOS ORIGINALES NO FUERON MODIFICADOS.")


if __name__ == "__main__":
    principal()
