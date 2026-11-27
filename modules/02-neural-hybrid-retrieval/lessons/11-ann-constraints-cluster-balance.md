# Lesson 2.11 — ANN Under Real Constraints & Cluster Balance

**Tag:** [lab] · **Block:** Concept 2 → Lab 2 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

HNSW scored better on recall, yet Airbnb shipped an inverted-file (IVF) index.
This lesson explains why: constant price/availability updates blew up HNSW's
memory, and heavy geographic filtering combined poorly with graph traversal,
while IVF's clusters double as a filter. It also covers the subtler finding —
choosing Euclidean distance over dot product produced more balanced clusters
because the count-based features make vector magnitude meaningful. Learners then
reproduce both findings in Lab 2.2.

## Ties to

- Builds on: ANN & HNSW (Lesson 2.4) and the Airbnb case (Lesson 2.8).
- Lab: built hands-on in Lab 2.2.
