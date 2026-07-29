from __future__ import annotations

import pandas as pd

from house_price.config import DATA_PATH


def load_training_data(data_path=DATA_PATH) -> pd.DataFrame:
    """Load train.csv and drop Id because it is only a row identifier."""
    df = pd.read_csv(data_path)
    if "Id" in df.columns:
        df = df.drop(columns=["Id"])
    return df


def summarize_dataset(df: pd.DataFrame) -> dict:
    """Return the core dataset facts used in the report and README."""
    X = df.drop(columns=["SalePrice"])
    numeric_features = X.select_dtypes(include="number").columns.tolist()
    categorical_features = X.select_dtypes(exclude="number").columns.tolist()

    return {
        "rows": len(df),
        "columns": df.shape[1],
        "input_features": X.shape[1],
        "numeric_features": len(numeric_features),
        "categorical_features": len(categorical_features),
        "missing_columns": int((df.isnull().sum() > 0).sum()),
        "missing_cells": int(df.isnull().sum().sum()),
        "saleprice_skew": round(df["SalePrice"].skew(), 4),
        "saleprice_mean": round(df["SalePrice"].mean(), 2),
        "saleprice_median": round(df["SalePrice"].median(), 2),
    }
