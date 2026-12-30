import pandas as pd
from pathlib import Path


def validate_dataset(file_path):
    """Load and validate the HealthBridge dataset."""

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    df = pd.read_csv(file_path)

    print("\n===== HealthBridge Dataset Validation =====")
    print("Total records:", len(df))
    print("Total columns:", len(df.columns))
    print("Disease categories:", df["disease"].nunique())
    print("Missing values:", df.isnull().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())

    if df["disease"].nunique() < 25:
        raise ValueError("Dataset contains fewer than 25 diseases.")

    if df.isnull().sum().sum() > 0:
        raise ValueError("Dataset contains missing values.")

    if df.duplicated().sum() > 0:
        raise ValueError("Dataset contains duplicate rows.")

    print("\nDataset validation successful!")

    return df


if __name__ == "__main__":
    validate_dataset("data/p105_symptom_disease.csv")
