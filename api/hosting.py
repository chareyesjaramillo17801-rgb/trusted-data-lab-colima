"""Serve the compiled portal and the existing read-only API on one origin."""

from pathlib import Path

from fastapi import HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from api.main import ORO, PUBLIC, app

DIST = Path(__file__).resolve().parents[1] / "frontend" / "dist"
app.mount("/assets", StaticFiles(directory=DIST / "assets"), name="frontend-assets")


@app.get("/healthz", include_in_schema=False)
def health():
    required = (
        DIST / "index.html",
        PUBLIC / "registros_trimestrales.csv",
        ORO / "reporte_calidad.json",
        ORO / "registros_trimestrales.parquet",
        ORO / "pronosticos_exploratorios.csv",
        ORO / "municipios_colima.geojson",
    )
    if not all(path.is_file() for path in required):
        raise HTTPException(503, "Productos requeridos no disponibles")
    return {"status": "ok"}


@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    return FileResponse(DIST / "favicon.ico", media_type="image/x-icon")


@app.get("/{path:path}", include_in_schema=False)
def portal(path: str):
    if path == "api" or path.startswith("api/"):
        raise HTTPException(404, "Ruta de API desconocida")
    return FileResponse(DIST / "index.html", media_type="text/html")
