
import os
from huggingface_hub import InferenceClient

token = os.getenv("HF_TOKEN")

if not token:
    raise RuntimeError("HF_TOKEN is missing!")

MODEL = "meta-llama/Llama-3.1-8B-Instruct"

client = InferenceClient(
    model=MODEL,
    provider="auto",
    token=token,
    timeout=120
)

print("Testing model connection...")
print("Model:", MODEL)

try:
    response = client.chat_completion(
        messages=[
            {
                "role": "user",
                "content": "Explain token generation in one short sentence."
            }
        ],
        max_tokens=40,
        temperature=0
    )

    print("\nSUCCESS!")
    print(response.choices[0].message.content)

except Exception as error:
    print("\nCONNECTION FAILED")
    print(type(error).__name__, "-", error)
