# analysis.py

def analyze_text(text):
    """
    Analyzes the input text to determine emotion and mood score.
    Returns a dictionary with 'emotion' and 'score'.
    """
    
    # 1. Define a dictionary of emotions and their related keywords
    # We can expand this list later!
    emotion_keywords = {
        "happy": ["happy", "joy", "great", "excited", "good", "proud", "accomplished", "grateful", "content"],
        "calm": ["calm", "peaceful", "relaxed", "chill", "meditative", "quiet", "steady"],
        "tired": ["tired", "exhausted", "sleepy", "drained", "fatigue", "burnout", "heavy"],
        "stressed": ["stressed", "busy", "overwhelmed", "pressure", "rushed", "tense", "panic"],
        "anxious": ["anxious", "nervous", "worried", "scared", "fear", "uneasy", "doubt"],
        "sad": ["sad", "down", "unhappy", "depressed", "lonely", "grief", "cry", "hurt"],
        "angry": ["angry", "mad", "furious", "annoyed", "irritated", "resentful", "hate"]
    }

    # 2. Define mood scores for each emotion (1-5 scale)
    # 5 = Very Good, 1 = Very Low
    emotion_scores = {
        "happy": 5,
        "calm": 4,
        "tired": 3,
        "stressed": 2,
        "anxious": 2,
        "sad": 1,
        "angry": 1
    }

    # 3. Preprocessing: Convert text to lowercase for case-insensitive matching
    text = text.lower()
    
    # 4. Scoring logic: Count matches for each emotion
    detected_counts = {emotion: 0 for emotion in emotion_keywords}
    
    for emotion, keywords in emotion_keywords.items():
        for word in keywords:
            if word in text:
                detected_counts[emotion] += 1
    
    # 5. Find the emotion with the highest count
    # If no keywords match, default to "neutral"
    max_count = 0
    dominant_emotion = "neutral"
    
    for emotion, count in detected_counts.items():
        if count > max_count:
            max_count = count
            dominant_emotion = emotion
            
    # Handle ties or specific logic if needed, but for now, first max wins.
    
    # 6. Map the dominant emotion to a score
    # Default score for neutral is 3
    final_score = emotion_scores.get(dominant_emotion, 3)
    
    return {
        "emotion": dominant_emotion,
        "score": final_score
    }

# Simple test block to run this file directly
if __name__ == "__main__":
    test_text = "I feel very tired and a bit stressed today."
    print(analyze_text(test_text))