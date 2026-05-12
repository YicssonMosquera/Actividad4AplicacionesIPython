# ==========================================================
# ARCHIVO PRINCIPAL DE LA APLICACIÓN
# ==========================================================

from dash import Dash, html, dcc
from dash.dash_table import DataTable
import os

from graficos import (
    mapa_departamentos,
    grafico_lineas,
    grafico_homicidios,
    grafico_pie,
    tabla_causas,
    barras_apiladas,
    histograma_edades
)

# ==========================================================
# CREACIÓN DE LA APLICACIÓN
# ==========================================================

app = Dash(__name__)

server = app.server

# ==========================================================
# INTERFAZ PRINCIPAL
# ==========================================================

app.layout = html.Div([

    html.H1(
        "Dashboard Mortalidad en Colombia" \
        "- Elaborado por: Victor Lopez y Yicsson Mosquera"
        "- Maestria en Inteligencia Artificial - Universidad de la Salle-  Aplicaciones 1",
        
        style={
            "textAlign": "center"
        }
    ),

    # ======================================================
    # MAPA
    # ======================================================

    dcc.Graph(
        figure=mapa_departamentos()
    ),

    # ======================================================
    # GRÁFICO DE LÍNEAS
    # ======================================================

    dcc.Graph(
        figure=grafico_lineas()
    ),

    # ======================================================
    # GRÁFICO DE BARRAS
    # ======================================================

    dcc.Graph(
        figure=grafico_homicidios()
    ),

    # ======================================================
    # GRÁFICO CIRCULAR
    # ======================================================

    dcc.Graph(
        figure=grafico_pie()
    ),

    # ======================================================
    # TABLA
    # ======================================================

    html.H2(
        "10 Principales Causas de Muerte"
    ),

    DataTable(

        columns=[
            {
                "name": i,
                "id": i
            }
            for i in tabla_causas().columns
        ],

        data=tabla_causas().to_dict("records"),

        style_table={
            "overflowX": "auto"
        },

        style_cell={
            "textAlign": "left"
        }

    ),

    # ======================================================
    # BARRAS APILADAS
    # ======================================================

    dcc.Graph(
        figure=barras_apiladas()
    ),

    # ======================================================
    # HISTOGRAMA
    # ======================================================

    dcc.Graph(
        figure=histograma_edades()
    )

])

# ==========================================================
# EJECUCIÓN
# ==========================================================

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8050))  # Render asigna el puerto
    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
