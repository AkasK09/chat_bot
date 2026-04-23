import google.generativeai as genai
import os

def get_gemini_response(prompt: str) -> str:
    """
    Sends prompt to Gemini API and returns the text response.
    """
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"Gemini API Error: {e}")
        raise e
