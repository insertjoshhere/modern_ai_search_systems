# Lesson 3.2 — Source Selection

**Tag:** [lab] · **Block:** Concept 1 → Lab 1 · **Day:** 3 — Learned Query Routing & Fan-Out

## Summary

Different questions are answered best by different backends: structured facts by
SQL, semantic matches by a vector store, fresh or niche information by a web or
tool API. This lesson covers how a router reads features of a (sub-)query to
choose the right source, and why sending everything to one backend leaves
answers on the table. It is the decision each sub-query in Lab 1 has to make
correctly.

## Ties to

- Builds on: routing policy (Lesson 3.1).
- Lab: built hands-on in Lab 3.1.
