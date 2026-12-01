"""
Sistema sencillo de recomendación de productos mediante K vecinos más cercanos (KNN).

El programa compara productos usando categoría, marca, precio, valoración
y popularidad. Los datos de ejemplo se encuentran en productos.csv.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
from typing import Tuple

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import OneHotEncoder, StandardScaler


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DATA = BASE_DIR / "productos.csv"

REQUIRED_COLUMNS = [
    "producto",
    "categoria",
    "marca",
    "precio",
    "valoracion",
    "popularidad",
]
CATEGORICAL_FEATURES = ["categoria", "marca"]
NUMERIC_FEATURES = ["precio", "valoracion", "popularidad"]
FEATURE_COLUMNS = CATEGORICAL_FEATURES + NUMERIC_FEATURES


def load_products(csv_path: Path) -> pd.DataFrame:
    """Carga y valida el catálogo de productos desde un archivo CSV."""
    if not csv_path.is_file():
        raise FileNotFoundError(f"No se encontró el archivo de datos: {csv_path}")

    products = pd.read_csv(csv_path)

    missing = [column for column in REQUIRED_COLUMNS if column not in products.columns]
    if missing:
        raise ValueError(
            "Faltan columnas obligatorias en el CSV: " + ", ".join(missing)
        )

    products = products[REQUIRED_COLUMNS].copy()
    for column in ["producto", "categoria", "marca"]:
        products[column] = products[column].astype("string").str.strip()

    if products[["producto", "categoria", "marca"]].isna().any().any():
        raise ValueError("Los campos producto, categoria y marca no pueden estar vacíos.")

    if (products[["producto", "categoria", "marca"]] == "").any().any():
        raise ValueError("Los campos producto, categoria y marca no pueden estar vacíos.")

    if products["producto"].duplicated().any():
        duplicates = products.loc[products["producto"].duplicated(), "producto"].tolist()
        raise ValueError(f"Hay nombres de productos duplicados: {duplicates}")

    for column in NUMERIC_FEATURES:
        products[column] = pd.to_numeric(products[column], errors="coerce")

    if products[NUMERIC_FEATURES].isna().any().any():
        raise ValueError("Precio, valoración y popularidad deben contener números válidos.")

    if (products["precio"] < 0).any():
        raise ValueError("El precio no puede ser negativo.")
    if not products["valoracion"].between(0, 5).all():
        raise ValueError("La valoración debe estar entre 0 y 5.")
    if not products["popularidad"].between(0, 100).all():
        raise ValueError("La popularidad debe estar entre 0 y 100.")

    if len(products) < 2:
        raise ValueError("El catálogo debe contener al menos dos productos.")

    return products.reset_index(drop=True)


def train_recommender(
    products: pd.DataFrame,
) -> Tuple[ColumnTransformer, NearestNeighbors]:
    """Prepara las variables y ajusta el modelo de vecinos más cercanos."""
    preprocessor = ColumnTransformer(
        transformers=[
            (
                "categorias",
                OneHotEncoder(handle_unknown="ignore"),
                CATEGORICAL_FEATURES,
            ),
            ("numericas", StandardScaler(), NUMERIC_FEATURES),
        ]
    )

    features = preprocessor.fit_transform(products[FEATURE_COLUMNS])

    model = NearestNeighbors(metric="cosine", algorithm="brute")
    model.fit(features)

    return preprocessor, model


def recommend_products(
    product_name: str,
    products: pd.DataFrame,
    preprocessor: ColumnTransformer,
    model: NearestNeighbors,
    top_n: int = 3,
) -> pd.DataFrame:
    """Devuelve los productos más parecidos al producto indicado."""
    if top_n < 1:
        raise ValueError("La cantidad de recomendaciones debe ser al menos 1.")

    matches = products.index[
        products["producto"].str.casefold() == product_name.strip().casefold()
    ].tolist()

    if not matches:
        available = ", ".join(products["producto"].tolist())
        raise ValueError(
            f"No existe el producto '{product_name}'. Productos disponibles: {available}"
        )

    query_index = matches[0]
    query_features = preprocessor.transform(
        products.loc[[query_index], FEATURE_COLUMNS]
    )

    number_to_search = min(top_n + 1, len(products))
    distances, indices = model.kneighbors(
        query_features,
        n_neighbors=number_to_search,
    )

    recommendations = []
    for distance, index in zip(distances[0], indices[0]):
        if index == query_index:
            continue

        row = products.iloc[index].to_dict()
        row["similitud"] = round(max(0.0, 1.0 - float(distance)) * 100, 2)
        recommendations.append(row)

        if len(recommendations) == top_n:
            break

    return pd.DataFrame(recommendations)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Recomienda productos similares utilizando KNN."
    )
    parser.add_argument(
        "producto",
        nargs="?",
        help="Nombre exacto del producto de referencia.",
    )
    parser.add_argument(
        "--data",
        type=Path,
        default=DEFAULT_DATA,
        help="Ruta del catálogo CSV (por defecto: productos.csv).",
    )
    parser.add_argument(
        "--top",
        type=int,
        default=3,
        help="Cantidad máxima de recomendaciones (por defecto: 3).",
    )
    args = parser.parse_args()

    try:
        products = load_products(args.data)
        preprocessor, model = train_recommender(products)

        if not args.producto:
            print("Catálogo disponible:")
            for name in products["producto"]:
                print(f" - {name}")
            print("\nEjecuta nuevamente indicando uno de estos productos.")
            return 0

        results = recommend_products(
            args.producto,
            products,
            preprocessor,
            model,
            top_n=args.top,
        )

        print(f"\nRecomendaciones similares a: {args.producto}")
        if results.empty:
            print("No se encontraron otros productos para recomendar.")
            return 0

        print(
            results[
                [
                    "producto",
                    "categoria",
                    "marca",
                    "precio",
                    "valoracion",
                    "similitud",
                ]
            ].to_string(index=False)
        )
        print("\nLa similitud es una referencia calculada a partir de los atributos del catálogo.")
        return 0

    except (FileNotFoundError, ValueError, pd.errors.ParserError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
