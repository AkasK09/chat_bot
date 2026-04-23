import os
from dotenv import load_dotenv
import google.generativeai as genai

def initialize_config():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if api_key:
        genai.configure(api_key=api_key)
    else:
        print("WARNING: GEMINI_API_KEY not found in environment!")
