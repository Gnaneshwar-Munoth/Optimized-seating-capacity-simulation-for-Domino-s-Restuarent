"""Stochastic discrete-event seating model using a future-event calendar.

Customers arrive, request a fitting table, order, dine, and release the table.
Queue abandonment represents customers leaving when their wait exceeds the configured limit.
"""
from __future__ import annotations
import heapq
import random
from collections import deque
from dataclasses import dataclass
from .config import ModelParameters, Scenario


@dataclass
class RunResult:
    scenario: str; capacity: int; customers_arrived: int; customers_served: int
    customers_unseated: int; average_wait_minutes: float; maximum_wait_minutes: float
    average_queue_length: float; seating_utilization: float; table_utilization: float


def _choice(rng, weighted):
    point, total = rng.random(), 0.0
    for value, probability in weighted:
        total += probability
        if point <= total:
            return value
    return weighted[-1][0]


def simulate(scenario: Scenario, params: ModelParameters = ModelParameters(), seed: int | None = None) -> RunResult:
    rng = random.Random(seed)
    events, queue = [], deque()
    time = last_time = area_queue = occupied_seat_minutes = occupied_table_minutes = 0.0
    served = unseated = arrived = 0; waits = []; available = [scenario.seats_single] * scenario.single_tables + [scenario.seats_double] * scenario.double_tables + [scenario.seats_group] * scenario.group_tables
    heapq.heappush(events, (rng.expovariate(1 / params.mean_interarrival_minutes), 0, "arrival", None))
    sequence = 1
    def assign_waiters(now):
        nonlocal served, unseated, sequence
        changed = True
        while changed and queue:
            changed = False
            party, entered = queue[0]
            if now - entered > params.max_wait_minutes:
                queue.popleft(); unseated += 1; changed = True; continue
            choices = [(s, i) for i, s in enumerate(available) if s >= party]
            if choices:
                seats, idx = min(choices); queue.popleft(); served += 1; waits.append(now - entered)
                available[idx] = 0
                dwell = rng.expovariate(1 / params.mean_order_minutes) + rng.expovariate(1 / params.mean_dining_minutes)
                heapq.heappush(events, (now + dwell, sequence, "departure", (idx, seats))); sequence += 1; changed = True
    while events:
        time, _, kind, payload = heapq.heappop(events)
        if time > params.horizon_minutes:
            break
        elapsed = time - last_time; area_queue += len(queue) * elapsed
        occupied_seat_minutes += (scenario.capacity - sum(available)) * elapsed
        occupied_table_minutes += sum(1 for s in available if s == 0) * elapsed
        last_time = time
        if kind == "arrival":
            arrived += 1
            customer = _choice(rng, params.customer_mix)
            party = dict(params.group_sizes)[customer]
            queue.append((party, time))
            heapq.heappush(events, (time + rng.expovariate(1 / params.mean_interarrival_minutes), sequence, "arrival", None)); sequence += 1
        else:
            idx, seats = payload; available[idx] = seats
        assign_waiters(time)
    unseated += len(queue)
    denominator = max(last_time, 1.0)
    return RunResult(scenario.name, scenario.capacity, arrived, served, unseated,
                     sum(waits)/len(waits) if waits else 0.0, max(waits, default=0.0),
                     area_queue/denominator, occupied_seat_minutes/(scenario.capacity*denominator),
                     occupied_table_minutes/(len(available)*denominator))


def run_replications(scenario, replications, params=ModelParameters(), seed=2024):
    return [simulate(scenario, params, seed + i) for i in range(replications)]
