# Observatorio Inmobiliario de Colima · React

La aplicación React consulta FastAPI en el mismo origen por medio del proxy de Vite. FastAPI lee exclusivamente productos permitidos. El monitor nunca dispara capturas ni ejecuta el pipeline.

## Arranque desde un clon limpio

Usa Python 3.11 en Linux (o WSL) y Node.js 24 con npm. Ejecuta los comandos desde la raíz del clon. Conserva los archivos versionados de Bronce y de la publicación E3. La preparación escribe productos locales regenerables en Plata, Cuarentena y Oro.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-e3.txt -r api/requirements.txt
python -m pipeline.ejecutar
python -m pipeline.ejecutar_analisis
npm --prefix frontend ci
```

El primer módulo valida las fuentes versionadas, aplica la puerta de calidad y escribe Plata, Cuarentena y Oro. El segundo genera diagnósticos, pronósticos, comparación de modelos y linaje analítico. Si ejecutas la suite histórica, restaura ese linaje después con `python -m pipeline.linaje_analitico_e2`, igual que el workflow de calidad.

En una terminal con el entorno Python activado, inicia FastAPI.

```bash
python -m uvicorn api.main:app --host 127.0.0.1 --port 8000
```

En otra terminal, inicia React.

```bash
npm --prefix frontend run dev -- --host 127.0.0.1
```

Abre [el portal local](http://127.0.0.1:5173). En **Periodo de referencia**, cambia del corte histórico al operativo y comprueba que ambos cargan. En el Centro Técnico, confirma que **Monitor** muestra el procesamiento de Oro y que **Modelos** muestra las comparaciones generadas. Ambos cortes también se pueden comprobar mediante solicitudes HTTP.

```bash
curl --fail --silent -o /dev/null 'http://127.0.0.1:8000/api/recursos/registros?corte=historico'
curl --fail --silent -o /dev/null 'http://127.0.0.1:8000/api/recursos/registros?corte=operativo'
curl --fail --silent -o /dev/null 'http://127.0.0.1:8000/api/recursos/pronosticos?corte=operativo'
```

Streamlit conserva su arranque independiente con `python -m streamlit run dashboard/app.py` y las dependencias de `requirements-dashboard.txt`.

## Inventario de datos y paridad

| Vista | Archivos y comportamiento |
|---|---|
| Inicio, mercado y hallazgos | CSV de viviendas registradas e índice SHF de `data/publicacion/e3`. Los totales y variaciones son agregaciones de presentación. El tercer hallazgo usa los descriptivos MANOVA archivados. |
| Territorio | GeoJSON INEGI de Oro. Filtros de año, indicador y municipio. Leaflet permite seleccionar polígonos, acercarse y alternar calles y satélite. Las teselas de fondo necesitan conexión. |
| Segmentos, pronósticos y diagnósticos E1 | Leen exclusivamente los productos existentes de Plata y Oro. Cuando el clon carece de ellos, la interfaz lo indica. La ficha E1 conserva las métricas de evaluación y advertencias. |
| Estadística E2 y optimización | CSV experimentales archivados, mapas de calor de matrices E3 y benchmark original. |
| PCA y MANOVA | Puntuaciones, filtros por municipio, año inicial y trimestre, tablas, diagnósticos y gráficas originales de E3. Las interpretaciones de los seis componentes enlazan al informe original. |
| Calidad y auditoría | Cobertura, disponibilidad, completitud y documentación de criterios del Sello TDL. Las cifras se identifican como históricas. |
| Monitor | Metadatos Bronce y reporte de calidad Oro local. Distingue consulta de captura y procesamiento. Si el reporte falta, muestra ausencia de evidencia local. |
| Descargas | Archivos originales, manifiesto, diccionario y licencia de la publicación E3. |

## Portal comercial y centro técnico

**TDL Habitat** es la entrada comercial. Incluye resumen ejecutivo, panorama, explorador, comparador de municipios, perspectivas, hallazgos, descargas y explicación de fuentes. **Abrir centro técnico** da acceso a estadística, modelos, monitor, auditoría y evidencia. Esta separación es de navegación y los mismos servicios locales atienden ambos espacios.

El selector **Periodo de referencia** se aplica al resumen, panorama, explorador y comparador. El corte histórico consulta CSV de la publicación E3. El último procesamiento consulta sus Parquet de Oro y permite ver segmentos de Plata cuando el producto está disponible. La sección de perspectivas presenta el contexto histórico SHF y las proyecciones existentes, con su horizonte original. Las conclusiones comerciales y el análisis multivariado E3 conservan el alcance histórico. Si falta un producto operativo, se muestra el estado de indisponibilidad. El monitor distingue la última consulta, la última captura con su archivo asociado y el procesamiento.

El fondo cartográfico es opcional. **Solo límites INEGI** conserva los polígonos y los indicadores si el proveedor de calles o satélite no responde. El resumen ejecutivo se puede imprimir o guardar en PDF con el navegador.

## Verificar

```powershell
npm --prefix frontend run check
npm --prefix frontend run build
python -m pip install -r api/requirements-test.txt
python -m unittest api.test_api -v
```

Para verificar el navegador, instala Playwright y Chromium en una ubicación de pruebas separada y deja ambos servicios en ejecución. La prueba visita las rutas del portal y del Centro Técnico, realiza interacciones y genera capturas en la ubicación indicada.

```bash
pruebas_tdl="$(mktemp -d)"
npm install --prefix "$pruebas_tdl" playwright
"$pruebas_tdl/node_modules/.bin/playwright" install chromium
TDL_PLAYWRIGHT="$pruebas_tdl/node_modules/playwright" \
  TDL_CAPTURE_OUTPUT="$pruebas_tdl/capturas" \
  node frontend/verificar-navegador.cjs
```

Si Linux requiere bibliotecas adicionales para Chromium, consulta la salida del instalador. `TDL_EDGE` permite usar un ejecutable Edge instalado y `TDL_WEB` cambia la URL de prueba.

## Despliegue propuesto

Para una revisión de bajo costo, Cloudflare Pages puede servir `frontend/dist` y un servicio Python en Render puede ejecutar FastAPI con los productos ya publicados incluidos en el despliegue. Habría que configurar rutas SPA y un proxy del mismo origen para `/api`. Render Free suspende el servicio tras 15 minutos sin tráfico y el almacenamiento local es efímero. Para el Demo Day, la ejecución local evita ese arranque en frío. Condiciones consultadas el 2 de diciembre de 2026. [Cloudflare Pages](https://developers.cloudflare.com/pages/platform/limits/) · [Render Free](https://render.com/docs/free)
