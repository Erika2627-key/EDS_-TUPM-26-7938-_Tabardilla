
import pandas as pd
from pathlib import Path

# File locations
INPUT_FILE = Path("data/llm-speed-runs-2026-11-06.csv")
OUTPUT_FILE = Path("data/cleaned_dataset.csv")


def load_dataset():
    """Load the original CSV dataset."""
    return pd.read_csv(INPUT_FILE)


def clean_dataset(df):
    """Clean and prepare the dataset."""

    cleaned = df.copy()

    # Convert date column
    cleaned["date"] = pd.to_datetime(
        cleaned["date"], errors="coerce"
    )

    # Handle missing categorical information
    categorical_columns = [
        "model_size",
        "quant",
        "runtime_version"
    ]

    for column in categorical_columns:
        cleaned[column] = cleaned[column].fillna("Unknown")

    # Keep missing performance measurements as NaN.
    # Do not replace them with zero.

    # Remove invalid performance records
    cleaned = cleaned[
        (cleaned["decode_tps"] > 0) &
        (cleaned["output_tokens"] > 0)
    ].copy()

    return cleaned


def save_dataset(df):
    """Save the cleaned dataset."""
    df.to_csv(OUTPUT_FILE, index=False)


def main():
    print("Loading dataset...")

    df = load_dataset()

    print("Original records:", len(df))

    cleaned = clean_dataset(df)

    print("Cleaned records:", len(cleaned))
    print("Remaining missing values:")
    print(cleaned.isnull().sum())

    save_dataset(cleaned)

    print("\nCleaning completed!")
    print("Saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    main()