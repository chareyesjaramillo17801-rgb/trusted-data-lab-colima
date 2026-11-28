"""Puerta de calidad: validación por fila y esquemas Pandera sobre aceptados."""
import pandas as pd
import pandera.pandas as pa

MESES = {m: i for i, m in enumerate(['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'], 1)}
MUNICIPIOS = {'Armería':'001','Colima':'002','Comala':'003','Coquimatlán':'004','Cuauhtémoc':'005','Ixtlahuacán':'006','Manzanillo':'007','Minatitlán':'008','Tecomán':'009','Villa de Álvarez':'010'}
COLUMNAS_SNIIV = ['año','mes','estado','municipio','segmento','viviendas','clave_municipio','clave_estado']
COLUMNAS_SHF = ['Consecutivo','Global','Estado','Municipio','Trimestre','Año','Indice']
ESQUEMA_SNIIV = pa.DataFrameSchema({
 'año':pa.Column(int,pa.Check.in_range(2010,2100)),
 'mes':pa.Column(str,pa.Check.isin(list(MESES))),
 'estado':pa.Column(str,pa.Check.eq('Colima')),
 'municipio':pa.Column(str,pa.Check.isin(list(MUNICIPIOS))),
 'segmento':pa.Column(str),
 'viviendas':pa.Column(int,pa.Check.ge(0)),
 'clave_municipio':pa.Column(str),
 'clave_estado':pa.Column(str,pa.Check.eq('06'))},strict=False,coerce=False)
ESQUEMA_SHF = pa.DataFrameSchema({
 'Año':pa.Column(int,pa.Check.in_range(2005,2100)),
 'Trimestre':pa.Column(int,pa.Check.in_range(1,4)),
 'Indice':pa.Column(float,pa.Check.gt(0)),
 'Estado':pa.Column(str,nullable=True),
 'Municipio':pa.Column(str,nullable=True)},strict=False,coerce=False)

def _partir(df, razones):
 motivos = razones.map(lambda x: '; '.join(x))
 malos = motivos.ne('')
 validos = df.loc[~malos].copy()
 rechazados = df.loc[malos].copy()
 rechazados['motivo_rechazo'] = motivos.loc[malos]
 return validos, rechazados


def _marcar(razones, mascara, motivo):
    """Agrega motivos únicamente a los registros defectuosos."""
    mascara = mascara.fillna(False).astype(bool)

    for errores in razones.loc[mascara]:
        errores.append(motivo)


def _entero_valido(serie, minimo, maximo=None):
    """Comprueba valores enteros, finitos y dentro del rango."""
    numero = pd.to_numeric(serie, errors="coerce")

    finito = numero.notna() & ~numero.isin(
        [float("inf"), float("-inf")]
    )

    seguro = numero.where(finito)
    valido = finito & seguro.mod(1).eq(0)
    valido &= seguro.ge(minimo)

    if maximo is not None:
        valido &= seguro.le(maximo)

    return valido.fillna(False)


def _razones(df):
    return pd.Series(
        [[] for _ in range(len(df))],
        index=df.index,
        dtype=object,
    )


def validar_sniiv(df):
    faltan = set(COLUMNAS_SNIIV) - set(df.columns)

    if faltan:
        raise ValueError(
            "Esquema SNIIV incompleto: " + str(sorted(faltan))
        )

    razones = _razones(df)

    _marcar(
        razones,
        ~_entero_valido(df["año"], 2010, 2100),
        "año inválido",
    )

    _marcar(
        razones,
        ~df["mes"].isin(MESES),
        "mes inválido",
    )

    _marcar(
        razones,
        ~df["estado"].eq("Colima").fillna(False),
        "estado inválido",
    )

    municipio_valido = df["municipio"].isin(MUNICIPIOS)

    _marcar(
        razones,
        ~municipio_valido,
        "municipio desconocido",
    )

    segmento = df["segmento"].astype("string")

    _marcar(
        razones,
        segmento.isna() | segmento.str.strip().eq(""),
        "segmento vacío",
    )

    _marcar(
        razones,
        ~_entero_valido(df["viviendas"], 0),
        "viviendas inválidas",
    )

    _marcar(
        razones,
        ~df["clave_estado"].eq("06").fillna(False),
        "clave estatal inválida",
    )

    clave_esperada = df["municipio"].map(MUNICIPIOS)
    clave_actual = df["clave_municipio"].astype("string")

    _marcar(
        razones,
        municipio_valido
        & ~clave_actual.eq(clave_esperada).fillna(False),
        "clave municipal incongruente",
    )

    claves = df[
        ["año", "mes", "clave_municipio", "segmento"]
    ].astype(str)

    _marcar(
        razones,
        claves.duplicated(keep="first"),
        "clave dimensional duplicada",
    )

    validos, rechazados = _partir(df, razones)

    if not validos.empty:
        for columna in ["año", "viviendas"]:
            validos[columna] = pd.to_numeric(
                validos[columna], errors="raise"
            ).astype("int64")

        ESQUEMA_SNIIV.validate(validos, lazy=True)

    return validos, rechazados


def validar_shf(df):
    faltan = set(COLUMNAS_SHF) - set(df.columns)

    if faltan:
        raise ValueError(
            "Esquema SHF incompleto: " + str(sorted(faltan))
        )

    razones = _razones(df)

    _marcar(
        razones,
        ~_entero_valido(df["Año"], 2005, 2100),
        "año inválido",
    )

    _marcar(
        razones,
        ~_entero_valido(df["Trimestre"], 1, 4),
        "trimestre inválido",
    )

    indice = pd.to_numeric(df["Indice"], errors="coerce")

    indice_valido = (
        indice.notna()
        & ~indice.isin([float("inf"), float("-inf")])
        & indice.gt(0)
    ).fillna(False)

    _marcar(
        razones,
        ~indice_valido,
        "índice inválido",
    )

    _marcar(
        razones,
        ~df["Estado"].eq("Colima").fillna(False),
        "estado fuera del alcance",
    )

    _marcar(
        razones,
        df["Municipio"].notna()
        & ~df["Municipio"].isin(MUNICIPIOS),
        "municipio desconocido",
    )

    _marcar(
        razones,
        df["Global"].notna(),
        "categoría Global inesperada para nivel estatal/municipal",
    )

    claves = df[
        ["Año", "Trimestre", "Municipio"]
    ].astype(str)

    _marcar(
        razones,
        claves.duplicated(keep="first"),
        "clave dimensional duplicada",
    )

    validos, rechazados = _partir(df, razones)

    if not validos.empty:
        for columna in ["Año", "Trimestre"]:
            validos[columna] = pd.to_numeric(
                validos[columna], errors="raise"
            ).astype("int64")

        validos["Indice"] = pd.to_numeric(
            validos["Indice"], errors="raise"
        ).astype("float64")

        ESQUEMA_SHF.validate(validos, lazy=True)

    return validos, rechazados
