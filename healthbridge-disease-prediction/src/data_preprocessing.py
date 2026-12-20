from pathlib import Path
import pandas as pd
from data_validation import validate_dataset

# Project data folder
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "aiml_healthcare_symptoms.csv"


def load_dataset():
    """Load the healthcare symptoms dataset."""

    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

    # Check that the downloaded file is actually a CSV
    with open(DATA_FILE, "r", encoding="utf-8-sig") as file:
        first_line = file.readline().strip()

    if first_line.lower().startswith("<!doctype html") or first_line.lower().startswith(
        "<html"
    ):
        raise ValueError("The downloaded file is an HTML page, not a CSV dataset.")

    dataset = pd.read_csv(DATA_FILE)

    # Validate the dataset
    dataset = validate_dataset(dataset)

    print("\nDataset loaded successfully!")
    print("Dataset shape:", dataset.shape)
    print(dataset.head())

    return dataset


if __name__ == "__main__":
    load_dataset()
