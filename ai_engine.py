
import os
import time
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()


def get_setting(name, default=None):
    value = os.getenv(name)
    if value:
        return value

    try:
        return st.secrets.get(name, default)
    except Exception:
        return default


MODEL = get_setting("GEMINI_MODEL", "gemini-3.5-flash-lite")
MAX_DOCUMENT_CHARS = 12000


def get_client():
    api_key = get_setting("GEMINI_API_KEY")

    if not api_key or api_key == "paste_your_actual_api_key_here":
        raise ValueError("Gemini API key is missing. Check your .env file or Streamlit secrets.")

    return genai.Client(api_key=api_key)


def generate_response(prompt):
    client = get_client()

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt
            )

            if not response.text:
                raise RuntimeError("Gemini returned an empty response.")

            return response.text

        except Exception as error:
            message = str(error)

            if ("503" in message or "429" in message) and attempt < 2:
                time.sleep(3 * (attempt + 1))
                continue

            raise RuntimeError(f"AI generation failed: {error}") from error


def summarize_document(text):
    document = text[:MAX_DOCUMENT_CHARS]

    prompt = f"""You are PaperPilot AI.

Analyze this document excerpt and provide:
1. A short overview.
2. Five important key points.
3. Important findings.
4. Important terms and simple definitions.
5. A short conclusion.

Use clear headings and concise language.
Do not invent facts.

DOCUMENT EXCERPT:
{document}
"""
    return generate_response(prompt)


def answer_question(text, question):
    document = text[:MAX_DOCUMENT_CHARS]

    prompt = f"""You are PaperPilot AI.
Answer using only the provided document excerpt.
If the answer is unavailable, say so clearly.

DOCUMENT EXCERPT:
{document}

QUESTION:
{question}
"""
    return generate_response(prompt)


def extract_key_points(text):
    document = text[:MAX_DOCUMENT_CHARS]

    prompt = f"""Extract the 10 most important points from this document excerpt.
Use a numbered list and concise language.
Do not invent information.

DOCUMENT EXCERPT:
{document}
"""
    return generate_response(prompt)
