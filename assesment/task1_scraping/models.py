from django.db import models

class Review(models.Model):
    review_id = models.CharField(max_length=100, primary_key=True)
    title = models.CharField(max_length=200)
    review_text = models.TextField()
    rating = models.IntegerField()
    reviewer_name = models.CharField(max_length=100)
    review_date = models.DateField()
    sentiment = models.CharField(max_length=20, blank=True)
    source = models.CharField(max_length=50, default="BestBuy Canada")