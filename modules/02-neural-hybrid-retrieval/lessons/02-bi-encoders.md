# Lesson 2.2 — Bi-Encoders

**Tag:** [lab] · **Block:** Concept 1 → Lab 1 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

A bi-encoder embeds the query and each document *separately*, so document
vectors can be computed ahead of time and only the query is encoded at search
time. That separation is what makes dense retrieval fast enough for first-stage
search over large collections. This lesson explains the architecture and its
latency payoff, which reappears in the Airbnb case study's offline/online tower
split and feeds the hands-on retriever in Lab 1.

## Ties to

- Builds on: embeddings & similarity (Lesson 2.1).
- Contrast with: cross-encoders (Lesson 2.3).
- Lab: built hands-on in Lab 2.1.
