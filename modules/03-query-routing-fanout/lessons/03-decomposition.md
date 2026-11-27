# Lesson 3.3 — Query Decomposition

**Tag:** [lab] · **Block:** Concept 1 → Lab 1 · **Day:** 3 — Learned Query Routing & Fan-Out

## Summary

A single similarity lookup can't answer a question that has several parts or
needs facts chained together. This lesson covers decomposition: breaking a
complex query into smaller, independently answerable sub-questions, and planning
how they relate. Good decomposition is what makes multi-hop questions tractable
and is the setup for running those sub-questions in parallel.

## Ties to

- Builds on: routing policy (Lesson 3.1).
- Feeds: fan-out (Lesson 3.4); built in Lab 3.1.
