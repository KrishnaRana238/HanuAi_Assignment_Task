import pandas as pd
from .models import Incident

def run_eda():
    df = pd.DataFrame(Incident.objects.all().values())
    df.describe(include="all").to_excel("task2_eda_summary.xlsx")
