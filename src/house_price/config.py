from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATASET_DIR = PROJECT_ROOT / "dataset"
DATA_PATH = DATASET_DIR / "train.csv"
TEST_DATA_PATH = DATASET_DIR / "test.csv"
TRAIN_CLEANED_PATH = DATASET_DIR / "train_cleaned.csv"
OUTPUT_DIR = PROJECT_ROOT / "outputs"
FIGURES_DIR = OUTPUT_DIR / "figures"
