# Lesson 4.7 — Single-Pass Error Propagation

**Tag:** [lecture] · **Block:** Concept 2 · **Day:** 4 — Generative Synthesis & Grounded Answer Engines

## Summary

In a single-pass pipeline, an early mistake — a bad retrieval, a misread
passage — flows straight into the final answer with no chance to correct it.
This lesson covers how errors propagate when there's no verification or
backtracking step, and why that structural limitation, not just model quality,
caps single-pass RAG. It is the wall that motivates Day 5's treatment of
reasoning as a search that can branch and backtrack.

## Ties to

- Limitation of: the RAG pipeline (Lesson 4.1).
- Motivates: Day 5 (search in reasoning space).
