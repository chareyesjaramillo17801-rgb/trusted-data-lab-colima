FROM node:24-bookworm-slim AS frontend-build
WORKDIR /src
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build

FROM python:3.11-slim AS api-base
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
COPY api/requirements.txt api/requirements.txt
RUN pip install --no-cache-dir -r api/requirements.txt && useradd --system --no-create-home habitat

FROM api-base AS data-build
ENV MKL_NUM_THREADS=1
RUN pip install --no-cache-dir "pandera[pandas]>=0.20,<1" "statsmodels>=0.14,<0.16" python-calamine==0.10.0
COPY pipeline/ pipeline/
COPY data/bronce/ data/bronce/
RUN python -m pipeline.ejecutar && python -m pipeline.ejecutar_analisis

FROM api-base
COPY api/main.py api/hosting.py api/
COPY --from=frontend-build /src/dist frontend/dist/
COPY --from=data-build /app/data data/
COPY data/oro/municipios_colima.geojson data/oro/municipios_colima.geojson
COPY data/publicacion/e3/ data/publicacion/e3/
COPY resultados/ resultados/
COPY docs/E3/datasheet.md docs/E3/datasheet.md
COPY docs/E3/calidad/RESPUESTA_AUDITORIA.md docs/E3/calidad/SOLICITUD_SELLO_TDL.md docs/E3/calidad/
COPY docs/E3/estadistica/ANALISIS_MULTIVARIADO.md docs/E3/estadistica/
USER habitat
EXPOSE 10000
CMD ["sh", "-c", "exec uvicorn api.hosting:app --host 0.0.0.0 --port ${PORT:-10000}"]
