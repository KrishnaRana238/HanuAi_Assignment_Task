from textblob import TextBlob
from .models import Review

def analyze_sentiment():
    for r in Review.objects.filter(sentiment=""):
        polarity = TextBlob(r.review_text).sentiment.polarity

        if polarity > 0.1:
            r.sentiment = "Positive"
        elif polarity < -0.1:
            r.sentiment = "Negative"
        else:
            r.sentiment = "Neutral"

        r.save()
