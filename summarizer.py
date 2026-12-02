import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-3.8-flash")

def summarize_text(text, length):

    prompt = f"""
    Summarize the following text.

    Summary Length: {length}

    Text:
    {text}
    """

    try:
        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        return f"⚠️ API Error: {str(e)}"