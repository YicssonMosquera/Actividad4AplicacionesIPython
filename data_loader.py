# ==========================================================
# CARGA Y LIMPIEZA DE DATOS
# ==========================================================

import pandas as pd

# ==========================================================
# CARGA DE ARCHIVOS
# ==========================================================

mortalidad = pd.read_excel(
    "data/Anexo1.NoFetal2019_CE_15-03-23.xlsx"
)

codigos = pd.read_excel(
    "data/Anexo2.CodigosDeMuerte_CE_15-03-23.xlsx"
)

municipios = pd.read_excel(
    "data/Divipola_CE_.xlsx"
)

# ==========================================================
# LIMPIEZA DE COLUMNAS
# ==========================================================

mortalidad.columns = mortalidad.columns.str.strip()

codigos.columns = codigos.columns.str.strip()

municipios.columns = municipios.columns.str.strip()

# ==========================================================
# NOMBRE DE MESES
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

mortalidad["MES_NOMBRE"] = mortalidad["MES"].map(meses)

# ==========================================================
# SEXO
# ==========================================================

sexo_map = {

    1: "Masculino",
    2: "Femenino"

}

mortalidad["SEXO_NOMBRE"] = mortalidad["SEXO"].map(sexo_map)

# ==========================================================
# CLASIFICACIÓN DE EDADES
# ==========================================================

def clasificar_edad(codigo):

    if 0 <= codigo <= 4:
        return "Mortalidad neonatal"

    elif 5 <= codigo <= 6:
        return "Mortalidad infantil"

    elif 7 <= codigo <= 8:
        return "Primera infancia"

    elif 9 <= codigo <= 10:
        return "Niñez"

    elif codigo == 11:
        return "Adolescencia"

    elif 12 <= codigo <= 13:
        return "Juventud"

    elif 14 <= codigo <= 16:
        return "Adultez temprana"

    elif 17 <= codigo <= 19:
        return "Adultez intermedia"

    elif 20 <= codigo <= 24:
        return "Vejez"

    elif 25 <= codigo <= 28:
        return "Longevidad / Centenarios"

    elif codigo == 29:
        return "Edad desconocida"

    return "Sin categoría"


mortalidad["GRUPO_EDAD_NOMBRE"] = mortalidad[
    "GRUPO_EDAD1"
].apply(clasificar_edad)
print(mortalidad.columns)