import os
import json
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()

API_KEY = os.getenv("LLM_API_KEY")

client = genai.Client(api_key=API_KEY)


# -----------------------------
# Pydantic schema
# -----------------------------

class Candidate(BaseModel):
    name: str
    experience_years: int
    skills: list[str]


# -----------------------------
# Input text
# -----------------------------

text = """
John has 3 years of experience.
He knows Python, FastAPI and PostgreSQL.
"""


# -----------------------------
# Ask LLM for structured JSON
# -----------------------------

prompt = f"""
Extract the candidate information from the following text.

Return ONLY valid JSON.

Text:
{text}

Required JSON structure:
{{
    "name": "string",
    "experience_years": integer,
    "skills": ["string"]
}}
"""


response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=prompt
)


# -----------------------------
# Raw LLM response
# -----------------------------

print("==============================")
print("RAW LLM RESPONSE")
print("==============================")

print(response.text)


# -----------------------------
# Parse JSON
# -----------------------------

try:

    data = json.loads(response.text)

    print("\n==============================")
    print("PARSED JSON")
    print("==============================")

    print(data)


    # -----------------------------
    # Pydantic validation
    # -----------------------------

    candidate = Candidate.model_validate(data)

    print("\n==============================")
    print("PYDANTIC VALIDATION")
    print("==============================")

    print(candidate)

    print("\nName:", candidate.name)
    print("Experience:", candidate.experience_years)
    print("Skills:", candidate.skills)

    print("\nValidation successful!")

except json.JSONDecodeError:
    print("\nLLM did not return valid JSON.")

except Exception as e:
    print("\nValidation failed:")
    print(e)