"""Consolidacion de evidencia cuantitativa E3."""

import json
from pathlib import Path

import pandas as pd

OUT = Path("resultados/rendimiento_e3")

antes = json.loads(
    (OUT / "resumen_antes.json").read_text(encoding="utf-8")
)

despues = json.loads(
    (OUT / "resumen_despues.json").read_text(encoding="utf-8")
)

robustez = pd.read_csv(OUT / "robustez.csv")

filas = []

def agregar(indicador, unidad, a, d):
    filas.append({
        "indicador": indicador,
        "unidad": unidad,
        "antes": a,
        "despues": d,
        "reduccion_porcentual": (
            round((a - d) / a * 100, 4)
            if a != 0 else None
        ),
    })

for indicador, unidad in [
    ("tiempo_promedio_s", "segundos"),
    ("tiempo_mediana_s", "segundos"),
    ("memoria_promedio_mib", "MiB"),
    ("memoria_maxima_mib", "MiB"),
    ("ejecuciones_fallidas", "ejecuciones"),
]:
    agregar(
        indicador,
        unidad,
        antes[indicador],
        despues[indicador],
    )

a = robustez[robustez["etapa"] == "antes"]
d = robustez[robustez["etapa"] == "despues"]

agregar(
    "excepciones_sinteticas",
    "casos",
    int(a["resultado"].eq("EXCEPCION").sum()),
    int(d["resultado"].eq("EXCEPCION").sum()),
)

agregar(
    "casos_sinteticos_no_resueltos",
    "casos",
    int(a["resultado"].ne("RECHAZO_CORRECTO").sum()),
    int(d["resultado"].ne("RECHAZO_CORRECTO").sum()),
)

resumen = {
    "benchmark_antes": antes,
    "benchmark_despues": despues,
    "comparativa": filas,
    "robustez": {
        "casos_antes": len(a),
        "casos_despues": len(d),
        "rechazos_correctos_antes": int(
            a["resultado"].eq("RECHAZO_CORRECTO").sum()
        ),
        "rechazos_correctos_despues": int(
            d["resultado"].eq("RECHAZO_CORRECTO").sum()
        ),
    },
    "nota": (
        "La robustez corresponde a escenarios sinteticos. "
        "Las ejecuciones con datos reales no presentaron "
        "fallos en ninguna etapa."
    ),
}

(OUT / "comparativa.json").write_text(
    json.dumps(resumen, ensure_ascii=False, indent=2),
    encoding="utf-8",
)

tabla = pd.DataFrame(filas)

tabla.to_csv(
    OUT / "comparativa.csv",
    index=False,
    encoding="utf-8-sig",
)

print(tabla.to_string(index=False))
print("\nComparativa E3 generada correctamente.")
