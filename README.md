# Optimized Seating Capacity Simulation for Domino's Restaurant

Python-based Discrete Event Simulation and ANOVA Analysis

## Project overview

This repository reconstructs a Jan–Apr 2024 operations-research project on peak-hour congestion in the shared Domino's and Keventers seating area at IIT Kharagpur. It is an executable Python reconstruction—not a claim that generated outputs are the original project measurements.

## Problem and objectives

Limited shared seating can cause queues, poor utilization, and customers leaving during peak hours. The model compares a reported baseline table mix with a configurable proposed double-decker layout to assess capacity, customer flow, waiting, utilization, and economic feasibility.

## Evidence boundary

The workspace contained no original code, dataset, or PDF report. The supplied brief is the only available source. Report-stated values and reconstruction assumptions are separated in [docs/assumptions.md](docs/assumptions.md). In particular, generated metrics, ANOVA output, and capacity improvement are **reconstructed simulation results**; they are not historical results.

## Simulation model

Customers arrive during a peak window, are classified as single/couple/group, choose the smallest fitting available table, experience order and dining delays, and release the table on departure. Parties queue when no suitable table exists and leave when their configured wait limit expires. The event calendar supports reproducible independent replications.

## Seating strategies

| Scenario | Table mix | Status |
| --- | --- | --- |
| Baseline | 2 single, 4 double, 2 group | Counts stated in supplied brief |
| Proposed double-decker | 2 single, 6 double, 4 group | Configurable reconstruction assumption |

Seat-per-table values (1/2/4) are also documented assumptions. Change scenarios in `src/scenarios.py` when the report dimensions become available.

## Run the analysis

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m src.run_analysis
pytest
jupyter notebook notebooks/seating_simulation_analysis.ipynb
```

The analysis writes `results/replications.csv`, `results/summary.json`, and four generated figures. The console reports capacity comparison and a one-way ANOVA of replicated customers served (H0: all scenario means are equal; α = 0.05). ANOVA reports an F-statistic, p-value, and decision generated from actual runs.

## Metrics and economic analysis

The model calculates capacity, customers served/unseated, mean and maximum waiting time, mean queue length, seat utilization, and table utilization. The economic module preserves the brief's reported ₹44,000/₹50,000 revenues and approximately ₹200,000 investment, then transparently recalculates incremental contribution and payback. Additional operating cost defaults to zero until sourced.

## Limitations

Original distributions, proposed-layout dimensions, raw observations, original results, and the report PDF were unavailable. Do not treat the default timing inputs, the optimized layout, or outputs as historical evidence. Replace them with approved report/observation values before making an operational recommendation.

## Repository layout

`src/` contains the simulation, scenario catalogue, metrics, ANOVA, economic analysis, visualizations, and CLI. `tests/` validates core behavior. `docs/` records methodology and evidence boundaries.

## GitHub readiness

The repository includes a license, `.gitignore`, modular code, tests, reproducible commands, and privacy guidance. Before publishing, review generated outputs and replace reconstruction assumptions if the original report is available.
