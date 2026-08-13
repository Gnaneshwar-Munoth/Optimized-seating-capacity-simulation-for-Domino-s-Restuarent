import pandas as pd
from src.anova_analysis import one_way_anova

def test_anova_returns_decision():
    frame = pd.DataFrame({"scenario": ["A"] * 3 + ["B"] * 3, "customers_served": [1, 2, 1, 9, 10, 9]})
    result = one_way_anova(frame, "customers_served")
    assert result["p_value"] < .05
    assert result["reject_null"]
