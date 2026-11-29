"""Comparacion controlada del extractor SNIIV antes y despues de E3."""

import contextlib
import copy
import csv
import hashlib
import importlib.util
import io
import json
import statistics
import subprocess
import tempfile
import time
from datetime import UTC, datetime, timedelta
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from threading import Thread
from unittest.mock import patch

from extractores import registro_sniiv as actual

BASE = "6b53c73cc76119991445919b12223e5a9f084913"

ROOT = Path(__file__).resolve().parents[1]

FUENTE = (
    ROOT / "data/bronce/sniiv_registro/"
    "registro_20261127T215744Z.json"
)

SALIDA = ROOT / "resultados/calidad_e3"

HASH_ESPERADO = (
    "d147db5df6ae7ac835532b84d45041a315a21e50e897ba78e434b8b7cd5a4273"
)


def sha256(ruta):
    return hashlib.sha256(ruta.read_bytes()).hexdigest()


def cargar_anterior():
    codigo = subprocess.check_output(
        ["git", "show", f"{BASE}:extractores/registro_sniiv.py"],
        cwd=ROOT,
    )

    with tempfile.TemporaryDirectory() as temporal:
        archivo = Path(temporal) / "extractor_anterior.py"
        archivo.write_bytes(codigo)

        spec = importlib.util.spec_from_file_location(
            "extractor_anterior", archivo
        )

        assert spec is not None
        assert spec.loader is not None

        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)

    return modulo, hashlib.sha256(codigo).hexdigest()


class Reloj:
    instante = datetime(2026, 1, 1, tzinfo=UTC)

    @classmethod
    def now(cls, tz=None):
        cls.instante += timedelta(seconds=1)
        return cls.instante.astimezone(tz) if tz else cls.instante


class Servidor(BaseHTTPRequestHandler):
    def log_message(self, formato, *args):
        pass

    def do_GET(self):
        self.server.intentos += 1

        if self.server.intentos <= self.server.fallos:
            self.send_response(503)
            self.send_header("Retry-After", "0")
            self.end_headers()
            return

        contenido = self.server.contenido

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(contenido)))
        self.end_headers()
        self.wfile.write(contenido)


@contextlib.contextmanager
def servidor_local(payload, fallos=0):
    servidor = HTTPServer(("127.0.0.1", 0), Servidor)

    servidor.intentos = 0
    servidor.fallos = fallos
    servidor.contenido = json.dumps(
        payload, ensure_ascii=False
    ).encode("utf-8")

    hilo = Thread(target=servidor.serve_forever, daemon=True)
    hilo.start()

    try:
        yield servidor
    finally:
        servidor.shutdown()
        servidor.server_close()
        hilo.join(timeout=5)


def ejecutar(modulo, version, servidor, destino):
    url = f"http://127.0.0.1:{servidor.server_port}"

    with contextlib.ExitStack() as pila:
        pila.enter_context(patch.object(modulo, "OUT", destino))
        pila.enter_context(patch.object(modulo, "URL", url))
        pila.enter_context(patch.object(modulo, "datetime", Reloj))

        if version == "despues":
            crear_original = modulo.crear_sesion

            def crear_local():
                sesion = crear_original()
                sesion.mount(
                    "http://",
                    sesion.get_adapter("https://"),
                )
                return sesion

            pila.enter_context(
                patch.object(modulo, "crear_sesion", crear_local)
            )

        pila.enter_context(contextlib.redirect_stdout(io.StringIO()))

        inicio = time.perf_counter()
        error = ""

        try:
            modulo.main()
        # El benchmark registra cualquier fallo de cada version.
        except Exception as exc:  # noqa: BLE001
            error = type(exc).__name__

        duracion = time.perf_counter() - inicio

    return duracion, error


def archivos_datos(destino):
    return sorted(
        ruta for ruta in destino.glob("registro_*.json")
        if not ruta.name.endswith(".metadata.json")
    )


def inventario(destino):
    datos = archivos_datos(destino)
    metas = list(destino.glob("*.metadata.json"))

    return {
        "archivos_datos": len(datos),
        "archivos_metadata": len(metas),
        "bytes_datos": sum(p.stat().st_size for p in datos),
        "bytes_metadata": sum(p.stat().st_size for p in metas),
        "bytes_totales": sum(
            p.stat().st_size for p in datos + metas
        ),
    }


def verificar_integridad(destino, payload):
    huella = actual.huella_canonica(payload)

    for ruta in archivos_datos(destino):
        contenido = json.loads(ruta.read_text(encoding="utf-8"))
        assert len(contenido) == len(payload)
        assert actual.huella_canonica(contenido) == huella


def escribir_csv(ruta, filas):
    with ruta.open("w", encoding="utf-8-sig", newline="") as archivo:
        escritor = csv.DictWriter(
            archivo, fieldnames=list(filas[0])
        )
        escritor.writeheader()
        escritor.writerows(filas)


def principal():
    assert sha256(FUENTE) == HASH_ESPERADO

    payload = json.loads(FUENTE.read_text(encoding="utf-8"))
    assert len(payload) == 2140

    anterior, hash_anterior = cargar_anterior()

    versiones = {
        "antes": anterior,
        "despues": actual,
    }

    rendimiento = []
    resumen = []
    calidad = []
    confiabilidad = []

    with tempfile.TemporaryDirectory() as temporal:
        raiz = Path(temporal)

        destinos = {
            v: raiz / v for v in versiones
        }

        # Calentamiento independiente, excluido de las mediciones.
        with servidor_local(payload) as servidor:
            for version, modulo in versiones.items():
                _, error = ejecutar(
                    modulo, version, servidor,
                    raiz / f"calentamiento_{version}",
                )
                assert not error

        # 20 pares alternados para reducir sesgos de orden.
        with servidor_local(payload) as servidor:
            for ciclo in range(1, 21):
                orden = (
                    ["antes", "despues"]
                    if ciclo % 2 else ["despues", "antes"]
                )

                for version in orden:
                    segundos, error = ejecutar(
                        versiones[version],
                        version,
                        servidor,
                        destinos[version],
                    )

                    rendimiento.append({
                        "ciclo": ciclo,
                        "version": version,
                        "segundos": segundos,
                        "error": error,
                    })

            assert servidor.intentos == 40

        for version, destino in destinos.items():
            filas = [
                f for f in rendimiento
                if f["version"] == version
            ]

            tiempos = [f["segundos"] for f in filas]

            verificar_integridad(destino, payload)

            resumen.append({
                "version": version,
                "consultas": len(filas),
                "exitos": sum(not f["error"] for f in filas),
                "errores": sum(bool(f["error"]) for f in filas),
                "tiempo_medio_s": statistics.mean(tiempos),
                "mediana_s": statistics.median(tiempos),
                **inventario(destino),
            })

        assert resumen[0]["archivos_datos"] == 20
        assert resumen[1]["archivos_datos"] == 1

        for fila in resumen:
            assert fila["archivos_metadata"] == 20
            assert fila["exitos"] == 20

        # Cinco escenarios invalidos.
        negativo = copy.deepcopy(payload)
        negativo[0]["viviendas"] = -1

        incompleto = copy.deepcopy(payload)
        del incompleto[0]["municipio"]

        estado = copy.deepcopy(payload)
        estado[0]["clave_estado"] = "99"

        casos = {
            "respuesta_vacia": [],
            "campo_ausente": incompleto,
            "viviendas_negativas": negativo,
            "clave_duplicada": payload + [payload[0]],
            "estado_incorrecto": estado,
        }

        for caso, datos in casos.items():
            for version, modulo in versiones.items():
                destino = raiz / f"{caso}_{version}"

                with servidor_local(datos) as servidor:
                    _, error = ejecutar(
                        modulo, version, servidor, destino
                    )

                cantidad = len(archivos_datos(destino))

                calidad.append({
                    "caso": caso,
                    "version": version,
                    "error": error,
                    "archivos_invalidos_guardados": cantidad,
                    "rechazo_correcto": bool(error) and cantidad == 0,
                })

        # Recuperacion HTTP con dos fallos y posterior exito.
        for version, modulo in versiones.items():
            destino = raiz / f"http_{version}"

            with servidor_local(payload, fallos=2) as servidor:
                segundos, error = ejecutar(
                    modulo, version, servidor, destino
                )

                confiabilidad.append({
                    "version": version,
                    "intentos_http": servidor.intentos,
                    "recuperado": not error,
                    "error": error,
                    "segundos": segundos,
                    "archivos_datos": len(archivos_datos(destino)),
                })

            verificar_integridad(destino, payload)

    assert sum(
        f["rechazo_correcto"]
        for f in calidad if f["version"] == "despues"
    ) == 5

    assert not confiabilidad[0]["recuperado"]
    assert confiabilidad[1]["recuperado"]
    assert confiabilidad[1]["intentos_http"] == 3

    assert sha256(FUENTE) == HASH_ESPERADO

    SALIDA.mkdir(parents=True, exist_ok=True)

    escribir_csv(
        SALIDA / "benchmark_extractor_e3.csv", rendimiento
    )
    escribir_csv(
        SALIDA / "resumen_extractor_e3.csv", resumen
    )
    escribir_csv(
        SALIDA / "calidad_extractor_e3.csv", calidad
    )
    escribir_csv(
        SALIDA / "confiabilidad_extractor_e3.csv", confiabilidad
    )

    antes, despues = resumen

    def reduccion(campo):
        return 100 * (1 - despues[campo] / antes[campo])

    resultado = {
        "ejecutado_utc": datetime.now(UTC).isoformat(),
        "commit_base": BASE,
        "sha256_extractor_anterior": hash_anterior,
        "sha256_extractor_actual": sha256(Path(actual.__file__)),
        "sha256_fuente": HASH_ESPERADO,
        "registros_por_respuesta": len(payload),
        "entorno": "HTTP local controlado; sin solicitudes a SNIIV",
        "resumen": resumen,
        "reduccion_archivos_datos_pct": reduccion("archivos_datos"),
        "reduccion_bytes_datos_pct": reduccion("bytes_datos"),
        "reduccion_bytes_totales_pct": reduccion("bytes_totales"),
        "reduccion_tiempo_pct": reduccion("tiempo_medio_s"),
        "calidad": calidad,
        "confiabilidad": confiabilidad,
        "fuente_original_intacta": True,
    }

    (SALIDA / "benchmark_extractor_e3.json").write_text(
        json.dumps(resultado, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print(json.dumps(resultado, indent=2, ensure_ascii=False))
    print("EXPERIMENTO COMPARATIVO COMPLETADO")


if __name__ == "__main__":
    principal()
