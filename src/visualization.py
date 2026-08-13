"""Generate figures solely from replication output."""
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

def generate_figures(results, output_dir="figures"):
    target = Path(output_dir); target.mkdir(parents=True, exist_ok=True); sns.set_theme(style="whitegrid")
    for metric, filename, title in [("capacity", "capacity_by_scenario.png", "Seating capacity"), ("seating_utilization", "utilization_by_scenario.png", "Seating utilization"), ("customers_served", "customers_served_by_scenario.png", "Customers served"), ("average_wait_minutes", "waiting_time_by_scenario.png", "Average waiting time")]:
        fig, ax = plt.subplots(figsize=(7, 4)); sns.boxplot(data=results, x="scenario", y=metric, ax=ax); sns.stripplot(data=results, x="scenario", y=metric, color="black", alpha=.45, ax=ax); ax.set_title(title); ax.set_xlabel(""); fig.tight_layout(); fig.savefig(target / filename, dpi=160); plt.close(fig)
