from __future__ import annotations

import pandas as pd

from house_price.config import OUTPUT_DIR


def summarize_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Save the missing-value summary for the raw training dataset."""
    missing_summary = (
        df.isnull()
        .sum()
        .rename("missing_count")
        .to_frame()
        .assign(missing_ratio=lambda frame: frame["missing_count"] / len(df))
        .query("missing_count > 0")
        .sort_values("missing_count", ascending=False)
    )
    missing_summary.to_csv(OUTPUT_DIR / "missing_summary.csv")
    return missing_summary


def analyze_sale_price_relationships(
    df: pd.DataFrame, top_k: int = 10
) -> tuple[pd.Series, pd.DataFrame]:
    """Save the main relationship analyses required by the assignment."""
    numeric_corr = (
        df.corr(numeric_only=True)["SalePrice"]
        .drop("SalePrice")
        .sort_values(key=lambda series: series.abs(), ascending=False)
    )
    top_correlations = numeric_corr.head(top_k)
    top_correlations.rename("correlation_with_saleprice").to_csv(
        OUTPUT_DIR / "top_correlations.csv",
        header=True,
    )

    neighborhood_prices = (
        df.groupby("Neighborhood", dropna=False)["SalePrice"]
        .agg(["count", "mean", "median"])
        .sort_values("mean", ascending=False)
        .head(top_k)
    )
    neighborhood_prices.to_csv(OUTPUT_DIR / "top_neighborhood_prices.csv")
    return top_correlations, neighborhood_prices
