"""
Mood Data Dictionary and Management
Contains the complete mood database with categories, valence, and energy scores.
"""

moods = {
    # ---------------- JOY ----------------
    "Happy": {"category": "Joy", "valence": 1, "energy": 1},
    "Ecstatic": {"category": "Joy", "valence": 2, "energy": 2},
    "Content": {"category": "Joy", "valence": 1, "energy": 0},
    "Grateful": {"category": "Joy", "valence": 2, "energy": 0},
    "Proud": {"category": "Joy", "valence": 2, "energy": 1},
    "Optimistic": {"category": "Joy", "valence": 2, "energy": 1},
    "Cheerful": {"category": "Joy", "valence": 1, "energy": 1},
    "Playful": {"category": "Joy", "valence": 1, "energy": 2},
    "Delighted": {"category": "Joy", "valence": 2, "energy": 1},
    "Hopeful": {"category": "Joy", "valence": 1, "energy": 1},

    # ---------------- LOVE ----------------
    "Loving": {"category": "Love", "valence": 2, "energy": 1},
    "Affectionate": {"category": "Love", "valence": 2, "energy": 0},
    "Compassionate": {"category": "Love", "valence": 2, "energy": 0},
    "Connected": {"category": "Love", "valence": 1, "energy": 0},
    "Romantic": {"category": "Love", "valence": 2, "energy": 1},
    "Warm": {"category": "Love", "valence": 1, "energy": 0},
    "Secure": {"category": "Love", "valence": 1, "energy": -1},
    "Supported": {"category": "Love", "valence": 1, "energy": -1},
    "Trusted": {"category": "Love", "valence": 1, "energy": 0},

    # ---------------- PEACE ----------------
    "Calm": {"category": "Peace", "valence": 1, "energy": -1},
    "Relaxed": {"category": "Peace", "valence": 1, "energy": -2},
    "Serene": {"category": "Peace", "valence": 2, "energy": -1},
    "Centered": {"category": "Peace", "valence": 1, "energy": -1},
    "Balanced": {"category": "Peace", "valence": 1, "energy": 0},
    "Mindful": {"category": "Peace", "valence": 1, "energy": -1},
    "Still": {"category": "Peace", "valence": 0, "energy": -2},
    "Relieved": {"category": "Peace", "valence": 1, "energy": -1},
    "Accepted": {"category": "Peace", "valence": 1, "energy": -1},
    "Reflective": {"category": "Peace", "valence": 0, "energy": -1},

    # ---------------- CONFIDENCE ----------------
    "Confident": {"category": "Confidence", "valence": 2, "energy": 1},
    "Empowered": {"category": "Confidence", "valence": 2, "energy": 2},
    "Capable": {"category": "Confidence", "valence": 1, "energy": 1},
    "Determined": {"category": "Confidence", "valence": 1, "energy": 2},
    "Resilient": {"category": "Confidence", "valence": 1, "energy": 1},
    "Strong": {"category": "Confidence", "valence": 1, "energy": 2},

    # ---------------- MOTIVATION ----------------
    "Motivated": {"category": "Motivation", "valence": 1, "energy": 2},
    "Driven": {"category": "Motivation", "valence": 1, "energy": 2},
    "Focused": {"category": "Motivation", "valence": 1, "energy": 1},
    "Ambitious": {"category": "Motivation", "valence": 2, "energy": 2},
    "Productive": {"category": "Motivation", "valence": 1, "energy": 1},
    "Inspired": {"category": "Motivation", "valence": 2, "energy": 2},

    # ---------------- SURPRISE ----------------
    "Surprised": {"category": "Surprise", "valence": 0, "energy": 2},
    "Amazed": {"category": "Surprise", "valence": 2, "energy": 2},
    "Startled": {"category": "Surprise", "valence": -1, "energy": 2},
    "Confused": {"category": "Surprise", "valence": -1, "energy": 1},
    "Curious": {"category": "Surprise", "valence": 1, "energy": 1},

    # ---------------- SADNESS ----------------
    "Sad": {"category": "Sadness", "valence": -1, "energy": -1},
    "Depressed": {"category": "Sadness", "valence": -2, "energy": -2},
    "Hopeless": {"category": "Sadness", "valence": -2, "energy": -2},
    "Disappointed": {"category": "Sadness", "valence": -1, "energy": -1},
    "Empty": {"category": "Sadness", "valence": -2, "energy": -2},
    "Grieving": {"category": "Sadness", "valence": -2, "energy": -1},
    "Tearful": {"category": "Sadness", "valence": -1, "energy": -1},

    # ---------------- LONELINESS ----------------
    "Lonely": {"category": "Loneliness", "valence": -2, "energy": -1},

    # ---------------- FEAR ----------------
    "Anxious": {"category": "Fear", "valence": -2, "energy": 2},
    "Nervous": {"category": "Fear", "valence": -1, "energy": 2},
    "Worried": {"category": "Fear", "valence": -1, "energy": 1},
    "Panicked": {"category": "Fear", "valence": -2, "energy": 2},
    "Overwhelmed": {"category": "Fear", "valence": -2, "energy": 1},
    "Insecure": {"category": "Fear", "valence": -1, "energy": 1},
    "Vulnerable": {"category": "Fear", "valence": -1, "energy": 0},

    # ---------------- ANGER ----------------
    "Angry": {"category": "Anger", "valence": -2, "energy": 2},
    "Frustrated": {"category": "Anger", "valence": -1, "energy": 1},
    "Irritated": {"category": "Anger", "valence": -1, "energy": 1},
    "Resentful": {"category": "Anger", "valence": -2, "energy": 1},
    "Bitter": {"category": "Anger", "valence": -2, "energy": 1},
    "Annoyed": {"category": "Anger", "valence": -1, "energy": 1},

    # ---------------- STRESS ----------------
    "Stressed": {"category": "Stress", "valence": -1, "energy": 2},
    "Burned Out": {"category": "Stress", "valence": -2, "energy": -1},
    "Pressured": {"category": "Stress", "valence": -1, "energy": 2},
    "Restless": {"category": "Stress", "valence": -1, "energy": 1},

    # ---------------- SHAME ----------------
    "Ashamed": {"category": "Shame", "valence": -2, "energy": -1},
    "Guilty": {"category": "Shame", "valence": -2, "energy": -1},
    "Embarrassed": {"category": "Shame", "valence": -1, "energy": 1},
    "Regretful": {"category": "Shame", "valence": -2, "energy": -1},

    # ---------------- DISGUST ----------------
    "Disgusted": {"category": "Disgust", "valence": -2, "energy": 1},
    "Repulsed": {"category": "Disgust", "valence": -2, "energy": 1},

    # ---------------- FATIGUE ----------------
    "Tired": {"category": "Fatigue", "valence": -1, "energy": -2},
    "Exhausted": {"category": "Fatigue", "valence": -2, "energy": -2},
    "Drained": {"category": "Fatigue", "valence": -1, "energy": -2},
    "Lazy": {"category": "Fatigue", "valence": -1, "energy": -2},

    # ---------------- NEUTRAL ----------------
    "Neutral": {"category": "Neutral", "valence": 0, "energy": 0},
    "Indifferent": {"category": "Neutral", "valence": 0, "energy": -1},
    "Okay": {"category": "Neutral", "valence": 0, "energy": 0},
    "Meh": {"category": "Neutral", "valence": 0, "energy": -1},
    "Bored": {"category": "Neutral", "valence": -1, "energy": -1},
}


def get_categories():
    """Get a sorted list of all unique mood categories."""
    categories = set(mood_data["category"] for mood_data in moods.values())
    return sorted(categories)


def get_moods_by_category():
    """Organize moods by category for grouped dropdown display."""
    mood_by_cat = {}
    for mood_name, mood_data in moods.items():
        category = mood_data["category"]
        if category not in mood_by_cat:
            mood_by_cat[category] = []
        mood_by_cat[category].append(mood_name)
    
    # Sort moods within each category
    for category in mood_by_cat:
        mood_by_cat[category].sort()
    
    return mood_by_cat


def get_all_mood_names():
    """Get a sorted list of all mood names."""
    return sorted(moods.keys())
