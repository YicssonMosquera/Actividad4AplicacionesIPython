# ==========================================================
# IMPORTACIÓN DE LIBRERÍAS
# ==========================================================

import json
import pandas as pd
import plotly.express as px

from data_loader import (
    mortalidad,
    codigos_muerte,
    divipola
)

# ==========================================================
# CARGAR GEOJSON DE COLOMBIA
# ==========================================================

with open(
    "data/colombia.geo.json",
    encoding="utf-8"
) as archivo:

    colombia_geojson = json.load(archivo)

# ==========================================================
# AJUSTAR FORMATOS
# ==========================================================

mortalidad["COD_DEPARTAMENTO"] = (
    mortalidad["COD_DEPARTAMENTO"]
    .astype(str)
    .str.zfill(2)
)

mortalidad["COD_MUNICIPIO"] = (
    mortalidad["COD_MUNICIPIO"]
    .astype(str)
    .str.zfill(5)
)

divipola["COD_DEPARTAMENTO"] = (
    divipola["COD_DEPARTAMENTO"]
    .astype(str)
    .str.zfill(2)
)

divipola["COD_MUNICIPIO"] = (
    divipola["COD_MUNICIPIO"]
    .astype(str)
    .str.zfill(5)
)

# ==========================================================
# MAPA DE MUERTES POR DEPARTAMENTO
# ==========================================================

def mapa_departamentos():

    departamentos = mortalidad.groupby(
        "COD_DEPARTAMENTO"
    ).size().reset_index(name="TOTAL")

    departamentos = departamentos.merge(

        divipola[
            [
                "COD_DEPARTAMENTO",
                "DEPARTAMENTO"
            ]
        ].drop_duplicates(),

        how="left",

        on="COD_DEPARTAMENTO"

    )

    fig = px.choropleth(

        departamentos,

        geojson=colombia_geojson,

        locations="COD_DEPARTAMENTO",

        featureidkey="properties.DPTO_CCDGO",

        color="TOTAL",

        hover_name="DEPARTAMENTO",

        color_continuous_scale="Reds",

        title="Distribución Total de Muertes por Departamento en Colombia - 2019"

    )

    fig.update_geos(

        fitbounds="locations",

        visible=False

    )

    return fig

# ==========================================================
# GRÁFICO DE LÍNEAS
# ==========================================================

def grafico_lineas():

    meses = mortalidad.groupby(
        "MES_NOMBRE"
    ).size().reset_index(name="TOTAL")

    orden = [

        "Enero",
        "Febrero",
        "Marzo",
        "Abril",
        "Mayo",
        "Junio",
        "Julio",
        "Agosto",
        "Septiembre",
        "Octubre",
        "Noviembre",
        "Diciembre"

    ]

    meses["MES_NOMBRE"] = pd.Categorical(

        meses["MES_NOMBRE"],

        categories=orden,

        ordered=True

    )

    meses = meses.sort_values(
        "MES_NOMBRE"
    )

    fig = px.line(

        meses,

        x="MES_NOMBRE",

        y="TOTAL",

        markers=True,

        title="Total de Muertes por Mes en Colombia"

    )

    return fig

# ==========================================================
# 5 CIUDADES MÁS VIOLENTAS
# ==========================================================

def grafico_homicidios():

    homicidios = mortalidad[

        mortalidad["COD_MUERTE"]
        .astype(str)
        .str.startswith("X95")

    ]

    ciudades = homicidios.groupby(
        "COD_MUNICIPIO"
    ).size().reset_index(name="TOTAL")

    ciudades = ciudades.merge(

        divipola[
            [
                "COD_MUNICIPIO",
                "MUNICIPIO"
            ]
        ].drop_duplicates(),

        how="left",

        on="COD_MUNICIPIO"

    )

    ciudades = ciudades.sort_values(

        by="TOTAL",

        ascending=False

    ).head(5)

    fig = px.bar(

        ciudades,

        x="MUNICIPIO",

        y="TOTAL",

        color="TOTAL",

        title="5 Ciudades Más Violentas de Colombia"

    )

    return fig

# ==========================================================
# GRÁFICO CIRCULAR
# ==========================================================

def grafico_pie():

    ciudades = mortalidad.groupby(
        "COD_MUNICIPIO"
    ).size().reset_index(name="TOTAL")

    ciudades = ciudades.merge(

        divipola[
            [
                "COD_MUNICIPIO",
                "MUNICIPIO"
            ]
        ].drop_duplicates(),

        how="left",

        on="COD_MUNICIPIO"

    )

    ciudades = ciudades.sort_values(

        by="TOTAL",

        ascending=True

    ).head(10)

    fig = px.pie(

        ciudades,

        names="MUNICIPIO",

        values="TOTAL",

        title="10 Ciudades con Menor Índice de Mortalidad"

    )

    return fig

# ==========================================================
# TABLA DE PRINCIPALES CAUSAS
# ==========================================================

def tabla_causas():

    tabla = mortalidad.groupby(
        "COD_MUERTE"
    ).size().reset_index(name="TOTAL")

    # ======================================================
    # AJUSTE COLUMNAS CATÁLOGO
    # ======================================================

    columnas = codigos_muerte.columns.tolist()

    codigo_columna = columnas[4]
    nombre_columna = columnas[5]
    codigos = codigos_muerte[[codigo_columna, nombre_columna]].copy()
    codigos = codigos_muerte.rename(columns={

        codigo_columna: "COD_MUERTE",
        nombre_columna: "NOMBRE_CAUSA"

    })

    tabla = tabla.merge(

        codigos,

        how="left",

        on="COD_MUERTE"

    )

    tabla = tabla.sort_values(

        by="TOTAL",

        ascending=False

    ).head(10)

    tabla = tabla[[

        "COD_MUERTE",
        "NOMBRE_CAUSA",
        "TOTAL"

    ]]

    return tabla

# ==========================================================
# BARRAS APILADAS POR SEXO
# ==========================================================

def barras_apiladas():

    sexo = mortalidad.groupby(

        [
            "COD_DEPARTAMENTO",
            "SEXO_NOMBRE"
        ]

    ).size().reset_index(name="TOTAL")

    sexo = sexo.merge(

        divipola[
            [
                "COD_DEPARTAMENTO",
                "DEPARTAMENTO"
            ]
        ].drop_duplicates(),

        how="left",

        on="COD_DEPARTAMENTO"

    )

    fig = px.bar(

        sexo,

        x="DEPARTAMENTO",

        y="TOTAL",

        color="SEXO_NOMBRE",

        barmode="stack",

        title="Comparación del Total de Muertes por Sexo en Cada Departamento"

    )

    return fig

# ==========================================================
# HISTOGRAMA / DISTRIBUCIÓN ETARIA
# ==========================================================

def histograma_edades():

    edades = mortalidad.groupby(
        "GRUPO_EDAD_NOMBRE"
    ).size().reset_index(name="TOTAL")

    orden = [

        "Mortalidad neonatal",
        "Mortalidad infantil",
        "Primera infancia",
        "Niñez",
        "Adolescencia",
        "Juventud",
        "Adultez temprana",
        "Adultez intermedia",
        "Vejez",
        "Longevidad",
        "Edad desconocida"

    ]

    edades["GRUPO_EDAD_NOMBRE"] = pd.Categorical(

        edades["GRUPO_EDAD_NOMBRE"],

        categories=orden,

        ordered=True

    )

    edades = edades.sort_values(
        "GRUPO_EDAD_NOMBRE"
    )

    fig = px.bar(

        edades,

        x="GRUPO_EDAD_NOMBRE",

        y="TOTAL",

        color="TOTAL",

        title="Distribución de Muertes por Grupo Etario"

    )

    return fig