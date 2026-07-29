from __future__ import annotations

from house_price.analysis import (
    analyze_sale_price_relationships,
    summarize_missing_values,
)
from house_price.config import DATA_PATH
from house_price.data import load_training_data, summarize_dataset
from house_price.model import train_and_evaluate
from house_price.reporting import build_summary
from house_price.visualization import (
    create_correlation_heatmap,
    create_scatter_plots,
    ensure_output_dirs,
)


def run_analysis() -> dict:
    """Run the full workflow required by the house-price assignment."""
    ensure_output_dirs()
    df = load_training_data(DATA_PATH)

    dataset_summary = summarize_dataset(df)
    missing_summary = summarize_missing_values(df)
    top_correlations, neighborhood_prices = analyze_sale_price_relationships(df)
    create_scatter_plots(df)
    create_correlation_heatmap(df)
    metrics = train_and_evaluate(df)

    build_summary(
        dataset_summary=dataset_summary,
        missing_summary=missing_summary,
        top_correlations=top_correlations,
        neighborhood_prices=neighborhood_prices,
        metrics=metrics,
    )
    return metrics
