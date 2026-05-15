import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

models_to_test = [
    'gemini-2.0-flash',
    'gemini-1.5-flash',
    'gemini-1.5-flash-latest',
    'gemini-pro-latest',
    'gemini-pro',
]

print("Testing models for available quota...")
for model_name in models_to_test:
    try:
        print(f"Testing {model_name}...", end=" ", flush=True)
        model = genai.GenerativeModel(model_name)
        response = model.generate_content("Hi")
        if response.text:
            print("SUCCESS!")
            print(f"Working model found: {model_name}")
            exit(0)
    except Exception as e:
        print(f"FAILED: {str(e)[:50]}...")

print("\nNo working models found with the current API key (likely total quota exhaustion).")
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(f"Available in list: {m.name}")
