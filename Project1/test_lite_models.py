import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

models_to_test = [
    'gemini-2.0-flash-lite',
    'models/gemini-2.0-flash-lite',
    'gemini-flash-lite-latest',
    'models/gemini-flash-lite-latest',
    'gemma-3-1b-it',
    'models/gemma-3-1b-it',
]

print("Testing lite and gemma models...")
for model_name in models_to_test:
    try:
        print(f"Testing {model_name}...", end=" ", flush=True)
        model = genai.GenerativeModel(model_name)
        response = model.generate_content("Hi")
        if response.text:
            print("SUCCESS!")
            exit(0)
    except Exception as e:
        print(f"FAILED: {str(e)[:50]}...")
