"""Scenario catalogue.

Baseline table counts (2 single, 4 double, 2 group) are reported in the brief.
Seat counts and the proposed double-decker layout are reconstruction assumptions.
"""
from .config import Scenario

BASELINE = Scenario("Baseline", single_tables=2, double_tables=4, group_tables=2)
OPTIMIZED = Scenario("Proposed double-decker", single_tables=2, double_tables=6, group_tables=4)
SCENARIOS = (BASELINE, OPTIMIZED)
