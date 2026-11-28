"""Diccionario ampliado de productos Oro."""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

DESCRIPCIONES = {
    "municipio": "Municipio al que corresponde la observacion",
    "modelo": "Modelo estadistico utilizado",
    "periodos_entrenamiento": "Cantidad de periodos de entrenamiento",
    "periodos_prueba": "Cantidad de periodos de evaluacion",
    "mae": "Error absoluto medio",
    "rmse": "Raiz del error cuadratico medio",
    "mape": "Error porcentual absoluto medio",
    "error": "Mensaje de error cuando falla un modelo",
    "ids_bronce_entrenamiento": "Identificadores Bronce del entrenamiento",
    "ids_bronce_prueba": "Identificadores Bronce de la evaluacion",
    "origen_bronce": "Archivo de procedencia de los datos",
    "sha256_bronce": "Huella SHA-256 del archivo fuente",
    "fecha_ingesta_utc": "Fecha de ingesta o referencia temporal disponible",
    "metodo_fecha_ingesta": "Metodo utilizado para obtener la fecha de ingesta",
    "cantidad_registros_shf": "Cantidad de registros SHF asociados",
    "tipo_linaje": "Tipo de relacion de procedencia",
    "año": "Anio calendario de la observacion",
    "trimestre": "Trimestre calendario entre 1 y 4",
    "viviendas": "Cantidad de registros de vivienda SNIIV",
    "ids_filas_bronce": "Identificadores de filas fuente agregadas",
    "id_registro_oro": "Identificador del registro derivado",
    "indice_shf": "Indice SHF de precios de vivienda en puntos",
    "id_fila_bronce": "Identificador de fila en la fuente Bronce",
    "modelo_elegido": "Modelo seleccionado para el pronostico",
    "mae_validacion": "Error absoluto medio de validacion",
    "observaciones": "Cantidad de observaciones analizadas",
    "adf_p_nivel": "Valor p de ADF sobre la serie original",
    "adf_p_primera_diferencia": "Valor p de ADF sobre primeras diferencias",
    "ljung_box_p_residuos": "Valor p de Ljung-Box sobre residuos",
    "descomposicion_tendencia_final": "Valor final de la tendencia estimada",
    "descomposicion_estacional_ultimo": "Ultimo componente estacional estimado",
    "residuos_desviacion": "Desviacion estandar de residuos",
    "consecutivo": "Identificador consecutivo de la fuente SHF",
    "global": "Campo original SHF de alcance global",
    "estado": "Entidad federativa",
    "indice": "Indice SHF de precios de vivienda en puntos",
    "nivel_geografico": "Nivel geografico de la observacion",
    "fecha": "Fecha de referencia del periodo",
    "periodo": "Periodo temporal del pronostico",
    "pronostico": "Valor futuro estimado del indice SHF",
    "banda_inferior_aproximada": "Limite inferior aproximado del pronostico",
    "banda_superior_aproximada": "Limite superior aproximado del pronostico",
    "metodo_banda": "Metodo de construccion de la banda",
    "origenes_backtesting": "Cantidad de origenes de evaluacion retrospectiva",
    "mes": "Mes registrado por la fuente",
    "segmento": "Segmento habitacional de la fuente SNIIV",
    "clave_municipio": "Clave geografica del municipio",
    "clave_estado": "Clave geografica de la entidad",
    "mes_numero": "Numero de mes entre 1 y 12",
    "viviendas_zscore": "Cantidad de viviendas estandarizada",
    "viviendas_minmax": "Cantidad de viviendas escalada mediante Min-Max",
    "banda_viviendas": "Categoria derivada de la cantidad de viviendas",
    "anio_trimestre": "Identificador combinado de anio y trimestre",
    "atipico_iqr_global": "Indicador de valor atipico mediante IQR global",
}

PRODUCTOS = [
    "comparacion_modelos.csv",
    "comparacion_municipal.parquet",
    "diagnostico_ampliado.csv",
    "indice_shf_colima.parquet",
    "pronosticos_exploratorios.csv",
    "registros_trimestrales.parquet",
    "variables_analiticas_sniiv.parquet",
]


def describir(campo):
    clave = campo.lower()

    if clave in DESCRIPCIONES:
        return DESCRIPCIONES[clave]

    for fuente in ("sniiv", "shf"):
        sufijo = "_" + fuente

        if clave.endswith(sufijo):
            base = clave.removesuffix(sufijo)
            if base in DESCRIPCIONES:
                return DESCRIPCIONES[base] + " - fuente " + fuente.upper()

    raise ValueError(f"Campo sin descripcion: {campo}")


def principal():
    registros = []

    for producto in PRODUCTOS:
        ruta = ROOT / "data/oro" / producto

        if ruta.suffix == ".parquet":
            tabla = pd.read_parquet(ruta)
        else:
            tabla = pd.read_csv(ruta)

        for campo in tabla.columns:
            registros.append({
                "producto": producto,
                "campo": campo,
                "tipo_observado": str(tabla[campo].dtype),
                "descripcion": describir(campo),
                "registros": len(tabla),
                "nulos": int(tabla[campo].isna().sum()),
            })

    diccionario = pd.DataFrame(registros)

    assert len(diccionario) == 113
    assert not diccionario.duplicated(
        ["producto", "campo"]
    ).any()

    salida = ROOT / "resultados/calidad_e3"
    salida.mkdir(parents=True, exist_ok=True)

    diccionario.to_csv(
        salida / "diccionario_oro_ampliado.csv",
        index=False,
        encoding="utf-8-sig",
    )

    print("Productos:", diccionario["producto"].nunique())
    print("Campos documentados:", len(diccionario))
    print("Campos sin descripcion: 0")
    print("DICCIONARIO GENERADO")


if __name__ == "__main__":
    principal()
