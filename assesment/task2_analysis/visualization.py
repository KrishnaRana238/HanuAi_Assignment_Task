import pandas as pd
import matplotlib.pyplot as plt
from .models import Incident

def generate_plots():
    df = pd.DataFrame(Incident.objects.all().values())

    df["issue_type"].value_counts().plot(kind="bar")
    plt.title("Issue Type Distribution")
    plt.tight_layout()
    plt.savefig("issue_type.png")
    plt.clf()

    df["cluster"].value_counts().plot(kind="bar")
    plt.title("Cluster Distribution")
    plt.tight_layout()
    plt.savefig("cluster_distribution.png")
    plt.clf()
