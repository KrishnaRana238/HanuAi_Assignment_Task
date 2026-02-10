from django.core.management.base import BaseCommand
from task1_scraping.scraper import scrape_from_html
from task1_scraping.sentiment import analyze_sentiment
from task1_scraping.export import export_reviews

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        print("Scraping from saved HTML...")
        scrape_from_html()

        print("Running sentiment analysis...")
        analyze_sentiment()

        print("Exporting results...")
        export_reviews()

        print("Task 1 completed successfully")
