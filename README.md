# Rant AI: Context-Aware Wellness Companion

Rant AI is a sophisticated, privacy-first wellness application designed to provide grounded, non-clinical emotional support. Unlike basic chatbots, Rant AI utilizes In-Context Learning (Memory) to remember previous interactions, allowing it to detect patterns in user sentiment over time.

Built with Python, Streamlit, and Google Gemini 2.5 Pro.

---

## Key Engineering Features

### 1. Contextual Memory (In-Context Learning)
The system does not treat every message as a new event.
* Mechanism: Before generating a response, the backend queries the SQLite database for the user's last 3 interactions.
* Result: This history is injected into the System Prompt, allowing the AI to reference past feelings (e.g., "I see you are still feeling down about the situation from yesterday"), fulfilling the requirement for a system that learns from user input.

### 2. Hybrid Architecture (GenAI + Structured Logic)
Instead of relying solely on a black-box LLM, the system uses a hybrid approach:
* The Brain: Google's Gemini 2.5 Pro model performs Zero-Shot Sentiment Analysis and generates empathetic responses.
* The Guardrails: The output is constrained to a strict JSON format, ensuring the system always returns a structured Mood Score (1-5) and a safe Action Recommendation.

### 3. Data Persistence & Visualization
* All interactions are stored locally in a normalized SQLite database.
* The application renders a dynamic Line Chart to visualize emotional progression over time, helping users identify trends in their well-being.

### 4. Minimalist Ghost UI
* Designed with a "Therapeutic Minimalist" aesthetic.
* Custom CSS removes standard framework clutter (avatars, headers, footers) to focus entirely on the text and data.

---

## Tech Stack

* Frontend: Streamlit (Custom CSS for "Ghost Mode" UI)
* Backend Logic: Python 3.x
* AI Model: Google Gemini 2.5 Pro (via google-generativeai SDK)
* Database: SQLite3 (Local, serverless)
* Data Analysis: Pandas (for time-series visualization)

---

## Project Structure

wellness_coach/
├── app.py                 # The UI / Frontend (Streamlit)
├── recommendations.py     # The Brain (Gemini Integration & Logic)
├── database.py            # The Memory (SQLite Operations)
├── requirements.txt       # Dependencies
├── .env                   # API Keys (Not tracked in Git)
└── wellness.db            # Local Database (Auto-generated)

---

## How to Run Locally

1. Clone the Repository
   git clone <repository_url>
   cd wellness_coach

2. Create Virtual Environment
   # Windows
   python -m venv venv
   .\venv\Scripts\activate

   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate

3. Install Dependencies
   pip install -r requirements.txt

4. Set up Environment Variables
   Create a file named .env in the root folder and add your Google Gemini API Key:
   GEMINI_API_KEY=AIzaSy...[Your Key Here]

5. Run the Application
   streamlit run app.py

---

## Evaluation & Safety

* Safety First: The system relies on a curated list of safe, physical grounding actions (breathing, walking, resting) and explicitly avoids medical advice.
* Fallback Mechanism: If the AI API is offline or times out, the system gracefully degrades to a rule-based logic engine to ensure the user still receives support.

---

## Disclaimer
Rant AI is an experimental engineering project. It provides general lifestyle suggestions and is not a substitute for professional medical diagnosis, therapy, or crisis intervention.