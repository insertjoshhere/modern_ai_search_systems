# Lesson 2.5 — Hybrid Retrieval & Reciprocal Rank Fusion

**Tag:** [lab] · **Block:** Concept 1 → Lab 1 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

Dense retrieval understands meaning but can miss exact rare identifiers — a
product code, an error number, a proper name — that lexical search nails. The
mature answer is hybrid: run both and fuse their rankings. This lesson covers
why neither alone is enough and introduces Reciprocal Rank Fusion (RRF), a
simple, robust way to combine ranked lists without tuning score scales. It is
the core build of Lab 1 and the defining idea of the module.

## Ties to

- Combines: dense bi-encoder retrieval (Lesson 2.2) with Day 1 BM25 (Lesson 1.4).
- Lab: built hands-on in Lab 2.1.
