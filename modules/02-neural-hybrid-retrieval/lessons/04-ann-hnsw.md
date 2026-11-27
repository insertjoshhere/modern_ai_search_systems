# Lesson 2.4 — ANN Search & HNSW

**Tag:** [lab] · **Block:** Concept 1 → Labs 1 & 2 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

Exact nearest-neighbor search over millions of vectors is too slow, so real
systems use Approximate Nearest Neighbor (ANN) indexes that trade a little
recall for a large speed-up. This lesson introduces ANN and the HNSW
(Hierarchical Navigable Small World) graph index, and frames the central
speed/recall trade-off that every vector database exposes. It underpins both of
the day's labs — the hybrid retriever and the IVF-vs-HNSW serving comparison.

## Ties to

- Builds on: embeddings & similarity (Lesson 2.1).
- Lab: feeds Lab 2.1 (build an index) and Lab 2.2 (trade-off analysis).
