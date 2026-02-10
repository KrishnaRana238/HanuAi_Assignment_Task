import pandas as pd
from .models import Review

def export_reviews():
    data = list(Review.objects.all().values())
    df = pd.DataFrame(data)
    df.to_excel("task1_reviews_sentiment.xlsx", index=False)
