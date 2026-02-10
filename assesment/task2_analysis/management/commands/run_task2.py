from django.core.management.base import BaseCommand
from task2_analysis.loader import load_data
from task2_analysis.eda import run_eda
from task2_analysis.text_mining import extract_tags
from task2_analysis.clustering import run_clustering
from task2_analysis.visualization import generate_plots

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        load_data()
        run_eda()
        extract_tags()
        run_clustering()
        generate_plots()
        self.stdout.write("Task 2 completed")
