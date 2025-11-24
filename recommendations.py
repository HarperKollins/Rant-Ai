import google.generativeai as genai
import os
import json
import random
from dotenv import load_dotenv
from database import get_recent_context  # <--- IMPORT MEMORY

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

def analyze_and_reply(user_text):
    if GEMINI_API_KEY:
        try:
            model = genai.GenerativeModel('models/gemini-2.5-pro')
            
            # 1. FETCH MEMORY
            user_history = get_recent_context()
            
            # 2. THE "LEARNING" PROMPT
            prompt = f"""
            SYSTEM: You are Rant AI, a highly intelligent, memory-aware wellness companion.
            
            MEMORY (PAST INTERACTIONS):
            {user_history}
            
            CURRENT USER INPUT: "{user_text}"
            
            TASK:
            1. Analyze Emotion & Intensity (1-5).
            2. Suggest ONE action.
            3. Write a response that REFERENCES THE MEMORY if relevant. 
               (e.g. "I see you're still feeling X" or "It's a big shift from yesterday").
               This proves you are learning from them.
            
            OUTPUT FORMAT (JSON ONLY):
            {{
                "emotion": "sad",
                "score": 2,
                "action": "Drink water",
                "response": "I remember things were tough yesterday too. It makes sense you are exhausted."
            }}
            """
            
            result = model.generate_content(prompt)
            clean_text = result.text.replace("```json", "").replace("```", "").strip()
            return json.loads(clean_text)
            
        except Exception as e:
            return fallback_logic(user_text)
    
    return fallback_logic(user_text)

def fallback_logic(text):
    return {
        "emotion": "neutral",
        "score": 3,
        "action": "Take a deep breath.",
        "response": "I hear you. Let's take a moment to breathe."
    }