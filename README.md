# Sistema de recomendación de productos con Python y KNN

## 1. Descripción

Este proyecto implementa un sistema básico de recomendación de productos. A partir de un producto seleccionado, busca otros artículos con características similares dentro de un catálogo CSV.

La actividad toma como referencia la guía de GitHub Copilot de INACAP. El desarrollo utiliza Python, pandas y scikit-learn. El repositorio original también contiene ejercicios Flask; estos archivos se mantienen separados y no se modifican para ejecutar el recomendador.

## 2. Objetivo

Comprender cómo se puede utilizar un algoritmo de aprendizaje automático para comparar productos y entregar recomendaciones a partir de sus características.

## 3. Estructura del proyecto

```text
mi_app_flask/
├── app.py
├── main.py
├── recommendation_system.py
├── productos.csv
├── requirements.txt
├── README.md
├── ANALISIS_AUTENTICACION.md
├── templates/
└── static/
```

- `recommendation_system.py`: carga los datos, prepara las características, entrena el modelo KNN y entrega recomendaciones.
- `productos.csv`: catálogo de ejemplo que utiliza el programa.
- `requirements.txt`: dependencias de Python.
- `ANALISIS_AUTENTICACION.md`: análisis complementario de la autenticación de la aplicación Flask.
- `app.py`, `templates/` y `static/`: aplicación Flask preexistente.

## 4. ¿Cómo funciona?

El programa utiliza el algoritmo **K vecinos más cercanos (KNN)** de scikit-learn. No predice una categoría: calcula qué productos del catálogo son más parecidos al producto de referencia.

Las características utilizadas son:

| Característica | Tipo | Uso |
|---|---|---|
| categoria | Categórica | Compara el tipo de producto. |
| marca | Categórica | Compara la marca. |
| precio | Numérica | Considera el valor del producto. |
| valoracion | Numérica | Considera la valoración de clientes. |
| popularidad | Numérica | Considera un indicador de popularidad. |

Las variables categóricas se convierten a valores numéricos mediante `OneHotEncoder`, mientras que las variables numéricas se normalizan con `StandardScaler`. Luego, `NearestNeighbors` utiliza distancia coseno para encontrar los artículos más cercanos.

### Flujo de ejecución

```mermaid
flowchart TD
    A[Iniciar programa] --> B[Cargar productos.csv]
    B --> C[Validar columnas y datos]
    C --> D[Codificar categoría y marca]
    D --> E[Normalizar precio, valoración y popularidad]
    E --> F[Ajustar modelo KNN]
    F --> G[Seleccionar producto]
    G --> H[Buscar vecinos más cercanos]
    H --> I[Mostrar recomendaciones]
```

## 5. Requisitos

- Python 3.10 o superior.
- pandas.
- scikit-learn.

## 6. Instalación en Windows 11

Abre una terminal en la carpeta del repositorio y ejecuta:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Si Windows no reconoce el comando `python`, prueba con el lanzador `py`.

## 7. Ejecución

Primero puedes listar el catálogo disponible:

```powershell
python recommendation_system.py
```

Después solicita recomendaciones para un producto:

```powershell
python recommendation_system.py "Notebook Lenovo IdeaPad" --top 3
```

También puedes probar:

```powershell
python recommendation_system.py "Audifonos JBL Tune" --top 2
```

Para utilizar otro archivo CSV:

```powershell
python recommendation_system.py "Notebook HP 15" --data .\productos.csv --top 4
```

El programa muestra el nombre, categoría, marca, precio, valoración y un porcentaje de similitud orientativo. Este porcentaje se calcula a partir de la distancia coseno; no representa una probabilidad de compra ni una evaluación comercial.

## 8. Documentación del desarrollo

La guía de la actividad solicita crear el repositorio, clonar el proyecto, desarrollar el archivo Python con apoyo de GitHub Copilot y documentar el proceso con capturas de pantalla.

Pasos para completar la evidencia visual en Visual Studio Code:

1. Abrir el repositorio clonado en Visual Studio Code.
2. Abrir `recommendation_system.py` y revisar el código.
3. Abrir GitHub Copilot Chat y solicitar que explique el uso de KNN, OneHotEncoder y StandardScaler en este programa.
4. Guardar una captura donde se vea la interacción real con Copilot y el archivo del proyecto.
5. Ejecutar el comando de instalación y luego el ejemplo de ejecución.
6. Guardar una captura de la terminal donde aparezcan las recomendaciones.
7. Guardar las capturas en una carpeta llamada `evidencias/` y agregarlas al repositorio.

**Importante:** las capturas deben obtenerse desde la sesión real de Visual Studio Code del estudiante. No se incluyen imágenes simuladas ni se afirma que Copilot se haya ejecutado en este equipo.

### Prompt sugerido para GitHub Copilot Chat

```text
Revisa recommendation_system.py y explícame paso a paso cómo funciona este sistema de recomendación. Describe el papel de pandas, OneHotEncoder, StandardScaler y NearestNeighbors. No cambies el código; quiero comprender el flujo de datos y cómo se calculan los productos similares.
```

## 9. Publicación en GitHub

Para clonar el repositorio:

```bash
git clone https://github.com/JuanLuvecce/mi_app_flask.git
cd mi_app_flask
```

Para registrar y enviar los cambios:

```bash
git add .
git commit -m "Agregar sistema de recomendacion de productos"
git push origin main
```

Comprueba que los archivos `recommendation_system.py`, `productos.csv`, `requirements.txt` y `README.md` aparezcan en el repositorio remoto.

## 10. Conclusión

El proyecto demuestra un flujo introductorio de recomendación basado en similitud. El catálogo proporciona atributos descriptivos y numéricos; el preprocesamiento transforma esos datos para que KNN pueda comparar los productos y recuperar los vecinos más cercanos.

El sistema es una demostración académica con datos de ejemplo. Para un uso real sería necesario utilizar un catálogo más amplio y datos reales de interacción o preferencias de usuarios, además de evaluar la calidad de las recomendaciones.

## 11. Referencias

- GitHub Copilot Docs: https://docs.github.com/en/copilot
- Getting Started with GitHub Copilot: https://docs.github.com/en/copilot/getting-started-with-github-copilot
- scikit-learn — Nearest Neighbors: https://scikit-learn.org/stable/modules/neighbors.html
- scikit-learn — ColumnTransformer: https://scikit-learn.org/stable/modules/generated/sklearn.compose.ColumnTransformer.html
- pandas: https://pandas.pydata.org/docs/
