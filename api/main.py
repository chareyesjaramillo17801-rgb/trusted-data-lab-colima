"""Consultas de solo lectura para el observatorio React."""

import json
import os
from functools import lru_cache
from pathlib import Path
from typing import Literal

import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

ROOT = Path(os.environ.get("TDL_ROOT", Path(__file__).resolve().parents[1])).resolve()
PUBLIC = ROOT / "data/publicacion/e3"
ORO = ROOT / "data/oro"
RESULTS = ROOT / "resultados"
app = FastAPI(title="Observatorio Inmobiliario de Colima")

PRODUCTS = {
    "registros": PUBLIC / "registros_trimestrales.csv",
    "shf": PUBLIC / "indice_shf_colima.csv",
    "comparacion": PUBLIC / "comparacion_municipal.csv",
    "catalogo": PUBLIC / "metadatos.json",
    "mapa": ORO / "municipios_colima.geojson",
    "segmentos": ROOT / "data/plata/sniiv.parquet",
    "pronosticos": ORO / "pronosticos_exploratorios.csv",
    "modelos": ORO / "comparacion_modelos.csv",
    "diagnosticos": ORO / "diagnostico_ampliado.csv",
    "completitud": RESULTS / "calidad_e3/completitud_oro_e3.json",
    "cobertura": RESULTS / "calidad_e3/cobertura_final.json",
    "disponibilidad": RESULTS / "calidad_e3/disponibilidad_actualizada_e3.json",
    "rendimiento": RESULTS / "rendimiento_e3/resumen_alternado.json",
    "auditoria": ROOT / "docs/E3/calidad/RESPUESTA_AUDITORIA.md",
    "sello": ROOT / "docs/E3/calidad/SOLICITUD_SELLO_TDL.md",
    "metodologia": ROOT / "docs/E3/estadistica/ANALISIS_MULTIVARIADO.md",
}
GROUPS = {
    "estadistica-e2": sorted((RESULTS / "estadistica_e2").glob("*.csv")),
    "estadistica-e3": sorted(p for p in (RESULTS / "estadistica_e3").iterdir()
                             if p.suffix in {".csv", ".json", ".png"})
    if (RESULTS / "estadistica_e3").is_dir() else [],
}
for paths in GROUPS.values():
    PRODUCTS.update({path.stem: path for path in paths})

DOWNLOADS = {name: PUBLIC / name for name in (
    "registros_trimestrales.csv", "registros_trimestrales.parquet",
    "indice_shf_colima.csv", "indice_shf_colima.parquet",
    "comparacion_municipal.csv", "comparacion_municipal.parquet",
    "diccionario_datos.csv", "metadatos.json", "LICENSE.md", "SHA256SUMS.txt",
)}
DOWNLOADS["datasheet.md"] = ROOT / "docs/E3/datasheet.md"
SEGMENTS = ["municipio", "año", "mes", "segmento", "viviendas"]
OPERATIONAL = {
    "registros": ORO / "registros_trimestrales.parquet",
    "shf": ORO / "indice_shf_colima.parquet",
    "comparacion": ORO / "comparacion_municipal.parquet",
}
CAPTURE_FIELDS = {"source", "captured_at_utc", "http_status", "records", "estado_captura", "validacion"}


@lru_cache(maxsize=36)
def read_data(path: Path, _mtime: int, _size: int):
    if path.suffix == ".md":
        return {"texto": path.read_text(encoding="utf-8-sig")}
    if path.suffix in {".json", ".geojson"}:
        return json.loads(path.read_text(encoding="utf-8-sig"), parse_constant=lambda _: None)
    if path.name == "manova_descriptivos.csv":
        frame = pd.read_csv(path, header=[0, 1], index_col=0, float_precision="round_trip")
        frame.columns = ["_".join(col) for col in frame.columns]
        frame = frame.reset_index()
    elif path.suffix == ".parquet":
        frame = pd.read_parquet(path, columns=SEGMENTS if path.parent.name == "plata" else None)
    else:
        frame = pd.read_csv(path, float_precision="round_trip")
    frame = frame.replace([float("inf"), float("-inf")], None)
    return frame.astype(object).where(frame.notna(), None).to_dict("records")


def read(path: Path):
    try:
        stat = path.stat()
        return read_data(path, stat.st_mtime_ns, stat.st_size)
    except FileNotFoundError:
        raise HTTPException(404, "El producto todavía no está disponible en esta copia.") from None
    except (ValueError, OSError, KeyError):
        raise HTTPException(503, "El producto se está actualizando o no se pudo leer.") from None


@app.get("/api/recursos/{name}")
def resource(name: str, corte: Literal["historico", "operativo"] = "historico"):
    if corte == "operativo" and name in OPERATIONAL:
        if not (ORO / "reporte_calidad.json").is_file():
            raise HTTPException(404, "Todavía no hay un procesamiento local acreditado.")
        path = OPERATIONAL[name]
    else:
        path = PRODUCTS.get(name)
    if path is None:
        raise HTTPException(404, "Recurso desconocido.")
    if path.suffix == ".png":
        if not path.is_file():
            raise HTTPException(404, "Gráfica no disponible.")
        return FileResponse(path, media_type="image/png")
    return read(path)


@app.get("/api/inventario")
def inventory():
    return {group: [{"id": path.stem, "tipo": path.suffix[1:]} for path in paths]
            for group, paths in GROUPS.items()}


@app.get("/api/cobertura-temporal")
def temporal_coverage(corte: Literal["historico", "operativo"] = "historico"):
    if corte == "operativo":
        if not (ORO / "reporte_calidad.json").is_file():
            raise HTTPException(404, "Todavía no hay un procesamiento local acreditado.")
        rows = read(PRODUCTS["segmentos"])
    else:
        rows = read(ROOT / "data/bronce/sniiv_registro/registro_20261127T215744Z.json")
    months = [
        "enero", "febrero", "marzo", "abril", "mayo", "junio",
        "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
    ]
    coverage = {}
    for row in rows:
        month = str(row.get("mes", "")).strip().casefold()
        year = row.get("año")
        if month not in months or year is None:
            continue
        quarter = f"{year}-T{months.index(month) // 3 + 1}"
        coverage.setdefault(quarter, set()).add(month)
    return [{"periodo": quarter, "meses_observados": len(found),
             "meses": sorted(found, key=months.index)}
            for quarter, found in sorted(coverage.items())]


@app.get("/api/descargas/{name}")
def download(name: str):
    path = DOWNLOADS.get(name)
    if path is None or not path.is_file():
        raise HTTPException(404, "Descarga no disponible.")
    return FileResponse(path, filename=name)


@app.get("/api/monitor")
def monitor():
    folder = ROOT / "data/bronce/sniiv_registro"
    paths = folder.glob("*.metadata.json")
    records = []
    for path in paths:
        try:
            records.append((path, read(path)))
        except HTTPException:
            continue
    records.sort(key=lambda entry: entry[1].get("captured_at_utc") or "", reverse=True)
    latest = records[0][1] if records else {}
    changed = next((row for path, row in records
                    if row.get("estado_captura") not in {"sin_cambios", "error"}
                    and path.with_name(path.name.replace(".metadata.json", ".json")).is_file()), {})
    report_file = ORO / "reporte_calidad.json"
    report = read(report_file) if report_file.is_file() else {}
    report_fields = {"ejecutado_utc", "sniiv_entrada", "sniiv_validos", "sniiv_rechazados",
                     "shf_colima_entrada", "shf_validos", "shf_rechazados", "oro_comparaciones"}
    quarantine = {}
    for name in ("sniiv", "shf_colima"):
        path = ROOT / "data/cuarentena" / f"{name}.parquet"
        if path.is_file():
            try:
                counts = pd.read_parquet(path, columns=["motivo_rechazo"])["motivo_rechazo"].value_counts()
                quarantine[name] = {str(reason): int(count) for reason, count in counts.items()}
            except (OSError, ValueError, KeyError):
                continue
    return {
        "consulta": {key: latest[key] for key in CAPTURE_FIELDS if key in latest},
        "captura": {key: changed[key] for key in CAPTURE_FIELDS if key in changed},
        "procesamiento": {key: report[key] for key in report_fields if key in report},
        "captura_pendiente_de_procesar": bool(
            changed.get("captured_at_utc") and
            (not report.get("origen_sniiv") or
             str(report["origen_sniiv"]).replace("\\", "/").rsplit("/", 1)[-1]
             != changed.get("archivo_datos", f"registro_{changed['captured_at_utc']}.json"))
        ),
        "cuarentena": quarantine,
        "productos": {layer: sorted(p.name for p in (ROOT / "data" / layer).glob("*.parquet"))
                      for layer in ("plata", "oro", "cuarentena")},
    }
