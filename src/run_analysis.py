"""CLI entry point for the reconstructed simulation study."""
from pathlib import Path
import json
import pandas as pd
from .anova_analysis import one_way_anova
from .config import ALPHA, REPLICATIONS
from .economic_analysis import analyse_economics
from .metrics import capacity_summary
from .scenarios import BASELINE, OPTIMIZED, SCENARIOS
from .simulation import run_replications
from .visualization import generate_figures

def main():
    records = []
    for scenario in SCENARIOS:
        records.extend(vars(r) for r in run_replications(scenario, REPLICATIONS))
    results = pd.DataFrame(records); Path("results").mkdir(exist_ok=True)
    results.to_csv("results/replications.csv", index=False)
    anova = one_way_anova(results, "customers_served", ALPHA)
    payload = {"capacity": capacity_summary(BASELINE, OPTIMIZED), "anova_customers_served": anova, "economics": analyse_economics()}
    Path("results/summary.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    generate_figures(results)
    print(results.groupby("scenario").mean(numeric_only=True).round(3).to_string())
    print("\nANOVA (customers served):", json.dumps(anova, indent=2))
    print("\nCapacity:", json.dumps(payload["capacity"], indent=2))
if __name__ == "__main__": main()
