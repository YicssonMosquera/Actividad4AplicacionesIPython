# Dashboard de Mortalidad en Colombia - 2019

# Presentado por:
Victor Lopez y Yicsson Mosquera

## Introducción del Proyecto

El presente proyecto corresponde al desarrollo de una aplicación web dinámica orientada al análisis visual de datos de mortalidad en Colombia durante el año 2019. La aplicación fue desarrollada utilizando el lenguaje de programación Python junto con las librerías Dash, Plotly, Pandas, Openpyxl y Gunicorn permitiendo construir visualizaciones interactivas que facilitan la exploración y comprensión de grandes volúmenes de información estadística.

La solución implementada permite analizar patrones demográficos, regionales y sociales relacionados con la mortalidad en Colombia mediante gráficos dinámicos, tablas interactivas y representaciones visuales intuitivas.

---

# Objetivo

Desarrollar una aplicación web interactiva que permita visualizar y analizar información de mortalidad en Colombia correspondiente al año 2019, utilizando herramientas de análisis de datos y visualización gráfica para identificar tendencias, comportamientos y patrones relevantes en la información suministrada por el DANE.

---

# Estructura del Proyecto

El proyecto fue organizado de manera modular para facilitar la mantenibilidad, reutilización y comprensión del código.

```text
Proyecto_Mortalidad/
│
├── app.py
├── data_loader.py
├── graficos.py
├── requirements.txt
├── runtime.txt
├── Procfile
├── README.md
│
├── assets/
│   ├── style.css
│   └── capturas
└── data/
    ├── Anexo1.NoFetal2019_CE_15-03-23.xlsx
    ├── Anexo2.CodigosDeMuerte_CE_15-03-23.xlsx
    └── Divipola_CE_.xlsx
```

## Descripción de Archivos

### `app.py`
Archivo principal de la aplicación. Contiene la estructura general del dashboard y la interfaz web desarrollada con Dash.

### `data_loader.py`
Archivo encargado de cargar, limpiar y transformar los datos provenientes de los archivos Excel utilizados en el proyecto.

### `graficos.py`
Contiene todas las funciones encargadas de construir las visualizaciones gráficas interactivas mediante Plotly.

### `requirements.txt`
Archivo que contiene las dependencias necesarias para ejecutar el proyecto.

### `runtime.txt`
Define la versión de Python utilizada durante el despliegue en Render.

### `Procfile`
Archivo utilizado por Render para ejecutar correctamente la aplicación web.

### `assets/style.css`
Archivo encargado de personalizar la apariencia visual de la aplicación mediante estilos CSS.

### `assets/capturas`
Carpeta encarga de tener todas las capturas de pantallas realizadas de los graficos


### `data/`
Carpeta donde se almacenan los archivos Excel utilizados para el análisis de datos.

---

# Requisitos

Para ejecutar la aplicación correctamente es necesario contar con las siguientes librerías instaladas:

- Python 3.13.13
- pandas    
- plotly
- dash
- openpyxl
- gunicorn

---

# Software Utilizado

El desarrollo de la aplicación se realizó utilizando las siguientes herramientas:

- Python
- Dash
- Plotly
- Pandas
- Visual Studio Code
- GitHub
- Render

---

# Instalación

## Clonar el Repositorio

```bash
git clone https://github.com/YicssonMosquera/Actividad4AplicacionesIPython.git
```

## Ingresar al Proyecto

```bash
cd Actividad4AplicacionesIPython
```

## Instalar Dependencias

```bash
pip install -r requirements.txt
```

## Ejecutar la Aplicación

```bash
python app.py
```

## Abrir en el Navegador

```text
http://127.0.0.1:8050
```

---

# Despliegue en Render

El despliegue de la aplicación se realizó utilizando la plataforma PaaS Render.

## Pasos Realizados

1. Creación del repositorio en GitHub.
2. Carga del proyecto completo al repositorio.
3. Creación de una cuenta en Render.
4. Vinculación del repositorio GitHub con Render.
5. Configuración del entorno Python.
6. Configuración del comando de instalación:
   
```text
pip install -r requirements.txt
```

7. Configuración del comando de inicio:
   
```text
gunicorn app:server
```

8. Despliegue automático de la aplicación.

https://actividad4aplicacionesipython.onrender.com/

# Visualizaciones y Resultados

## Mapa de Mortalidad por Departamento

![mapa mortalidad ](assets/capturas/mapa.png)

El mapa permite identificar la distribución total de muertes en los diferentes departamentos de Colombia durante el año 2019. Se evidencian concentraciones más altas en departamentos con mayor densidad poblacional.

---

## Gráfico de Líneas - Muertes por Mes

![grafico de lineas ](assets/capturas/graficoLineas.png)

La visualización permite observar el comportamiento mensual de la mortalidad en Colombia, facilitando la identificación de incrementos o disminuciones durante determinados periodos del año.

---

## Gráfico de Barras - Ciudades Más Violentas

![grafico de barras ](assets/capturas/graficoBarras.png)

El gráfico muestra las cinco ciudades con mayor cantidad de homicidios asociados al código X95, correspondiente a agresiones con armas de fuego.

---

## Gráfico Circular - Ciudades con Menor Mortalidad

![grafico circular ](assets/capturas/graficoCircular.png)

La visualización presenta las diez ciudades con menor índice de mortalidad reportado durante el año 2019.

---

## Tabla de Principales Causas de Muerte

![tabla ](assets/capturas/tabla.png)

La tabla interactiva permite identificar las principales causas de muerte reportadas en Colombia, organizadas de mayor a menor frecuencia.

---

## Gráfico de Barras Apiladas - Mortalidad por Sexo

![grafico de barras aplicadas](assets/capturas/barrasAplicada.png)

El gráfico permite comparar el total de muertes entre hombres y mujeres en cada departamento del país, evidenciando diferencias significativas entre géneros.

---

## Histograma de Grupos de Edad

![histograma ](assets/capturas/histograma.png)

La visualización permite analizar cómo se distribuyen las muertes según los diferentes grupos etarios definidos por el DANE, identificando etapas de vida con mayores niveles de mortalidad.

---

# Conclusiones

- El uso de Dash y Plotly permitió construir una aplicación web dinámica e interactiva para el análisis de datos.
- La modularización del código facilitó la organización y mantenibilidad del proyecto.
- Las visualizaciones gráficas permitieron interpretar de forma más clara los patrones de mortalidad en Colombia.
- El despliegue en Render permitió publicar la aplicación en línea y garantizar su accesibilidad desde cualquier dispositivo con conexión a internet.
- La integración de Python con herramientas de análisis de datos demuestra su utilidad en proyectos reales de inteligencia artificial, analítica y ciencia de datos.