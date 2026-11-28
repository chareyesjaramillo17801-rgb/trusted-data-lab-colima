"""Benchmark alternado del pipeline original y optimizado."""

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import pandas as pd
import psutil

ROOT = Path(__file__).resolve().parents[1]
SALIDA = ROOT / "resultados/rendimiento_e3"
BASE = "6b53c73cc76119991445919b12223e5a9f084913"
REPETICIONES = 10


def sha256(ruta):
    return hashlib.sha256(ruta.read_bytes()).hexdigest()


def huellas_bronce():
    return {
        ruta.relative_to(ROOT).as_posix(): sha256(ruta)
        for ruta in sorted((ROOT / "data/bronce").rglob("*"))
        if ruta.is_file()
    }


def preparar_entorno(destino, original):
    destino.mkdir(parents=True, exist_ok=True)

    shutil.copytree(
        ROOT / "data/bronce",
        destino / "data/bronce",
    )

    for capa in ["plata", "oro", "cuarentena"]:
        (destino / "data" / capa).mkdir(
            parents=True, exist_ok=True
        )

    shutil.copytree(
        ROOT / "pipeline",
        destino / "pipeline",
        ignore=shutil.ignore_patterns("__pycache__"),
    )

    if original:
        for nombre in [
            "__init__.py",
            "ejecutar.py",
            "limpieza.py",
            "validacion.py",
        ]:
            contenido = subprocess.check_output(
                [
                    "git",
                    "show",
                    f"{BASE}:pipeline/{nombre}",
                ],
                cwd=ROOT,
            )

            (destino / "pipeline" / nombre).write_bytes(
                contenido
            )


def ejecutar(destino, etapa, corrida):
    inicio = time.perf_counter()
    pico = 0

    ruta_log = SALIDA / (
        f"alternado_{etapa}_{corrida:02d}.log"
    )

    with ruta_log.open("wb") as log:
        proceso = subprocess.Popen(
            [sys.executable, "-m", "pipeline.ejecutar"],
            cwd=destino,
            stdout=log,
            stderr=subprocess.STDOUT,
        )

        monitor = psutil.Process(proceso.pid)

        while proceso.poll() is None:
            try:
                memoria = monitor.memory_info()
                pico = max(
                    pico,
                    getattr(
                        memoria, "peak_wset", memoria.rss
                    ),
                )
            except psutil.NoSuchProcess:
                break

            time.sleep(0.01)

        codigo = proceso.wait()

    duracion = time.perf_counter() - inicio

    resultado = {
        "corrida": corrida,
        "etapa": etapa,
        "tiempo_s": duracion,
        "memoria_mib": pico / (1024 ** 2),
        "codigo_salida": codigo,
    }

    print(
        f"{corrida:02d} | {etapa:10s} | "
        f"{duracion:.3f} s | "
        f"{resultado['memoria_mib']:.2f} MiB | "
        f"Error: {codigo}"
    )

    if codigo != 0:
        raise RuntimeError(
            f"Fallo en {etapa}. Revisar {ruta_log}"
        )

    return resultado


def verificar_productos(entornos):
    total = 0

    for capa in ["plata", "oro", "cuarentena"]:
        origen = entornos["antes"] / "data" / capa
        destino = entornos["despues"] / "data" / capa

        archivos = sorted(origen.glob("*.parquet"))

        assert {p.name for p in archivos} == {
            p.name for p in destino.glob("*.parquet")
        }

        for archivo in archivos:
            pd.testing.assert_frame_equal(
                pd.read_parquet(archivo),
                pd.read_parquet(destino / archivo.name),
                check_dtype=True,
                check_exact=True,
            )

            total += 1

    assert total == 7
    return total


def principal():
    SALIDA.mkdir(parents=True, exist_ok=True)

    fuentes = huellas_bronce()
    resultados = []

    with tempfile.TemporaryDirectory(
        prefix="tdl_e3_benchmark_"
    ) as temporal:

        entornos = {
            etapa: Path(temporal) / etapa
            for etapa in ["antes", "despues"]
        }

        preparar_entorno(entornos["antes"], True)
        preparar_entorno(entornos["despues"], False)

        print("=== CALENTAMIENTO ===")

        for etapa, destino in entornos.items():
            ejecutar(destino, etapa, 0)

        print("\n=== BENCHMARK ALTERNADO ===")

        for corrida in range(1, REPETICIONES + 1):
            orden = ["antes", "despues"]

            if corrida % 2 == 0:
                orden.reverse()

            for etapa in orden:
                resultados.append(
                    ejecutar(
                        entornos[etapa],
                        etapa,
                        corrida,
                    )
                )

        productos = verificar_productos(entornos)

    assert fuentes == huellas_bronce()

    df = pd.DataFrame(resultados)

    df.to_csv(
        SALIDA / "benchmark_alternado.csv",
        index=False,
    )

    resumen = df.groupby("etapa").agg(
        ejecuciones=("corrida", "count"),
        tiempo_promedio_s=("tiempo_s", "mean"),
        tiempo_mediana_s=("tiempo_s", "median"),
        memoria_promedio_mib=("memoria_mib", "mean"),
        memoria_maxima_mib=("memoria_mib", "max"),
        ejecuciones_fallidas=(
            "codigo_salida",
            lambda x: int(x.ne(0).sum()),
        ),
    )

    resumen.to_csv(
        SALIDA / "resumen_alternado.csv"
    )

    mejoras = {}

    for columna in [
        "tiempo_promedio_s",
        "tiempo_mediana_s",
        "memoria_promedio_mib",
        "memoria_maxima_mib",
    ]:
        antes = resumen.loc["antes", columna]
        despues = resumen.loc["despues", columna]

        mejoras[columna] = round(
            (1 - despues / antes) * 100, 4
        )

    evidencia = {
        "commit_original": BASE,
        "repeticiones_por_version": REPETICIONES,
        "python": sys.version,
        "resultados": resumen.to_dict(orient="index"),
        "reduccion_porcentual": mejoras,
        "productos_identicos": productos,
        "fuentes_sha256": fuentes,
        "codigo_optimizado_sha256": {
            ruta.name: sha256(ruta)
            for ruta in sorted(
                (ROOT / "pipeline").glob("*.py")
            )
        },
    }

    (SALIDA / "resumen_alternado.json").write_text(
        json.dumps(evidencia, indent=2),
        encoding="utf-8",
    )

    print("\n=== RESUMEN DEFINITIVO ===")
    print(resumen.to_string())

    print("\n=== REDUCCIONES PORCENTUALES ===")

    for indicador, valor in mejoras.items():
        print(f"{indicador}: {valor:.4f}%")

    print(f"\nPRODUCTOS IDENTICOS: {productos}/7")
    print("FUENTES BRONCE SIN MODIFICACIONES.")
    print("EVIDENCIAS GUARDADAS CORRECTAMENTE.")


if __name__ == "__main__":
    principal()
