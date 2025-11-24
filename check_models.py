import google.generativeai as genai
import os
from dotenv import load_dotenv

# 1. Load the key safely
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ Error: Could not find GEMINI_API_KEY in your .env file.")
    print("Make sure you created the .env file correctly.")
else:
    # 2. Configure Google
    genai.configure(api_key=api_key)
    
    print(f"✅ Key loaded. Asking Google for available models...\n")
    print("--- YOUR AVAILABLE MODELS ---")
    
    try:
        # 3. List every model you have access to
        count = 0
        for m in genai.list_models():
            # We only care about models that generate text (generateContent)
            if 'generateContent' in m.supported_generation_methods:
                print(f"🔹 {m.name}")
                count += 1
        
        if count == 0:
            print("⚠️ No models found. Your API key might be invalid or has no access.")
            
    except Exception as e:
        print(f"❌ Error connecting to Google: {e}")