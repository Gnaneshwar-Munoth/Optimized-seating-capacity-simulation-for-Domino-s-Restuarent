"""Metric helpers kept independent of the simulation engine."""

def percentage_improvement(baseline: float, improved: float) -> float:
    if baseline <= 0:
        raise ValueError("Baseline must be positive.")
    return (improved - baseline) / baseline * 100


def capacity_summary(baseline, optimized):
    increase = optimized.capacity - baseline.capacity
    return {"baseline_capacity": baseline.capacity, "optimized_capacity": optimized.capacity,
            "absolute_increase": increase,
            "percentage_increase": percentage_improvement(baseline.capacity, optimized.capacity)}
