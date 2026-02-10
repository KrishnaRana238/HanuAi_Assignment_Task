from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from .models import Incident

def run_clustering():
    texts = [i.description for i in Incident.objects.all()]
    vectorizer = TfidfVectorizer(stop_words="english")
    X = vectorizer.fit_transform(texts)

    model = KMeans(n_clusters=3, random_state=42)
    labels = model.fit_predict(X)

    for i, label in zip(Incident.objects.all(), labels):
        i.cluster = label
        i.save()
