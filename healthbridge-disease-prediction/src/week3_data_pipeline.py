import pandas as pd
from pathlib import Path

# Define project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DATA = PROJECT_DIR / "data" / "p105_symptom_disease.csv"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"
PROCESSED_FILE = PROCESSED_DIR / "healthbridge_processed.csv"


def preprocess_data():
    print("\n===== HealthBridge Data Pipeline =====")

    # Load dataset
    df = pd.read_csv(RAW_DATA)
    print("Raw dataset loaded:", df.shape)

    # Check required target column
    if "disease" not in df.columns:
        raise ValueError("Disease column is missing.")

    # Remove patient ID
    df = df.drop(columns=["patient_id"], errors="ignore")

    # Convert categorical columns into numerical format
    df = pd.get_dummies(df, columns=["sex"], drop_first=True, dtype=int)

    # Create processed data folder
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    # Save processed dataset
    df.to_csv(PROCESSED_FILE, index=False)

    print("Processed dataset shape:", df.shape)
    print("Processed dataset saved:", PROCESSED_FILE)
    print("\nData preprocessing completed successfully!")


if __name__ == "__main__":
    preprocess_data()
