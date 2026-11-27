# Lesson 4.2 — Query Rewriting

**Tag:** [demo] · **Block:** Concept 1 · **Day:** 4 — Generative Synthesis & Grounded Answer Engines

## Summary

The user's phrasing is often not the best phrasing for retrieval. This lesson
covers query rewriting and multi-query expansion: reformulating or generating
several variants of a question before retrieval so more relevant evidence
surfaces. We demo retrieval recall on a hard query before and after a rewrite,
showing a cheap step that noticeably improves what the generator has to work
with.

## Ties to

- Improves: the retrieval step feeding the RAG pipeline (Lesson 4.1).
- Uses: recall@k (Lesson 2.7) to show the gain.
