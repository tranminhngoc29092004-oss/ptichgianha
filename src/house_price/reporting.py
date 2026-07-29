import pandas as pd

from house_price.config import OUTPUT_DIR


def build_summary(
    dataset_summary: dict,
    missing_summary: pd.DataFrame,
    top_correlations: pd.Series,
    neighborhood_prices: pd.DataFrame,
    metrics: dict,
) -> None:
    """Tong hop cac ket qua quan trong thanh file markdown de dua vao bao cao."""
    lines = [
        "# House Price Analysis Summary",
        "",
        "## Du lieu dau vao",
        f"- So dong du lieu: {dataset_summary['rows']}",
        f"- So cot sau khi bo Id: {dataset_summary['columns']}",
        f"- So dac trung dau vao: {dataset_summary['input_features']}",
        f"- So bien so: {dataset_summary['numeric_features']}",
        f"- So bien phan loai: {dataset_summary['categorical_features']}",
        f"- So cot con thieu du lieu: {dataset_summary['missing_columns']}",
        f"- Tong so o thieu du lieu: {dataset_summary['missing_cells']}",
        "",
        "## Tien xu ly",
        "- Bo cot Id vi chi mang y nghia dinh danh.",
        "- Dien median cho bien so va most_frequent cho bien phan loai.",
        "- One-hot encoding cho bien phan loai truoc khi dua vao mo hinh.",
        f"- So dac trung sau ma hoa: {metrics['transformed_features']}",
        f"- Do lech SalePrice truoc log: {metrics['target_skew_before_log']}",
        f"- Do lech SalePrice sau log1p: {metrics['target_skew_after_log']}",
        "",
        "## Top bien lien quan den SalePrice",
    ]

    for feature, score in top_correlations.items():
        lines.append(f"- {feature}: {score:.4f}")

    lines.extend(
        [
            "",
            "## Top khu vuc co gia trung binh cao",
        ]
    )

    for neighborhood, row in neighborhood_prices.iterrows():
        lines.append(
            f"- {neighborhood}: mean={row['mean']:.0f}, median={row['median']:.0f}, count={int(row['count'])}"
        )

    lines.extend(
        [
            "",
            "## Danh gia mo hinh",
            f"- Mo hinh: {metrics['model']}",
            f"- Train/Test split: {metrics['train_size']}/{metrics['test_size']}",
            f"- MAE: {metrics['mae']}",
            f"- RMSE: {metrics['rmse']}",
            "",
            "## Tep duoc tao",
            "- outputs/missing_summary.csv",
            "- outputs/top_correlations.csv",
            "- outputs/top_neighborhood_prices.csv",
            "- outputs/model_metrics.csv",
            "- outputs/figures/scatter_plots.png",
            "- outputs/figures/saleprice_vs_grlivarea.png",
            "- outputs/figures/saleprice_vs_totalbsmtsf.png",
            "- outputs/figures/saleprice_vs_garagearea.png",
            "- outputs/figures/saleprice_vs_overallqual.png",
            "- outputs/figures/correlation_heatmap.png",
        ]
    )

    (OUTPUT_DIR / "analysis_summary.md").write_text("\n".join(lines), encoding="utf-8")
