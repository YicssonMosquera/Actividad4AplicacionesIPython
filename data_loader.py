# ==========================================================
# IMPORTACIÓN DE LIBRERÍAS
# ==========================================================

import pandas as pd

# ==========================================================
# CARGA ARCHIVO PRINCIPAL DE MORTALIDAD
# ==========================================================

mortalidad = pd.read_excel(
    "data/Anexo1.NoFetal2019_CE_15-03-23.xlsx"
)

# ==========================================================
# CARGA CATÁLOGO DE CAUSAS DE MUERTE
# ==========================================================

codigos_muerte = pd.read_excel(
    "data/Anexo2.CodigosDeMuerte_CE_15-03-23.xlsx"
    
)

# ==========================================================
# MOSTRAR COLUMNAS REALES DEL ARCHIVO
# ==========================================================

print("\nCOLUMNAS ARCHIVO CAUSAS DE MUERTE:\n")

print(codigos_muerte.columns)
# ==========================================================
# CARGA DIVIPOLA
# ==========================================================

divipola = pd.read_excel(
    "data/Divipola_CE_.xlsx"
)

# ==========================================================
# NOMBRES DE LOS MESES
# ==========================================================

meses = {

    1: "Enero",
    2: "Febrero",
    3: "Marzo",
    4: "Abril",
    5: "Mayo",
    6: "Junio",
    7: "Julio",
    8: "Agosto",
    9: "Septiembre",
    10: "Octubre",
    11: "Noviembre",
    12: "Diciembre"

}

mortalidad["MES_NOMBRE"] = (
    mortalidad["MES"]
    .map(meses)
)

# ==========================================================
# NOMBRES SEXO
# ==========================================================

sexo = {

    1: "Hombre",
    2: "Mujer"

}

mortalidad["SEXO_NOMBRE"] = (
    mortalidad["SEXO"]
    .map(sexo)
)

# ==========================================================
# CLASIFICACIÓN GRUPOS ETARIOS
# ==========================================================

def clasificar_edad(valor):

    if 0 <= valor <= 4:
        return "Mortalidad neonatal"

    elif 5 <= valor <= 6:
        return "Mortalidad infantil"

    elif 7 <= valor <= 8:
        return "Primera infancia"

    elif 9 <= valor <= 10:
        return "Niñez"

    elif valor == 11:
        return "Adolescencia"

    elif 12 <= valor <= 13:
        return "Juventud"

    elif 14 <= valor <= 16:
        return "Adultez temprana"

    elif 17 <= valor <= 19:
        return "Adultez intermedia"

    elif 20 <= valor <= 24:
        return "Vejez"

    elif 25 <= valor <= 28:
        return "Longevidad"

    else:
        return "Edad desconocida"

mortalidad["GRUPO_EDAD_NOMBRE"] = (

    mortalidad["GRUPO_EDAD1"]
    .apply(clasificar_edad)

)