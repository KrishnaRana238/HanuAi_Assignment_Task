import spacy
from .models import Incident

nlp = spacy.load("en_core_web_sm")

def extract_tags():
    for i in Incident.objects.all():
        doc = nlp(i.description)
        entities = [e.text for e in doc.ents]
        i.tags = ", ".join(entities)

        text = i.description.lower()
        if "battery" in text:
            i.issue_type = "Battery Issue"
        elif "screen" in text:
            i.issue_type = "Display Issue"
        else:
            i.issue_type = "General"

        i.save()
