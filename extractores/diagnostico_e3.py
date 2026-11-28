"""Diagnostico de redundancia y cobertura temporal SNIIV."""

import hashlib
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
BRONCE = ROOT / "data/bronce/sniiv_registro"
SALIDA = ROOT / "resultados/calidad_e3"

MUNICIPIOS = [
    "Armeria",
    "Colima",
    "Comala",
    "Coquimatlan",
    "Cuauhtemoc",
    "Ixtlahuacan",
    "Manzanillo",
    "Minatitlan",
    "Tecoman",
    "Villa de Alvarez",
]


def huella_canonica(registros):
    filas = sorted(
        json.dumps(
            fila,
            sort_keys=True,
            ensure_ascii=False,
            separators=(",", ":"),
        )
        for fila in registros
    )

    contenido = "\n".join(filas).encode("utf-8")

    return hashlib.sha256(contenido).hexdigest()


def principal():
    SALIDA.mkdir(parents=True, exist_ok=True)

    archivos = sorted(
        ruta for ruta in BRONCE.glob("registro_*.json")
        if not ruta.name.endswith(".metadata.json")
    )

    assert archivos, "No existen capturas SNIIV"

    resultados = []
    conocidas = {}

    for ruta in archivos:
        contenido = ruta.read_bytes()
        registros = json.loads(contenido)

        assert isinstance(registros, list)
        assert registros

        huella = huella_canonica(registros)
        repetida = huella in conocidas

        if not repetida:
            conocidas[huella] = ruta.name

        resultados.append({
            "archivo": ruta.name,
            "bytes": len(contenido),
            "registros": len(registros),
            "sha256_archivo": hashlib.sha256(
                contenido
            ).hexdigest(),
            "sha256_canonico": huella,
            "redundante": repetida,
            "primera_captura_equivalente": conocidas[huella],
        })

    capturas = pd.DataFrame(resultados)

    capturas.to_csv(
        SALIDA / "redundancia_capturas.csv",
        index=False,
        encoding="utf-8-sig",
    )

    plata = pd.read_parquet(
        ROOT / (
            "resultados/rendimiento_e3/"
            "referencia_plata/sniiv.parquet"
        )
    )

    plata["periodo"] = pd.to_datetime(
        plata["fecha"]
    ).dt.to_period("M")

    inicio = plata["periodo"].min()
    fin = plata["periodo"].max()

    esperados = pd.period_range(
        inicio, fin, freq="M"
    )

    cobertura = []
    ausencias = []

    for numero, municipio in enumerate(
        MUNICIPIOS, start=1
    ):
        clave = str(numero).zfill(3)

        grupo = plata.loc[
            plata["clave_municipio"].astype(str)
            .str.zfill(3).eq(clave)
        ]

        observados = set(grupo["periodo"])
        faltantes = sorted(
            set(esperados) - observados
        )

        cobertura.append({
            "clave_municipio": clave,
            "municipio": municipio,
            "meses_esperados": len(esperados),
            "meses_observados": len(observados),
            "meses_sin_registro": len(faltantes),
            "cobertura_pct": round(
                100 * len(observados) / len(esperados),
                4,
            ),
        })

        for periodo in faltantes:
            ausencias.append({
                "municipio": municipio,
                "periodo": str(periodo),
                "estado": "Sin registro observado",
            })

    tabla = pd.DataFrame(cobertura)

    tabla.to_csv(
        SALIDA / "cobertura_temporal_sniiv.csv",
        index=False,
        encoding="utf-8-sig",
    )

    pd.DataFrame(ausencias).to_csv(
        SALIDA / "periodos_ausentes_sniiv.csv",
        index=False,
        encoding="utf-8-sig",
    )

    redundantes = capturas.loc[
        capturas["redundante"]
    ]

    resumen = {
        "capturas": len(capturas),
        "contenidos_unicos": len(conocidas),
        "capturas_redundantes": len(redundantes),
        "redundancia_pct": round(
            100 * len(redundantes) / len(capturas),
            4,
        ),
        "bytes_redundantes": int(
            redundantes["bytes"].sum()
        ),
        "inicio_observado": str(inicio),
        "fin_observado": str(fin),
        "meses_esperados_por_municipio": len(esperados),
        "municipios_evaluados": len(tabla),
        "periodos_municipales_ausentes": len(ausencias),
        "nota": (
            "La ausencia de registros no implica "
            "necesariamente cero viviendas."
        ),
    }

    (SALIDA / "diagnostico_captura.json").write_text(
        json.dumps(resumen, indent=2),
        encoding="utf-8",
    )

    print("=== REDUNDANCIA ===")
    print(json.dumps(resumen, indent=2))

    print("\n=== COBERTURA TEMPORAL ===")
    print(tabla.to_string(index=False))

    print("\nDIAGNOSTICO COMPLETADO.")


if __name__ == "__main__":
    principal()
