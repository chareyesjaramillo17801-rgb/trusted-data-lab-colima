"""Generacion del paquete de datos curados E3."""

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
ORO = ROOT / "data" / "oro"
SALIDA = ROOT / "data" / "publicacion" / "e3"

DATASETS = {
    "registros_trimestrales": {
        "filas": 383,
        "claves": ["municipio", "año", "trimestre"],
        "fuente": "SEDATU / SNIIV / RUV",
    },
    "indice_shf_colima": {
        "filas": 258,
        "claves": ["Estado", "Municipio", "Año", "Trimestre"],
        "fuente": "Sociedad Hipotecaria Federal",
    },
    "comparacion_municipal": {
        "filas": 131,
        "claves": ["municipio", "año", "trimestre"],
        "fuente": "SNIIV y SHF",
    },
}


LICENCIA = {
    "aportaciones_originales": "CC BY 4.0",
    "url": "https://creativecommons.org/licenses/by/4.0/",
    "alcance": "Aportaciones originales del proyecto",
    "datos_institucionales": {
        "SNIIV": {
            "condicion": "Reutilizacion con atribucion",
            "url": "https://sniiv.sedatu.gob.mx/Reporte/Datos_abiertos",
        },
        "SHF": {
            "condicion": "Marco federal de datos abiertos con atribucion",
            "url": "https://sidof.segob.gob.mx/notas/docFuente/5767742",
            "licencia_individual_identificada": False,
        },
    },
    "documentacion": "LICENSE.md",
}


def principal():
    SALIDA.mkdir(parents=True, exist_ok=True)

    metadatos = {
        "titulo": "Observatorio inmobiliario de Colima",
        "version": "1.0.0-e3",
        "generado_utc": datetime.now(UTC).isoformat(),
        "region": "Colima, Mexico",
        "estado": "Version candidata E3 para publicacion en GitHub",
        "licencia": LICENCIA,
        "datasets": [],
    }

    diccionario = []
    tablas = {}

    for nombre, config in DATASETS.items():
        origen = ORO / f"{nombre}.parquet"
        df = pd.read_parquet(origen)

        if len(df) != config["filas"]:
            raise ValueError(f"Conteo inesperado: {nombre}")

        if df.duplicated().any():
            raise ValueError(f"Duplicados completos: {nombre}")

        if df.duplicated(config["claves"]).any():
            raise ValueError(f"Claves duplicadas: {nombre}")

        if df["id_registro_oro"].isna().any():
            raise ValueError(f"Identificadores faltantes: {nombre}")

        if not df["id_registro_oro"].is_unique:
            raise ValueError(f"Identificadores duplicados: {nombre}")

        estructurales = pd.DataFrame(False, index=df.index, columns=df.columns)

        if nombre == "indice_shf_colima":
            estructurales["Global"] = True
            estructurales["Municipio"] = df["nivel_geografico"].eq("estatal")

        inesperados = df.isna() & ~estructurales

        if inesperados.any().any():
            raise ValueError(f"Nulos inesperados: {nombre}")

        celdas = df.size
        nulos = int(df.isna().sum().sum())

        nulos_estructurales = int((df.isna() & estructurales).sum().sum())

        aplicables = celdas - nulos_estructurales

        metadatos["datasets"].append(
            {
                "nombre": nombre,
                "fuente": config["fuente"],
                "filas": len(df),
                "columnas": len(df.columns),
                "duplicados": int(df.duplicated().sum()),
                "nulos": nulos,
                "nulos_estructurales": nulos_estructurales,
                "completitud_bruta_pct": round(100 * (celdas - nulos) / celdas, 4),
                "completitud_aplicable_pct": round(
                    100 * (celdas - nulos) / aplicables, 4
                ),
                "clave": config["claves"],
                "sha256_origen": hashlib.sha256(origen.read_bytes()).hexdigest(),
            }
        )

        for columna in df.columns:
            diccionario.append(
                {
                    "dataset": nombre,
                    "campo": columna,
                    "tipo": str(df[columna].dtype),
                    "nulos": int(df[columna].isna().sum()),
                    "valores_unicos": int(df[columna].nunique()),
                    "permite_nulo_estructural": (
                        nombre == "indice_shf_colima"
                        and columna in ["Global", "Municipio"]
                    ),
                }
            )

        tablas[nombre] = df

    for nombre, df in tablas.items():
        csv = SALIDA / f"{nombre}.csv"
        parquet = SALIDA / f"{nombre}.parquet"

        df.to_csv(
            csv,
            index=False,
            encoding="utf-8-sig",
        )

        df.to_parquet(parquet, index=False)

        pd.testing.assert_frame_equal(
            df,
            pd.read_parquet(parquet),
            check_exact=True,
        )

        print(f"OK: {nombre}: {len(df)} filas")
        print("CSV y Parquet generados.")
        print("Equivalencia Parquet verificada.")

    pd.DataFrame(diccionario).to_csv(
        SALIDA / "diccionario_datos.csv",
        index=False,
        encoding="utf-8-sig",
    )

    (SALIDA / "metadatos.json").write_text(
        json.dumps(
            metadatos,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    print("\nTOTAL DE FILAS:", sum(len(df) for df in tablas.values()))

    print("Campos documentados:", len(diccionario))
    print("Paquete preparado correctamente.")


if __name__ == "__main__":
    principal()
