
import os
import json
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai



# ---------------------------------
# 1. LOAD GEMINI API KEY
# ---------------------------------

BASE_DIR = Path(__file__).parent

load_dotenv(BASE_DIR / ".env", override=True)

API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

client = None

if API_KEY:
    client = genai.Client(api_key=API_KEY)


# ---------------------------------
# 2. PREPARE SERVICE INFORMATION
# ---------------------------------

def prepare_services(services):

    try:
        return json.dumps(
            services,
            indent=2,
            ensure_ascii=False
        )

    except Exception:
        return str(services)


# ---------------------------------
# 3. GENERATE AI RESPONSE
# ---------------------------------

def get_ai_response(question, services):

    if not API_KEY or client is None:
        return (
            "Gemini API key not found. "
            "Please check your .env file."
        )

    if not question or not question.strip():
        return "Please enter your question."

    service_information = prepare_services(services)

    prompt = f"""
You are SevaSaathi AI, a citizen-friendly government
services assistant for Andhra Pradesh, India.

Your responsibility is to help citizens understand
government services and certificates.

Use the following service catalogue as your reference.

SERVICE CATALOGUE:
{service_information}

CITIZEN QUESTION:
{question}

IMPORTANT RULES:


IMPORTANT RULES:

1. Answer in the same language used by the citizen.
2. Support English and Telugu.
3. Give clear and helpful explanations.
4. Use the service catalogue whenever relevant.
5. Do not invent eligibility requirements.
6. Do not invent document requirements.
7. Do not invent application fees or processing times.
8. If processing time is unavailable, ask the citizen to confirm it through the official portal.
9. Include relevant official portal URLs from the catalogue when available.
10. Clearly distinguish general guidance from verified official information.
11. Never ask for Aadhaar numbers, OTPs, passwords or bank details.
12. You cannot submit applications or check live application status.
13. If information is unavailable, say so honestly.
14. Identify the government service relevant to the citizen's question.
15. Recommend matching services only from the provided catalogue.
16. Explain why the recommended service may be relevant.
17. Mention general eligibility and required documents.
18. If the question is unclear, ask a simple follow-up question.
19. Clearly state that recommendations are guidance, not official approval.

Format your answer using:

- A short direct answer.
- Important details.
- Documents or steps, if supported by the catalogue.
- Relevant official website links, if available.
"""

    # ---------------------------------
    # 4. GEMINI REQUEST WITH RETRIES
    # ---------------------------------

    max_attempts = 3

    for attempt in range(max_attempts):

        try:

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            if response.text:
                return response.text

            return (
                "Gemini returned an empty response. "
                "Please try asking your question again."
            )

        except Exception as error:

            error_message = str(error).upper()

            # Temporary service errors
            if (
                "503" in error_message
                or "UNAVAILABLE" in error_message
                or "429" in error_message
                or "RESOURCE_EXHAUSTED" in error_message
            ):

                if attempt < max_attempts - 1:

                    wait_time = 2 ** (attempt + 1)

                    time.sleep(wait_time)

                    continue

                return (
                    "SevaSaathi AI is temporarily experiencing "
                    "high demand. Please try again in a few minutes."
                )

            # Invalid API key
            if "API_KEY_INVALID" in error_message:

                return (
                    "Your Gemini API key is invalid. "
                    "Please check your .env file."
                )

            # Other errors
            return (
                "Sorry, I could not process your question. "
                "Please try again later."
            )

    return "Unable to generate a response. Please try again."

def explain_document(document_text):

    if not API_KEY or client is None:
        return "Gemini API key not found. Check your .env file."

    if not document_text.strip():
        return "No readable text was found in this document."

    prompt = f"""
    You are SevaSaathi AI, a government document assistant
    for Andhra Pradesh citizens.

    Explain the following document in simple English.

    DOCUMENT TEXT:
    {document_text[:15000]}

    Provide the explanation in these sections:

    1. Document name or type
    2. Purpose of this document
    3. Important information mentioned
    4. Any dates or deadlines mentioned
    5. Suggested next steps for the citizen

    Important rules:
    - Only use information present in the document.
    - Do not invent missing information.
    - If something is unclear, say so.
    - Do not claim the document is genuine or officially valid.
    - Do not repeat sensitive personal information.
    """

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if response.text:
            return response.text

        return "I could not generate an explanation."

    except Exception as error:

        error_message = str(error).upper()

        if "503" in error_message or "UNAVAILABLE" in error_message:
            return "Gemini is temporarily busy. Please try again later."

        if "429" in error_message or "RESOURCE_EXHAUSTED" in error_message:
            return "The Gemini request limit has been reached. Please try later."

        return "Unable to explain this document. Please try again."
