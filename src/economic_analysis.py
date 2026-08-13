"""Reported and recalculated economic figures; no simulated revenue is asserted."""
from dataclasses import dataclass

@dataclass(frozen=True)
class EconomicInputs:
    revenue_before: float = 44000
    revenue_after: float = 50000
    investment: float = 200000
    additional_operating_cost_per_day: float = 0
    operating_days_per_month: int = 30

def analyse_economics(inputs=EconomicInputs()):
    daily = inputs.revenue_after - inputs.revenue_before - inputs.additional_operating_cost_per_day
    return {"reported_revenue_before": inputs.revenue_before, "reported_revenue_after": inputs.revenue_after,
            "additional_revenue": inputs.revenue_after - inputs.revenue_before, "investment": inputs.investment,
            "daily_contribution": daily, "monthly_contribution": daily * inputs.operating_days_per_month,
            "payback_days": inputs.investment / daily if daily > 0 else None}
