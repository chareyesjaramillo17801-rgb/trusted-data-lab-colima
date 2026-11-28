"""Captura SNIIV con reintentos, validacion y deduplicacion."""

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

URL = (
    "https://sniiv.sedatu.gob.mx/api/CuboAPI/GetRegistro/"
    "2010,2026/06/000/anio,mes,estado,municipio,segmento"
)

OUT = Path("data/bronce/sniiv_registro")

UA = "TDL-Observatorio-Colima/1.1 (proyecto academico)"

CAMPOS = {
    "a\u00f1o",
    "mes",
    "estado",
    "municipio",
    "segmento",
    "viviendas",
    "clave_municipio",
    "clave_estado",
}


def crear_sesion():
    reintentos = Retry(
        total=3,
        connect=3,
        read=3,
        status=3,
        backoff_factor=2,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods={"GET"},
        respect_retry_after_header=True,
    )

    sesion = requests.Session()

    sesion.mount(
        "https://",
        HTTPAdapter(max_retries=reintentos),
    )

    return sesion


def validar_payload(payload):
    if not isinstance(payload, list) or not payload:
        raise ValueError("Respuesta vacia o estructura invalida")

    claves = set()

    for fila in payload:
        if not isinstance(fila, dict):
            raise TypeError("Registro invalido")

        if not CAMPOS.issubset(fila):
            raise ValueError("Campos obligatorios ausentes")

        for campo in CAMPOS:
            valor = fila[campo]

            if valor is None or (
                isinstance(valor, str) and not valor.strip()
            ):
                raise ValueError(f"Valor ausente: {campo}")

        if str(fila["clave_estado"]).zfill(2) != "06":
            raise ValueError("Estado fuera de Colima")

        viviendas = fila["viviendas"]

        if (
            isinstance(viviendas, bool)
            or not isinstance(viviendas, int)
            or viviendas < 0
        ):
            raise ValueError("Cantidad de viviendas invalida")

        clave = tuple(
            str(fila[campo]).strip().lower()
            for campo in sorted(CAMPOS - {"viviendas"})
        )

        if clave in claves:
            raise ValueError("Clave dimensional duplicada")

        claves.add(clave)


def huella_canonica(payload):
    filas = sorted(
        json.dumps(
            fila,
            sort_keys=True,
            ensure_ascii=False,
            separators=(",", ":"),
        )
        for fila in payload
    )

    return hashlib.sha256(
        "\n".join(filas).encode("utf-8")
    ).hexdigest()


def buscar_equivalente(huella):
    archivos = sorted(
        (
            ruta
            for ruta in OUT.glob("registro_*.json")
            if not ruta.name.endswith(".metadata.json")
        ),
        key=lambda p: p.stem.removeprefix("registro_").removesuffix("Z").ljust(21, "0"),
        reverse=True,
    )

    if not archivos:
        return None

    ruta = archivos[0]
    registros = json.loads(ruta.read_text(encoding="utf-8"))

    if huella_canonica(registros) == huella:
        return ruta

    return None

def guardar_captura(payload, status, content_type):
    validar_payload(payload)

    OUT.mkdir(parents=True, exist_ok=True)

    stamp = datetime.now(UTC).strftime(
        "%Y%m%dT%H%M%S%fZ"
    )

    huella = huella_canonica(payload)
    equivalente = buscar_equivalente(huella)

    if equivalente is None:
        ruta = OUT / f"registro_{stamp}.json"

        ruta.write_text(
            json.dumps(
                payload,
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )

        estado = "contenido_nuevo"

    else:
        ruta = equivalente
        estado = "sin_cambios"

    metadata = {
        "source": "SNIIV Registro de Vivienda",
        "url": URL,
        "captured_at_utc": stamp,
        "http_status": status,
        "content_type": content_type,
        "records": len(payload),
        "estado_captura": estado,
        "archivo_datos": ruta.name,
        "sha256_archivo": hashlib.sha256(
            ruta.read_bytes()
        ).hexdigest(),
        "sha256_canonico": huella,
        "validacion": "aprobada",
    }

    prefijo = (
        "registro"
        if equivalente is None
        else "consulta"
    )

    meta = OUT / f"{prefijo}_{stamp}.metadata.json"

    meta.write_text(
        json.dumps(
            metadata,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    print(f"Estado: {estado}")
    print(f"Archivo: {ruta}")
    print(f"Registros: {len(payload)}")
    print(f"Metadatos: {meta}")

    return metadata


def main():
    with crear_sesion() as sesion:
        respuesta = sesion.get(
            URL,
            headers={"User-Agent": UA},
            timeout=(15, 60),
        )

        respuesta.raise_for_status()

        guardar_captura(
            respuesta.json(),
            respuesta.status_code,
            respuesta.headers.get("Content-Type"),
        )


if __name__ == "__main__":
    main()
