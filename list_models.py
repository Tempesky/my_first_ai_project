import os
from google import genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=api_key)

print("Checking available models for your key...")

try:
    # We loop through the models available
    for model in client.models.list():
        # In the NEW library, it is 'supported_actions'
        if 'generateContent' in model.supported_actions:
            print(f"✅ Available Model ID: {model.name}")
except Exception as e:
    print(f"❌ Error: {e}")