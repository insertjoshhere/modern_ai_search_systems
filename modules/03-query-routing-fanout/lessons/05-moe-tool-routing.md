# Lesson 3.5 — Mixture-of-Experts & Tool Routing

**Tag:** [demo] · **Block:** Concept 1 · **Day:** 3 — Learned Query Routing & Fan-Out

## Summary

Routing isn't unique to search backends — it's the same idea that powers
Mixture-of-Experts (MoE) models, which route each input to a subset of
specialized sub-networks, and LLM tool/function calling, which routes a request
to the right API. This lesson draws the parallel explicitly and demos a tiny
gating function sending inputs to different "experts," so learners see that
"decide where this goes" is one recurring pattern at several scales.

## Ties to

- Generalizes: source selection (Lesson 3.2).
