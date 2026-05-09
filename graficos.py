# ==========================================================
# CREACIÓN DE GRÁFICOS
# ==========================================================

import pandas as pd
import plotly.express as px

from data_loader import mortalidad

# ==========================================================
# MAPA
# ==========================================================

def mapa_departamentos():

    departamentos = mortalidad.groupby(
        "COD_DEPARTAMENTO"
    ).size().reset_index(name="TOTAL")

    fig = px.bar(

        departamentos,

        x="COD_DEPARTAMENTO",

        y="TOTAL",

        title="Total de Muertes por Departamento"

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

        title="Muertes por Mes"

    )

    return fig

# ==========================================================
# BARRAS - HOMICIDIOS
# ==========================================================

def grafico_homicidios():

    homicidios = mortalidad[
        mortalidad["COD_MUERTE"].astype(str).str.startswith("X95")
    ]

    ciudades = homicidios.groupby(
        "COD_MUNICIPIO"
    ).size().reset_index(name="TOTAL")

    ciudades = ciudades.sort_values(
        by="TOTAL",
        ascending=False
    ).head(5)

    fig = px.bar(

        ciudades,

        x="COD_MUNICIPIO",

        y="TOTAL",

        title="5 Ciudades Más Violentas"

    )

    return fig

# ==========================================================
# PIE CHART
# ==========================================================

def grafico_pie():

    ciudades = mortalidad.groupby(
        "COD_MUNICIPIO"
    ).size().reset_index(name="TOTAL")

    ciudades = ciudades.sort_values(
        by="TOTAL"
    ).head(10)

    fig = px.pie(

        ciudades,

        names="COD_MUNICIPIO",

        values="TOTAL",

        title="10 Ciudades con Menor Mortalidad"

    )

    return fig

# ==========================================================
# TABLA PRINCIPALES CAUSAS
# ==========================================================

def tabla_causas():

    tabla = mortalidad.groupby(
        "COD_MUERTE"
    ).size().reset_index(name="TOTAL")

    tabla = tabla.sort_values(
        by="TOTAL",
        ascending=False
    ).head(10)

    return tabla

# ==========================================================
# BARRAS APILADAS
# ==========================================================

def barras_apiladas():

    sexo = mortalidad.groupby(
        ["COD_DEPARTAMENTO", "SEXO_NOMBRE"]
    ).size().reset_index(name="TOTAL")

    fig = px.bar(

        sexo,

        x="COD_DEPARTAMENTO",

        y="TOTAL",

        color="SEXO_NOMBRE",

        barmode="stack",

        title="Muertes por Sexo y Departamento"

    )

    return fig

# ==========================================================
# HISTOGRAMA
# ==========================================================

def histograma_edades():

    edades = mortalidad.groupby(
        "GRUPO_EDAD_NOMBRE"
    ).size().reset_index(name="TOTAL")

    fig = px.bar(

        edades,

        x="GRUPO_EDAD_NOMBRE",

        y="TOTAL",

        title="Distribución por Grupo de Edad"

    )

    return fig