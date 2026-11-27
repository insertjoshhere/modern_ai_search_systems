# Lesson 3.1 — Routing as a Decision Policy

**Tag:** [lecture] · **Block:** Concept 1 · **Day:** 3 — Learned Query Routing & Fan-Out

## Summary

Once you have more than one place to look, something has to decide where a query
should go. This lesson frames routing as a decision policy: given a query, pick
what to ask, which backend to ask, and in what order. We contrast hand-written
heuristic routers (fast to build, brittle) with learned routers (adaptive,
data-hungry), establishing the vocabulary for the rest of the day and the RL
framing that justifies the cost-aware lab.

## Ties to

- Feeds: source selection (Lesson 3.2) and routing-as-RL (Lesson 3.7).
