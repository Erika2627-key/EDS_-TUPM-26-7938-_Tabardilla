
import pandas as pd
import numpy as np
from pathlib import Path

INPUT_FILE = Path("data/cleaned_dataset.csv")
RESULTS_FOLDER = Path("results")


def load_data():
    return pd.read_csv(INPUT_FILE)


def calculate_statistics(data, column):
    """Calculate descriptive statistics using NumPy."""

    values = data[column].dropna().to_numpy(dtype=float)

    return {
        "Variable": column,
        "Count": len(values),
        "Mean": np.mean(values),
        "Median": np.median(values),
        "Standard Deviation": np.std(values),
        "Variance": np.var(values),
        "Minimum": np.min(values),
        "Maximum": np.max(values)
    }


def analyze_overall(df):
    """Analyze overall numerical performance."""

    columns = [
        "decode_tps",
        "prefill_tps",
        "ttft_ms",
        "prompt_tokens",
        "output_tokens"
    ]

    results = []

    for column in columns:
        results.append(calculate_statistics(df, column))

    return pd.DataFrame(results)


def compare_workloads(df):
    """Compare decoding speed across workload groups."""

    return (
        df.groupby("workload")["decode_tps"]
        .agg(["count", "mean", "median", "std"])
        .reset_index()
    )


def compare_hardware(df):
    """Compare decoding speed across hardware groups."""

    return (
        df.groupby("hardware")["decode_tps"]
        .agg(["count", "mean", "median", "std"])
        .reset_index()
    )


def save_results(overall, workloads, hardware):
    RESULTS_FOLDER.mkdir(exist_ok=True)

    overall.to_csv(
        RESULTS_FOLDER / "overall_statistics.csv",
        index=False
    )

    workloads.to_csv(
        RESULTS_FOLDER / "workload_comparison.csv",
        index=False
    )

    hardware.to_csv(
        RESULTS_FOLDER / "hardware_comparison.csv",
        index=False
    )


def main():
    print("Loading cleaned dataset...")

    df = load_data()

    print("Total records:", len(df))

    overall = analyze_overall(df)
    workloads = compare_workloads(df)
    hardware = compare_hardware(df)

    print("\n=== OVERALL STATISTICS ===")
    print(overall.round(2).to_string(index=False))

    print("\n=== WORKLOAD COMPARISON ===")
    print(workloads.round(2).to_string(index=False))

    print("\n=== HARDWARE COMPARISON ===")
    print(hardware.round(2).to_string(index=False))

    save_results(overall, workloads, hardware)

    print("\nAnalysis completed!")
    print("Results saved in the results folder.")


if __name__ == "__main__":
    main()
