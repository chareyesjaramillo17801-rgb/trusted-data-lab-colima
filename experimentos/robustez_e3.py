"""Evaluacion comparativa de robustez E2 frente a E3."""

import csv
import subprocess
import types
from pathlib import Path

import pandas as pd

from pipeline import validacion as optimizada

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "resultados/rendimiento_e3"

COMMIT = "6b53c73cc76119991445919b12223e5a9f084913"

codigo = subprocess.check_output(
    ["git", "show", f"{COMMIT}:pipeline/validacion.py"],
    cwd=ROOT,
).decode("utf-8-sig")

original = types.ModuleType("validacion_original")
exec(compile(codigo, "validacion_original.py", "exec"),
     original.__dict__)

sniiv = pd.read_parquet(
    OUT / "referencia_plata/sniiv.parquet"
)[optimizada.COLUMNAS_SNIIV].iloc[[0]].copy()

shf = pd.read_parquet(
    OUT / "referencia_plata/shf_colima.parquet"
)[optimizada.COLUMNAS_SHF].iloc[[0]].copy()

casos = [
    ("SNIIV", "anio_infinito", "año", float("inf"),
     "año inválido"),
    ("SNIIV", "viviendas_infinitas", "viviendas", float("inf"),
     "viviendas inválidas"),
    ("SNIIV", "viviendas_negativas", "viviendas", -1,
     "viviendas inválidas"),
    ("SNIIV", "viviendas_decimales", "viviendas", 2.5,
     "viviendas inválidas"),
    ("SNIIV", "estado_nulo", "estado", pd.NA,
     "estado inválido"),
    ("SNIIV", "mes_nulo", "mes", pd.NA,
     "mes inválido"),
    ("SNIIV", "segmento_vacio", "segmento", "",
     "segmento vacío"),
    ("SNIIV", "municipio_desconocido", "municipio", "Inexistente",
     "municipio desconocido"),
    ("SNIIV", "clave_municipal_nula", "clave_municipio", pd.NA,
     "clave municipal incongruente"),
    ("SHF", "anio_infinito", "Año", float("inf"),
     "año inválido"),
    ("SHF", "trimestre_infinito", "Trimestre", float("inf"),
     "trimestre inválido"),
    ("SHF", "trimestre_fuera_rango", "Trimestre", 5,
     "trimestre inválido"),
    ("SHF", "indice_infinito", "Indice", float("inf"),
     "índice inválido"),
    ("SHF", "indice_negativo", "Indice", -10.0,
     "índice inválido"),
    ("SHF", "estado_nulo", "Estado", pd.NA,
     "estado fuera del alcance"),
]

resultados = []

for fuente, caso, columna, valor, esperado in casos:
    base = sniiv if fuente == "SNIIV" else shf
    datos = base.copy()

    datos[columna] = pd.Series(
        [valor], index=datos.index
    )

    for etapa, modulo in [
        ("antes", original),
        ("despues", optimizada),
    ]:
        funcion = (
            modulo.validar_sniiv
            if fuente == "SNIIV"
            else modulo.validar_shf
        )

        detalle = ""

        try:
            validos, rechazados = funcion(datos.copy())

            if len(validos) == 0 and len(rechazados) == 1:
                detalle = str(
                    rechazados["motivo_rechazo"].iloc[0]
                )
                estado = (
                    "RECHAZO_CORRECTO"
                    if esperado in detalle
                    else "MOTIVO_INCORRECTO"
                )
            else:
                estado = "DEFECTO_NO_CONTROLADO"

        except Exception as exc:
            estado = "EXCEPCION"
            detalle = type(exc).__name__ + ": " + str(exc)

        resultados.append({
            "fuente": fuente,
            "caso": caso,
            "etapa": etapa,
            "resultado": estado,
            "detalle": detalle,
        })

        print(f"{fuente} | {caso} | {etapa} | {estado}")

with (OUT / "robustez.csv").open(
    "w", newline="", encoding="utf-8"
) as archivo:
    escritor = csv.DictWriter(
        archivo, fieldnames=list(resultados[0])
    )
    escritor.writeheader()
    escritor.writerows(resultados)

print("\n=== RESUMEN DE ROBUSTEZ ===")

for etapa in ["antes", "despues"]:
    filas = [r for r in resultados if r["etapa"] == etapa]

    correctos = sum(
        r["resultado"] == "RECHAZO_CORRECTO"
        for r in filas
    )

    excepciones = sum(
        r["resultado"] == "EXCEPCION"
        for r in filas
    )

    print(f"\nEtapa: {etapa}")
    print(f"Casos evaluados: {len(filas)}")
    print(f"Rechazos correctos: {correctos}")
    print(f"Excepciones: {excepciones}")
    print(f"Casos no resueltos: {len(filas) - correctos}")
