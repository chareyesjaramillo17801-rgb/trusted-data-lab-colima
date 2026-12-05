import csv
import hashlib
import json
import unittest

from fastapi.testclient import TestClient

from api.main import ORO, PUBLIC, RESULTS, app


class ObservatoryTest(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_publication_totals_and_index(self):
        response = self.client.get("/api/recursos/registros")
        self.assertEqual(response.status_code, 200)
        rows = response.json()
        with (PUBLIC / "registros_trimestrales.csv").open(encoding="utf-8", newline="") as source:
            originals = list(csv.DictReader(source))
        self.assertEqual(len(rows), len(originals))
        self.assertEqual(sum(r["viviendas"] for r in rows), sum(int(r["viviendas"]) for r in originals))
        row = next(r for r in self.client.get("/api/recursos/shf").json()
                   if r["nivel_geografico"] == "estatal" and r["Año"] == 2026 and r["Trimestre"] == 2)
        self.assertEqual(row["Indice"], 215.22)

    def test_pca_and_geojson(self):
        source = RESULTS / "estadistica_e3" / "resumen_pca.json"
        response = self.client.get("/api/recursos/resumen_pca")
        self.assertEqual(response.json(), json.loads(source.read_text(encoding="utf-8")))
        self.assertEqual(len(self.client.get("/api/recursos/mapa").json()["features"]), 10)

    def test_download_bytes_and_read_only_routes(self):
        for line in (PUBLIC / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
            digest, name = line.split(maxsplit=1)
            if name == "README.md":
                continue
            response = self.client.get(f"/api/descargas/{name}")
            self.assertEqual(response.status_code, 200, name)
            self.assertEqual(hashlib.sha256(response.content).hexdigest(), digest, name)
        self.assertEqual(self.client.get("/api/recursos/.env").status_code, 404)
        self.assertEqual(self.client.post("/api/monitor").status_code, 405)

    def test_monitor_redacts_local_paths(self):
        response = self.client.get("/api/monitor")
        self.assertEqual(response.status_code, 200)
        self.assertNotIn("C:/Users/", response.text)
        self.assertNotIn("C:\\Users\\", response.text)

    def test_observation_period_uses_months_in_the_capture(self):
        response = self.client.get("/api/cobertura-temporal?corte=historico")
        self.assertEqual(response.status_code, 200)
        last = response.json()[-1]
        self.assertEqual(last, {"periodo": "2026-T3", "meses_observados": 2, "meses": ["julio", "agosto"]})
        self.assertEqual(self.client.get("/api/cobertura-temporal?corte=invalido").status_code, 422)

    def test_operational_products_and_mode_validation(self):
        self.assertEqual(self.client.get("/api/recursos/registros?corte=desconocido").status_code, 422)
        from pandas import read_parquet
        for resource, file in (("registros", "registros_trimestrales.parquet"), ("shf", "indice_shf_colima.parquet")):
            response = self.client.get(f"/api/recursos/{resource}?corte=operativo")
            if not (ORO / "reporte_calidad.json").is_file() or not (ORO / file).is_file():
                self.assertEqual(response.status_code, 404)
                continue
            self.assertEqual(response.status_code, 200)
            source = read_parquet(ORO / file)
            field = "viviendas" if resource == "registros" else "Indice"
            self.assertEqual([row[field] for row in response.json()], source[field].tolist())


if __name__ == "__main__":
    unittest.main()
