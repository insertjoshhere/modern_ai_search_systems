# Lesson 5.4 — Self-Consistency

**Tag:** [demo] · **Block:** Concept 1 · **Day:** 5 — Search in Reasoning Space

## Summary

Before full tree search, there's a cheap trick that often helps: sample several
independent reasoning chains and take the majority answer. This lesson presents
self-consistency as a baseline form of search-by-sampling and demos single-sample
accuracy versus a vote across a few problems, so learners see the value of
exploring multiple paths before investing in the heavier Tree-of-Thoughts
machinery.

## Ties to

- Baseline for: Tree-of-Thoughts (Lesson 5.2).
- A simple form of: a verifier (Lesson 5.5), via voting.
