from django.db import models

class Incident(models.Model):
    incident_id = models.CharField(max_length=100, primary_key=True)
    description = models.TextField()
    event_date = models.DateField(null=True, blank=True)
    tags = models.TextField(blank=True)
    issue_type = models.CharField(max_length=100, blank=True)
    cluster = models.IntegerField(null=True, blank=True)
