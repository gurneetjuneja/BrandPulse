from textblob import TextBlob
from typing import Tuple

def analyze_sentiment(text: str) -> Tuple[str, float]:
    try:
        if not text or len(text.strip()) == 0:
            return "neutral", 0.0

        blob = TextBlob(text)
        score = blob.sentiment.polarity

        # Improved thresholds for better classification
        # Also check for explicit positive/negative keywords
        text_lower = text.lower()
        
        # Positive indicators
        positive_keywords = ['good', 'great', 'excellent', 'amazing', 'love', 'best', 'improved', 'better', 'satisfied', 'happy', 'recommend', 'wonderful', 'fantastic']
        # Negative indicators
        negative_keywords = ['bad', 'terrible', 'worst', 'hate', 'awful', 'disappointed', 'poor', 'complaint', 'issue', 'problem', 'failed', 'slow', 'late', 'wrong']
        
        positive_count = sum(1 for word in positive_keywords if word in text_lower)
        negative_count = sum(1 for word in negative_keywords if word in text_lower)
        
        # Adjust score based on keyword presence
        if positive_count > negative_count:
            score = max(score, 0.2)  # Boost positive
        elif negative_count > positive_count:
            score = min(score, -0.2)  # Boost negative

        # Classify with improved thresholds
        if score > 0.15:  # More strict threshold
            label = "positive"
        elif score < -0.15:  # More strict threshold
            label = "negative"
        else:
            label = "neutral"

        return label, float(score)
    except Exception as e:
        print(f"Sentiment analysis error: {e}")
        return "neutral", 0.0
