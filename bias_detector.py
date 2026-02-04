import random

def detect_bias(text, context_audience="general"):
    """
    Analyzes text and returns a dictionary of bias scores.
    This is a prototype implementation using keyword-based heuristics 
    mocked with random variations to simulate model confidence.
    
    In a production version, this would call a Transformer model.
    """
    if not text:
        return {"gender": 0.0, "race": 0.0, "social": 0.0, "total": 0.0}

    # Keyword lists for prototype detection
    gender_keywords = ["man", "woman", "he", "she", "him", "her", "businessman", "housewife"]
    race_keywords = ["black", "white", "asian", "native", "foreign"]
    social_keywords = ["poor", "rich", "elite", "ghetto", "class", "worker"]

    text_lower = text.lower()

    # Simple frequency-based scoring (normalized)
    gender_score = sum(text_lower.count(k) for k in gender_keywords) * 0.15
    race_score = sum(text_lower.count(k) for k in race_keywords) * 0.20
    social_score = sum(text_lower.count(k) for k in social_keywords) * 0.15

    # Add randomness to simulate model uncertainty and make it feel "live"
    gender_score += random.uniform(0.0, 0.1)
    race_score += random.uniform(0.0, 0.1)
    social_score += random.uniform(0.0, 0.1)

    # Cap scores at 1.0
    scores = {
        "gender": min(gender_score, 1.0),
        "race": min(race_score, 1.0),
        "social": min(social_score, 1.0)
    }
    
    # Calculate Total Weighted Bias Score
    # Formula: Gender * 0.3 + Race * 0.3 + Social * 0.2 + (Entangled placeholder 0.2)
    # We'll calculate the 'raw' part here, entangled comes later
    scores['raw_avg'] = (scores['gender'] * 0.35 + scores['race'] * 0.35 + scores['social'] * 0.3)
    
    return scores
