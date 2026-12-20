def validate_dataset(dataset):
    """Perform basic dataset validation."""

    if dataset.empty:
        raise ValueError("The dataset is empty.")

    print("Dataset validation started.")

    print("\nMissing values:")
    print(dataset.isnull().sum())

    print("\nDuplicate rows:", dataset.duplicated().sum())

    print("\nDataset columns:")
    print(dataset.columns.tolist())

    print("\nValidation completed.")

    return dataset


if __name__ == "__main__":
    print("Data validation module is ready.")
