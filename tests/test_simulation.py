from src.config import ModelParameters
from src.scenarios import BASELINE
from src.simulation import run_replications, simulate

def test_reported_baseline_table_count_reconstructs_capacity():
    assert BASELINE.capacity == 18

def test_simulation_returns_bounded_metrics():
    result = simulate(BASELINE, ModelParameters(horizon_minutes=30), seed=7)
    assert result.customers_arrived >= result.customers_served
    assert 0 <= result.seating_utilization <= 1

def test_replications_are_repeatable():
    results = run_replications(BASELINE, 2, seed=11)
    assert len(results) == 2
    assert results[0] == simulate(BASELINE, seed=11)
