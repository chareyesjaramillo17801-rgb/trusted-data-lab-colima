"""Benchmark reproducible del pipeline E3."""

import argparse
import csv
import hashlib
import json
import platform
import statistics
import subprocess
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

import psutil

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "resultados" / "rendimiento_e3"


def sha256(ruta):
    return hashlib.sha256(ruta.read_bytes()).hexdigest()


def fuentes():
    return {
        str(p.relative_to(ROOT)): sha256(p)
        for p in sorted((ROOT / "data/bronce").rglob("*"))
        if p.is_file()
    }


def medir(numero, etapa):
    log = OUT / f"{etapa}_{numero:02d}.log"
    pico = 0
    inicio = time.perf_counter()

    with log.open("w", encoding="utf-8") as archivo:
        proceso = subprocess.Popen(
            [sys.executable, "-m", "pipeline.ejecutar"],
            cwd=ROOT,
            stdout=archivo,
            stderr=subprocess.STDOUT,
        )

        monitor = psutil.Process(proceso.pid)

        while proceso.poll() is None:
            try:
                memoria = monitor.memory_info()
                pico = max(
                    pico,
                    getattr(memoria, "peak_wset", memoria.rss),
                )
            except psutil.Error:
                pass

            time.sleep(0.01)

        codigo = proceso.wait()

    duracion = time.perf_counter() - inicio

    return {
        "etapa": etapa,
        "corrida": numero,
        "tiempo_s": round(duracion, 6),
        "memoria_mib": round(pico / 1024**2, 4),
        "codigo_salida": codigo,
        "error": int(codigo != 0),
    }


def ejecutar(etapa, repeticiones):
    OUT.mkdir(parents=True, exist_ok=True)

    entradas = fuentes()
    manifiesto = OUT / "fuentes.json"

    if etapa == "antes":
        manifiesto.write_text(
            json.dumps(entradas, indent=2),
            encoding="utf-8",
        )
    else:
        referencia = json.loads(
            manifiesto.read_text(encoding="utf-8")
        )
        if entradas != referencia:
            raise RuntimeError(
                "Las fuentes cambiaron desde el benchmark original."
            )

    print("Ejecutando calentamiento...")
    calentamiento = medir(0, etapa)

    if calentamiento["error"]:
        raise RuntimeError(
            "Fallo el calentamiento. Revisar el archivo log."
        )

    registros = []

    for numero in range(1, repeticiones + 1):
        resultado = medir(numero, etapa)
        registros.append(resultado)

        print(
            f"Corrida {numero}/{repeticiones}: "
            f"{resultado['tiempo_s']:.3f} s | "
            f"{resultado['memoria_mib']:.2f} MiB | "
            f"Error: {resultado['error']}",
            flush=True,
        )

    if fuentes() != entradas:
        raise RuntimeError("Las fuentes cambiaron durante la medicion.")

    with (OUT / f"{etapa}.csv").open(
        "w", newline="", encoding="utf-8"
    ) as archivo:
        escritor = csv.DictWriter(
            archivo, fieldnames=list(registros[0])
        )
        escritor.writeheader()
        escritor.writerows(registros)

    exitos = [r for r in registros if not r["error"]]

    resumen = {
        "etapa": etapa,
        "fecha_utc": datetime.now(UTC).isoformat(),
        "python": platform.python_version(),
        "sistema": platform.platform(),
        "cpu_logicas": psutil.cpu_count(),
        "ram_total_mib": round(
            psutil.virtual_memory().total / 1024**2, 2
        ),
        "commit": subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            cwd=ROOT,
            text=True,
        ).strip(),
        "repeticiones": repeticiones,
        "ejecuciones_exitosas": len(exitos),
        "ejecuciones_fallidas": sum(
            r["error"] for r in registros
        ),
        "tiempo_promedio_s": (
            statistics.mean(r["tiempo_s"] for r in exitos)
            if exitos else None
        ),
        "tiempo_mediana_s": (
            statistics.median(r["tiempo_s"] for r in exitos)
            if exitos else None
        ),
        "memoria_promedio_mib": (
            statistics.mean(r["memoria_mib"] for r in exitos)
            if exitos else None
        ),
        "memoria_maxima_mib": max(
            r["memoria_mib"] for r in registros
        ),
    }

    (OUT / f"resumen_{etapa}.json").write_text(
        json.dumps(resumen, indent=2),
        encoding="utf-8",
    )

    print("\n=== RESULTADOS ===")
    print(json.dumps(resumen, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--etapa",
        choices=["antes", "despues"],
        required=True,
    )
    parser.add_argument(
        "--repeticiones", type=int, default=10
    )
    args = parser.parse_args()

    if args.repeticiones < 1:
        parser.error("Se requiere al menos una repeticion.")

    ejecutar(args.etapa, args.repeticiones)
