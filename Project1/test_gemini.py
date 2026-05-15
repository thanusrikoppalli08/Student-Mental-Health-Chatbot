import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API Key not found!")
    exit(1)

genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-2.0-flash')

try:
    response = model.generate_content("Hello! Are you working?")
    print("-" * 20)
    print("Response from Gemini:")
    print(response.text)
    print("-" * 20)
    print("Verification successful!")
except Exception as e:
    print(f"Verification failed: {e}")
