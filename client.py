

import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("LLM_API_KEY")

client = genai.Client(api_key=API_KEY)

prompt = "Explain RAG to me in simple terms."

start_time = time.perf_counter()

response = client.interactions.create(
    model="gemini-3.7-flash",
    input="Explain how AI works in a few words"
)

end_time = time.perf_counter()

latency = end_time - start_time

print("==============================")
print("      LLM API BENCHMARK")
print("==============================")

print("\nPrompt:")
print(prompt)

print("\nResponse:")
print(response.output_text)

print("\nLatency:")
print(f"{latency:.3f} seconds")

print("\nUsage Metadata:")
print(response.usage)
