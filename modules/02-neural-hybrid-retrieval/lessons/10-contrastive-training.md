# Lesson 2.10 — Contrastive Training & Hard Negatives

**Tag:** [lecture] · **Block:** Concept 2 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

The two towers are trained with contrastive learning: pull a query and a
relevant (positive) item together in vector space, push irrelevant (negative)
items apart. This lesson explains how Airbnb built (positive, negative) pairs
from user trips — the booked listing as positive, seen-but-not-booked listings
as negatives — and why *hard* negatives matter: random negatives make the task
too easy and the embedding space learns little. It's a concrete lesson in how
training-data design, not just architecture, determines retrieval quality.

## Ties to

- Trains: the two-tower model (Lesson 2.9).
