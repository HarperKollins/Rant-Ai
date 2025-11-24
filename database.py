import sqlite3
from datetime import datetime

DB_NAME = "wellness.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            user_text TEXT,
            mood_score INTEGER,
            emotion TEXT,
            action_taken TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save_entry(user_text, mood_score, emotion, action_list):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    # Store the main action as a string
    action_text = action_list[0] if action_list else "None"
    
    c.execute('''
        INSERT INTO entries (timestamp, user_text, mood_score, emotion, action_taken)
        VALUES (?, ?, ?, ?, ?)
    ''', (timestamp, user_text, mood_score, emotion, action_text))
    
    conn.commit()
    conn.close()

def fetch_history():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    # Get last 50 entries for the graph
    c.execute('SELECT id, timestamp, user_text, mood_score, emotion FROM entries ORDER BY id DESC LIMIT 50')
    data = c.fetchall()
    conn.close()
    return data

def get_recent_context():
    """
    Returns a text summary of the last 3 interactions.
    This allows the AI to 'remember' recent events.
    """
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('SELECT timestamp, user_text, emotion, action_taken FROM entries ORDER BY id DESC LIMIT 3')
    data = c.fetchall()
    conn.close()
    
    if not data:
        return "No prior history."
        
    # Format into a readable string for the LLM
    context_str = ""
    for row in reversed(data): # Oldest first so AI reads chronologically
        context_str += f"- On {row[0]}, User felt {row[2]} (said: '{row[1]}'). Suggested action: {row[3]}.\n"
        
    return context_str