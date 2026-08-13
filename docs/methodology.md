# Methodology

The simulation is a stochastic discrete-event model driven by a future-event calendar. It represents arrival, party classification, table selection, order plus dining delay, table release, queueing, and abandonment after a configurable maximum wait. A party receives the smallest currently available table that accommodates its size.

Each scenario is replicated independently with controlled seeds. Metrics include capacity, arrivals, customers served, unseated customers, mean/maximum waiting time, mean queue length, seat utilization, and table utilization. One-way ANOVA tests whether mean customers served differs by seating strategy; Tukey HSD is available through `src.anova_analysis` after a significant result.

This is a Python reconstruction because no original implementation or report PDF was supplied in the workspace.
