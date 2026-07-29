from pathlib import Path
import sys


PROJECT_ROOT = Path(__file__).resolve().parent
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from house_price.workflow import run_analysis


def main() -> None:
    """Run the full house-price workflow from a single script."""
    metrics = run_analysis()
    print("Da hoan thanh phan tich va huan luyen mo hinh.")
    print(f"MAE: {metrics['mae']}")
    print(f"RMSE: {metrics['rmse']}")
    print("Cac tep ket qua da duoc luu trong thu muc outputs/.")


if __name__ == "__main__":
    main()
