import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

print(os.getenv("GEMINI_API_KEY"))   # <-- Add this line

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def ask_gemini(prompt: str):
    response = client.models.generate_content(
        model="gemini-flash-lite-latest",
        contents=prompt
    )
    return response.text