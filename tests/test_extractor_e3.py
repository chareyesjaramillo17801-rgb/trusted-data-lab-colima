"""Pruebas del extractor optimizado SNIIV."""

import copy
import json
from pathlib import Path

import pytest

from extractores import registro_sniiv as extractor

ROOT = Path(__file__).resolve().parents[1]

FUENTE = (
    ROOT / "data/bronce/sniiv_registro/"
    "registro_20261127T215744Z.json"
)


@pytest.fixture
def payload():
    return json.loads(
        FUENTE.read_text(encoding="utf-8")
    )


@pytest.fixture
def salida(tmp_path, monkeypatch):
    monkeypatch.setattr(extractor, "OUT", tmp_path)
    return tmp_path


def test_captura_nueva(payload, salida):
    resultado = extractor.guardar_captura(
        payload, 200, "application/json"
    )

    assert resultado["estado_captura"] == "contenido_nuevo"
    assert resultado["records"] == 2140
    assert len(list(salida.glob("registro_*.json"))) == 2


def test_captura_repetida(payload, salida):
    primera = extractor.guardar_captura(
        payload, 200, "application/json"
    )

    segunda = extractor.guardar_captura(
        payload, 200, "application/json"
    )

    assert segunda["estado_captura"] == "sin_cambios"

    assert (
        primera["archivo_datos"]
        == segunda["archivo_datos"]
    )

    datos = [
        ruta for ruta in salida.glob("*.json")
        if not ruta.name.endswith(".metadata.json")
    ]

    assert len(datos) == 1
    assert len(list(salida.glob("*.metadata.json"))) == 2


def test_orden_no_altera_huella(payload):
    assert extractor.huella_canonica(
        payload
    ) == extractor.huella_canonica(
        list(reversed(payload))
    )


def test_cambio_real(payload, salida):
    extractor.guardar_captura(
        payload, 200, "application/json"
    )

    modificado = copy.deepcopy(payload)
    modificado[0]["viviendas"] += 1

    resultado = extractor.guardar_captura(
        modificado, 200, "application/json"
    )

    assert resultado["estado_captura"] == "contenido_nuevo"


def test_rechaza_respuesta_vacia(salida):
    with pytest.raises(ValueError):
        extractor.guardar_captura(
            [], 200, "application/json"
        )

    assert not list(salida.iterdir())


def test_rechaza_duplicados(payload, salida):
    with pytest.raises(ValueError, match="duplicada"):
        extractor.guardar_captura(
            payload + [payload[0]],
            200,
            "application/json",
        )

    assert not list(salida.iterdir())


def test_rechaza_campos_ausentes(payload, salida):
    modificado = copy.deepcopy(payload)
    del modificado[0]["municipio"]

    with pytest.raises(ValueError, match="ausentes"):
        extractor.guardar_captura(
            modificado, 200, "application/json"
        )

    assert not list(salida.iterdir())


def test_rechaza_viviendas_negativas(payload, salida):
    modificado = copy.deepcopy(payload)
    modificado[0]["viviendas"] = -1

    with pytest.raises(ValueError, match="invalida"):
        extractor.guardar_captura(
            modificado, 200, "application/json"
        )

    assert not list(salida.iterdir())


def test_configuracion_reintentos():
    with extractor.crear_sesion() as sesion:
        retry = sesion.get_adapter(
            extractor.URL
        ).max_retries

        assert retry.total == 3
        assert 429 in retry.status_forcelist
        assert 503 in retry.status_forcelist
        assert retry.respect_retry_after_header


def test_recuperacion_http_503(payload, salida, monkeypatch):
    from http.server import BaseHTTPRequestHandler, HTTPServer
    from threading import Thread

    from urllib3.util.retry import Retry

    intentos = []

    class Servidor(BaseHTTPRequestHandler):
        def do_GET(self):
            intentos.append(1)

            if len(intentos) <= 2:
                self.send_response(503)
                self.end_headers()
                return

            contenido = json.dumps(payload).encode("utf-8")

            self.send_response(200)
            self.send_header(
                "Content-Type", "application/json"
            )
            self.send_header(
                "Content-Length", str(len(contenido))
            )
            self.end_headers()
            self.wfile.write(contenido)

    servidor = HTTPServer(("127.0.0.1", 0), Servidor)

    hilo = Thread(
        target=servidor.serve_forever,
        daemon=True,
    )

    hilo.start()

    try:
        monkeypatch.setattr(
            Retry, "sleep", lambda self, response=None: None
        )

        with extractor.crear_sesion() as sesion:
            sesion.mount(
                "http://",
                sesion.get_adapter(extractor.URL),
            )

            respuesta = sesion.get(
                f"http://127.0.0.1:{servidor.server_port}",
                timeout=5,
            )

            respuesta.raise_for_status()

        resultado = extractor.guardar_captura(
            respuesta.json(),
            respuesta.status_code,
            respuesta.headers.get("Content-Type"),
        )

        assert len(intentos) == 3
        assert resultado["records"] == 2140
        assert resultado["validacion"] == "aprobada"

    finally:
        servidor.shutdown()
        servidor.server_close()
        hilo.join(timeout=5)


def test_rechaza_tipo_de_registro_invalido(salida):
    with pytest.raises(TypeError):
        extractor.guardar_captura(
            ["registro incorrecto"],
            200,
            "application/json",
        )

    assert not list(salida.iterdir())


def test_retorno_a_contenido_historico(payload, salida):
    original = extractor.guardar_captura(
        payload, 200, "application/json"
    )

    modificado = [dict(fila) for fila in payload]
    modificado[0]["viviendas"] += 1

    segunda = extractor.guardar_captura(
        modificado, 200, "application/json"
    )

    restaurada = extractor.guardar_captura(
        payload, 200, "application/json"
    )

    assert original["estado_captura"] == "contenido_nuevo"
    assert segunda["estado_captura"] == "contenido_nuevo"
    assert restaurada["estado_captura"] == "contenido_nuevo"

    assert restaurada["archivo_datos"] != original["archivo_datos"]
    assert restaurada["archivo_datos"] != segunda["archivo_datos"]

    assert restaurada["sha256_canonico"] == original["sha256_canonico"]

    repetida = extractor.guardar_captura(
        payload, 200, "application/json"
    )

    assert repetida["estado_captura"] == "sin_cambios"
    assert repetida["archivo_datos"] == restaurada["archivo_datos"]
