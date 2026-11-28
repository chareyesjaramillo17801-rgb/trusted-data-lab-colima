"""Enriquecimiento semantico del diccionario E3."""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RUTA = ROOT / "data/publicacion/e3/diccionario_datos.csv"

CAMPOS = {
    "municipio": (
        "Nombre oficial del municipio de Colima.",
        "Texto", "Dimension geografica"
    ),
    "año": (
        "Anio calendario de referencia del registro.",
        "Anio", "Dimension temporal"
    ),
    "trimestre": (
        "Trimestre calendario del registro, entre 1 y 4.",
        "Trimestre", "Dimension temporal"
    ),
    "viviendas": (
        ("Cantidad de viviendas registradas en SNIIV "
        "durante el periodo y municipio correspondiente."),
        "Viviendas", "Indicador"
    ),
    "ids_filas_bronce": (
        ("Lista JSON de identificadores de registros "
        "originales que contribuyen al agregado."),
        "Lista JSON", "Trazabilidad"
    ),
    "origen_bronce": (
        "Ruta relativa del archivo original en Bronce.",
        "Ruta", "Trazabilidad"
    ),
    "sha256_bronce": (
        "Huella SHA256 del archivo original.",
        "Hexadecimal", "Integridad"
    ),
    "fecha_ingesta_utc": (
        "Fecha asociada a la ingesta del archivo original.",
        "Fecha ISO 8601 UTC", "Trazabilidad"
    ),
    "metodo_fecha_ingesta": (
        ("Metodo utilizado para determinar la fecha de ingesta. "
        "Puede corresponder a metadatos o fecha de modificacion."),
        "Texto", "Trazabilidad"
    ),
    "id_registro_oro": (
        "Identificador tecnico del registro en la capa Oro.",
        "Identificador", "Clave tecnica"
    ),
    "Consecutivo": (
        "Identificador consecutivo del archivo original SHF.",
        "Identificador", "Clave de origen"
    ),
    "Global": (
        ("Categoria geografica global del archivo SHF. "
        "No aplica al alcance estatal y municipal seleccionado."),
        "Texto", "Dimension geografica"
    ),
    "Estado": (
        "Entidad federativa correspondiente al indice SHF.",
        "Texto", "Dimension geografica"
    ),
    "Municipio": (
        ("Municipio correspondiente al indice SHF. "
        "Nulo cuando el registro es estatal."),
        "Texto", "Dimension geografica"
    ),
    "Trimestre": (
        "Trimestre calendario del indice SHF.",
        "Trimestre", "Dimension temporal"
    ),
    "Año": (
        "Anio calendario de referencia del indice SHF.",
        "Anio", "Dimension temporal"
    ),
    "Indice": (
        ("Indice SHF de precios de la vivienda. "
        "No representa un precio monetario ni una renta."),
        "Puntos de indice", "Indicador"
    ),
    "id_fila_bronce": (
        "Identificador de la fila original del archivo fuente.",
        "Identificador", "Trazabilidad"
    ),
    "nivel_geografico": (
        "Nivel territorial del registro: estatal o municipal.",
        "Categoria", "Dimension geografica"
    ),
    "fecha": (
        "Fecha correspondiente al primer dia del trimestre.",
        "Fecha", "Dimension temporal"
    ),
    "indice_shf": (
        ("Indice SHF asociado al municipio y trimestre "
        "de la comparacion con SNIIV."),
        "Puntos de indice", "Indicador"
    ),
}


def principal():
    df = pd.read_csv(RUTA, encoding="utf-8-sig")

    descripciones = []
    unidades = []
    roles = []

    for campo in df["campo"]:
        base = campo
        fuente = ""

        if campo.endswith("_sniiv"):
            base = campo.removesuffix("_sniiv")
            fuente = " Fuente: SNIIV."

        elif campo.endswith("_shf") and campo != "indice_shf":
            base = campo.removesuffix("_shf")
            fuente = " Fuente: SHF."

        if base not in CAMPOS:
            raise ValueError(f"Campo sin documentar: {campo}")

        descripcion, unidad, rol = CAMPOS[base]

        descripciones.append(descripcion + fuente)
        unidades.append(unidad)
        roles.append(rol)

    df["descripcion"] = descripciones
    df["unidad"] = unidades
    df["rol"] = roles

    df.to_csv(RUTA, index=False, encoding="utf-8-sig")

    print("Campos documentados:", len(df))
    print("Descripciones faltantes:", df["descripcion"].isna().sum())
    print("Unidades faltantes:", df["unidad"].isna().sum())
    print("Roles faltantes:", df["rol"].isna().sum())
    print("\nDICCIONARIO COMPLETADO.")


if __name__ == "__main__":
    principal()
