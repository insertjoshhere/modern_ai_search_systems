# Lesson 2.9 — Two-Tower Architecture

**Tag:** [lecture] · **Block:** Concept 2 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

Airbnb's EBR uses a two-tower model: one tower encodes the listing, another
encodes the query, and their embeddings are compared. The key engineering move
is that the listing tower is computed offline in a daily batch job, so only the
small query tower runs at request time. This lesson connects that design back to
the bi-encoder idea from the morning and shows how the architecture *is* the
latency strategy.

## Ties to

- Builds on: bi-encoders (Lesson 2.2) and the Airbnb case framing (Lesson 2.8).
