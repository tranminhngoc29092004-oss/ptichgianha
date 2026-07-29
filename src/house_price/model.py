from __future__ import annotations

import math

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from house_price.config import OUTPUT_DIR


def build_preprocessor(X: pd.DataFrame) -> tuple[ColumnTransformer, list[str], list[str]]:
    """Build the preprocessing steps for numeric and categorical features."""
    numeric_features = X.select_dtypes(include="number").columns.tolist()
    categorical_features = X.select_dtypes(exclude="number").columns.tolist()

    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
        ]
    )
    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_pipeline, numeric_features),
            ("cat", categorical_pipeline, categorical_features),
        ]
    )
    return preprocessor, numeric_features, categorical_features


def train_and_evaluate(df: pd.DataFrame) -> dict:
    """Train the regression model and return assignment-level metrics."""
    X = df.drop(columns=["SalePrice"])
    y = df["SalePrice"]

    preprocessor, numeric_features, categorical_features = build_preprocessor(X)
    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("regressor", LinearRegression()),
        ]
    )

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model.fit(X_train, np.log1p(y_train))
    predictions = np.expm1(model.predict(X_test))

    fitted_preprocessor = model.named_steps["preprocessor"]
    transformed_feature_count = len(fitted_preprocessor.get_feature_names_out())
    encoded_categorical_count = transformed_feature_count - len(numeric_features)

    mae = mean_absolute_error(y_test, predictions)
    rmse = math.sqrt(mean_squared_error(y_test, predictions))

    metrics = {
        "train_size": len(X_train),
        "test_size": len(X_test),
        "model": "LinearRegression on log1p(SalePrice)",
        "mae": round(mae, 2),
        "rmse": round(rmse, 2),
        "numeric_features": len(numeric_features),
        "categorical_features": len(categorical_features),
        "encoded_categorical_features": encoded_categorical_count,
        "transformed_features": transformed_feature_count,
        "target_skew_before_log": round(y.skew(), 4),
        "target_skew_after_log": round(pd.Series(np.log1p(y)).skew(), 4),
    }

    pd.DataFrame([metrics]).to_csv(OUTPUT_DIR / "model_metrics.csv", index=False)
    return metrics
