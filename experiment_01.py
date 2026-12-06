
import csv
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

from huggingface_hub import InferenceClient

# Experiment settings
MODEL = "meta-llama/Llama-3.1-8B-Instruct"
PROVIDER = "deepinfra"
MAX_TOKENS = 50
WORKLOAD_GROUP = "short"

OUTPUT_FILE = Path("data") / "experiment_01.csv"

# Create a unique ID for this run
sequence_id = str(uuid.uuid4())

client = InferenceClient(
    model=MODEL,
    provider=PROVIDER
)

prompt = (
    "Explain why studying engineering is important. "
    "Give a clear and detailed answer."
)

rows = []
start_time = time.perf_counter()
previous_time = None

print("Starting experiment...")
print("Model:", MODEL)
print("Provider:", PROVIDER)
print("Please wait...\n")

try:
    stream = client.chat_completion(
        messages=[{"role": "user", "content": prompt}],
        max_tokens=MAX_TOKENS,
        temperature=0.0,
        stream=True
    )

    for chunk in stream:
        arrival_time = time.perf_counter()
        elapsed = arrival_time - start_time

        content = chunk.choices[0].delta.content or ""

        if not content:
            continue

        if previous_time is None:
            interval = ""
        else:
            interval = arrival_time - previous_time

        rows.append({
            "sequence_id": sequence_id,
            "workload_group": WORKLOAD_GROUP,
            "model": MODEL,
            "provider": PROVIDER,
            "chunk_position": len(rows) + 1,
            "chunk_text": content,
            "elapsed_seconds": elapsed,
            "inter_chunk_seconds": interval,
            "recorded_at_utc": datetime.now(timezone.utc).isoformat()
        })

        print(content, end="", flush=True)
        previous_time = arrival_time

    print("\n\nExperiment completed.")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved {len(rows)} chunk records to {OUTPUT_FILE}")

except Exception as error:
    print("\nExperiment failed:")
    print(error)
import os
import csv
import time
import uuid
from datetime import datetime, timezone

from huggingface_hub import InferenceClient

# Check whether the token is available
HF_TOKEN = os.getenv("HF_TOKEN")

if not HF_TOKEN:
    raise RuntimeError(
        "HF_TOKEN is missing. Set your token in PowerShell first."
    )

# Model configuration
MODEL = "Qwen/Qwen2.5-7B-Instruct"

client = InferenceClient(
    model=MODEL,
    token=HF_TOKEN,
    timeout=120
)

# Experiment settings
sequence_id = str(uuid.uuid4())[:8]
workload_group = "short"
max_tokens = 30

rows = []
start_time = time.perf_counter()
previous_time = start_time

print("Starting token-generation streaming test...")
print("Model:", MODEL)
print("Sequence:", sequence_id)
print("----------------------------------------")

try:
    stream = client.chat_completion(
        messages=[
            {
                "role": "user",
                "content": "Explain how artificial intelligence works in simple terms."
            }
        ],
        max_tokens=max_tokens,
        temperature=0,
        stream=True
    )

    for chunk in stream:
        content = chunk.choices[0].delta.content or ""

        if not content:
            continue

        current_time = time.perf_counter()

        elapsed = current_time - start_time
        inter_chunk_latency = current_time - previous_time

        rows.append({
            "sequence_id": sequence_id,
            "chunk_position": len(rows) + 1,
            "chunk_text": content,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "elapsed_seconds": elapsed,
            "inter_chunk_latency": inter_chunk_latency,
            "workload_group": workload_group,
            "model": MODEL
        })

        print(content, end="", flush=True)
        previous_time = current_time

    print("\n----------------------------------------")
    print("Streaming test completed!")

    if rows:
        with open(
            "data/experiment_01.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=rows[0].keys()
            )
            writer.writeheader()
            writer.writerows(rows)

        print("Recorded chunks:", len(rows))
        print("CSV saved: data/experiment_01.csv")
    else:
        print("No text chunks were received.")

except Exception as error:
    print("\nExperiment failed:")
    print(type(error).__name__, "-", error)

