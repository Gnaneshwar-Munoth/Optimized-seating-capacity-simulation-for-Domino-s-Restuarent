"""One-way ANOVA and optional Tukey HSD for independent replications."""
from __future__ import annotations
import pandas as pd
from scipy.stats import f_oneway
from statsmodels.stats.multicomp import pairwise_tukeyhsd


def one_way_anova(results: pd.DataFrame, metric: str, alpha: float = 0.05) -> dict:
    groups = [group[metric].to_numpy() for _, group in results.groupby("scenario")]
    if len(groups) < 2 or any(len(group) < 2 for group in groups):
        raise ValueError("ANOVA needs at least two scenarios with two replications each.")
    statistic, p_value = f_oneway(*groups)
    return {"metric": metric, "f_statistic": float(statistic), "p_value": float(p_value),
            "alpha": alpha, "reject_null": bool(p_value < alpha),
            "interpretation": "Reject H0: at least one scenario mean differs." if p_value < alpha else "Fail to reject H0 at the chosen alpha."}


def tukey_if_significant(results: pd.DataFrame, metric: str, anova: dict):
    if not anova["reject_null"]:
        return None
    return pairwise_tukeyhsd(results[metric], results["scenario"], alpha=anova["alpha"])
