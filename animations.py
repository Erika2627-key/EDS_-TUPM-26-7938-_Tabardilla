
import pandas as pd
import plotly.express as px
from pathlib import Path

DATA_FILE = Path("data/cleaned_dataset.csv")
OUTPUT_FOLDER = Path("results/animations")
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)


def load_data():
    df = pd.read_csv(DATA_FILE)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date", "decode_tps"])
    df["date"] = df["date"].dt.strftime("%Y-%m-%d")
    return df.sort_values("date")


def animation_by_date(df):
    fig = px.scatter(
        df,
        x="output_tokens",
        y="decode_tps",
        color="workload",
        animation_frame="date",
        animation_group="run_id",
        hover_name="model",
        hover_data=["hardware"],
        range_x=[0, df["output_tokens"].max() * 1.05],
        range_y=[0, df["decode_tps"].max() * 1.05],
        title="Decoding Speed Across Recorded Dates"
    )

    fig.update_layout(
        xaxis_title="Output Tokens",
        yaxis_title="Decoding Speed (tokens/second)"
    )

    fig.write_html(
        OUTPUT_FOLDER / "animation1_date.html",
        auto_play=False
    )


def animation_by_workload(df):
    grouped = (
        df.groupby(["date", "workload"], as_index=False)
        ["decode_tps"].mean()
    )

    fig = px.bar(
        grouped,
        x="workload",
        y="decode_tps",
        color="workload",
        animation_frame="date",
        range_y=[0, grouped["decode_tps"].max() * 1.15],
        title="Average Decoding Speed by Workload Over Time"
    )

    fig.update_layout(
        xaxis_title="Workload",
        yaxis_title="Average Decoding Speed (tokens/second)"
    )

    fig.write_html(
        OUTPUT_FOLDER / "animation2_workload.html",
        auto_play=False
    )


def main():
    print("Loading cleaned dataset...")
    df = load_data()

    print("Creating first animation...")
    animation_by_date(df)

    print("Creating second animation...")
    animation_by_workload(df)

    print("\nTwo animations created successfully!")
    print("Check the results/animations folder.")


if __name__ == "__main__":
    main()
