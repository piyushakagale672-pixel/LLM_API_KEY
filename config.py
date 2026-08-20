import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("LLM_API_KEY")

if API_KEY:
    print("API key loaded successfully.")
else:
    print("API key not found.")