"""Descarga un recurso estructurado de SHF cuando se configure su URL oficial."""
import json
import os
from datetime import UTC, datetime
from pathlib import Path

from extractores.registro_sniiv import crear_sesion

OUT = Path("data/bronce/shf")
UA = "TDL-Observatorio-Colima/1.1 (proyecto academico)"

def main():
    url = os.getenv("SHF_DATOS_URL")
    if not url:
        raise SystemExit("Falta SHF_DATOS_URL. Copia la URL del archivo 'datos abiertos' de SHF.")
    OUT.mkdir(parents=True, exist_ok=True)
    with crear_sesion() as sesion:
        r = sesion.get(url, headers={"User-Agent": UA}, timeout=(15, 120))
    r.raise_for_status()
    if not r.content:
        raise ValueError("Respuesta vacia")
    if "text/html" in r.headers.get("Content-Type", "").lower():
        raise ValueError("Se recibio HTML en lugar de datos")
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    suffix = ".xlsx" if "spreadsheet" in r.headers.get("Content-Type","") else ".bin"
    path = OUT / f"indice_shf_{stamp}{suffix}"
    path.write_bytes(r.content)
    meta = {"source":"Sociedad Hipotecaria Federal - Índice SHF","url":url,
            "captured_at_utc":stamp,"http_status":r.status_code,
            "content_type":r.headers.get("Content-Type"),"bytes":len(r.content)}
    (OUT / f"indice_shf_{stamp}.metadata.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Guardado: {path}")
if __name__ == "__main__":
    main()
