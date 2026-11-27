# Lesson 3.4 — Fan-Out & Recombination

**Tag:** [lab] · **Block:** Concept 1 → Lab 1 · **Day:** 3 — Learned Query Routing & Fan-Out

## Summary

Once a question is decomposed, its sub-queries can run in parallel — a
scatter-gather or fan-out pattern — and their results must be recombined into a
single coherent answer. This lesson covers how fan-out cuts latency for
multi-part questions and the often-overlooked recombination step, where partial
results are merged and conflicts resolved. Together with decomposition and
source selection, it completes the core router built in Lab 1.

## Ties to

- Builds on: decomposition (Lesson 3.3) and source selection (Lesson 3.2).
- Lab: built hands-on in Lab 3.1.
