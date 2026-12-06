
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_FILE = Path("data/cleaned_dataset.csv")
GRAPH_FOLDER = Path("graphs")

GRAPH_FOLDER.mkdir(exist_ok=True)


def load_data():
    return pd.read_csv(DATA_FILE)


def graph_workload(df):
    groups = [
        group["decode_tps"].dropna()
        for _, group in df.groupby("workload")
    ]

    labels = sorted(df["workload"].unique())

    plt.figure(figsize=(11, 6))
    plt.boxplot(groups, tick_labels=labels)
    plt.title("Decoding Speed by Workload")
    plt.xlabel("Workload")
    plt.ylabel("Decoding Speed (tokens/second)")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(GRAPH_FOLDER / "graph1_workload.png")
    plt.close()


def graph_hardware(df):
    hardware = (
        df.groupby("hardware")["decode_tps"]
        .agg(["mean", "count"])
    )

    hardware = hardware[hardware["count"] >= 5]
    hardware = hardware.sort_values("mean")

    plt.figure(figsize=(12, 8))
    plt.barh(hardware.index, hardware["mean"])
    plt.title("Average Decoding Speed by Hardware")
    plt.xlabel("Average Decoding Speed (tokens/second)")
    plt.ylabel("Hardware")
    plt.tight_layout()
    plt.savefig(GRAPH_FOLDER / "graph2_hardware.png")
    plt.close()


def graph_output_tokens(df):
    plt.figure(figsize=(10, 6))

    plt.scatter(
        df["output_tokens"],
        df["decode_tps"],
        alpha=0.6
    )

    plt.title("Output Tokens vs. Decoding Speed")
    plt.xlabel("Output Tokens")
    plt.ylabel("Decoding Speed (tokens/second)")
    plt.tight_layout()
    plt.savefig(GRAPH_FOLDER / "graph3_output_tokens.png")
    plt.close()


def main():
    print("Loading dataset...")

    df = load_data()

    print("Generating graphs...")

    graph_workload(df)
    graph_hardware(df)
    graph_output_tokens(df)

    print("\nThree graphs generated successfully!")
    print("Check your graphs folder.")


if __name__ == "__main__":
    main()
