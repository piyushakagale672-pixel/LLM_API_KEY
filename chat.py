import os
from dotenv import load_dotenv
from google import genai
from usage_tracker import  UsageTracker



load_dotenv()

API_KEY = os.getenv("LLM_API_KEY")
client = genai.Client(api_key=API_KEY)

tracker =  UsageTracker()

history = []

# First question
user_message = "What is RAG?"

history.append({
    "role": "user",
    "parts": [{"text": user_message}]
})

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=history
)

assistant_message = response.text
tracker.record(response.usage_metadata)

history.append({
    "role": "model",
    "parts": [{"text": assistant_message}]
})

print("User:", user_message)
print("Assistant:", assistant_message)

# Second question
user_message = "What are its main components?"

history.append({
    "role": "user",
    "parts": [{"text": user_message}]
})

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=history
)

assistant_message = response.text
tracker.record(response.usage_metadata)
history.append({
    "role": "model",
    "parts": [{"text": assistant_message}]
})

print("\nUser:", user_message)
print("Assistant:", assistant_message)

tracker.report()