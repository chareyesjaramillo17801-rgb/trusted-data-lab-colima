# Demo en vivo y contingencia



Arrancar ambos servicios según el reporte técnico en una copia aislada. Tener abierto el monitor antes de consultar. En la raíz, con el entorno activado, ejecutar en orden:

```bash
python -m extractores.registro_sniiv
python -m extractores.validar_shf
python -m extractores.validar_registro
python -m pipeline.ejecutar
python -m pipeline.ejecutar_analisis
```

Verificar el éxito de cada comando antes de ejecutar el siguiente. Mostrar archivo o deduplicación, conteo de válidos y cuarentena, fecha de procesamiento, periodo real y cambio de corte. El monitor consulta cada 30 segundos. Si falla la fuente o excede el tiempo disponible, explicar el fallo, mostrar el metadato del ensayo anterior y continuar con Streamlit o con el corte histórico rotulado como tal. La [evidencia del ensayo](evidencias/flujo-resumen.md) conserva valores anteriores, intermedios y posteriores.


## Contingencia exigida por el profesor

El [video de contingencia](plan-b-evidencia.mp4) contiene una toma continua del Monitor y de la salida real de la terminal durante una ejecución en la copia aislada. Incluye la consulta institucional, la respuesta sin cambios, la validación, el procesamiento y el estado resultante del tablero. El montaje documental previo de 45 segundos se conserva separado de la selección final. El video de portafolio es otro material.

Si falla la demostración frente al jurado, presentar el video de contingencia. La consigna indica que se aplica la mitad de la puntuación de demo en ese caso. Streamlit es el respaldo funcional del tablero.