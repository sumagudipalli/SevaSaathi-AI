
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

load_dotenv(Path(__file__).parent / ".env", override=True)

api_key = os.getenv("GEMINI_API_KEY")

try:
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Say hello to SevaSaathi AI in one sentence."
    )

    print("Gemini connected successfully!")
    print(response.text)

except Exception as error:
    print("Gemini connection failed:")
    print(error)
