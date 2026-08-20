import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("LLM_API_KEY")

client = genai.Client(api_key=API_KEY)

prompt = "Explain how RAG works in a production AI application."

print("==============================")
print("       LLM STREAMING")
print("==============================")

print("\nPrompt:")
print(prompt)

print("\nResponse:")
print("------------------------------")

start_time = time.perf_counter()

first_chunk_time = None
full_response = ""

stream = client.models.generate_content_stream(
    model="gemini-3.6-flash",
    contents=prompt
)

for chunk in stream:

    # Measure time when first response arrives
    if first_chunk_time is None:
        first_chunk_time = time.perf_counter()

    if chunk.text:
        print(chunk.text, end="", flush=True)
        full_response += chunk.text

end_time = time.perf_counter()

ttft = first_chunk_time - start_time
total_latency = end_time - start_time

print("\n")
print("------------------------------")

print(f"\nTTFT: {ttft:.3f} seconds")
print(f"Total Latency: {total_latency:.3f} seconds")

print("\nStreaming complete.")