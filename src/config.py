"""Typed configuration for the reconstructed experiment.

Only counts and economic figures marked `reported` originate in the supplied
brief.  All timing/probability inputs are explicit modelling assumptions.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Scenario:
    name: str
    single_tables: int
    double_tables: int
    group_tables: int
    seats_single: int = 1
    seats_double: int = 2
    seats_group: int = 4

    @property
    def capacity(self) -> int:
        return (self.single_tables * self.seats_single + self.double_tables * self.seats_double
                + self.group_tables * self.seats_group)


@dataclass(frozen=True)
class ModelParameters:
    horizon_minutes: float = 180.0
    # Reconstructed assumptions: replace from observation/report when available.
    mean_interarrival_minutes: float = 3.5
    customer_mix: tuple = (("single", 10 / 52), ("couple", 26 / 52), ("group", 16 / 52))
    group_sizes: tuple = (("single", 1), ("couple", 2), ("group", 4))
    mean_order_minutes: float = 4.0
    mean_dining_minutes: float = 22.0
    max_wait_minutes: float = 25.0


REPLICATIONS = 30  # reconstructed-analysis choice, not a reported original methodology
ALPHA = 0.05
