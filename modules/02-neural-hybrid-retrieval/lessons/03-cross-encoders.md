# Lesson 2.3 — Cross-Encoders

**Tag:** [demo] · **Block:** Concept 1 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

A cross-encoder feeds the query and a document through the model *together*,
letting them attend to each other for a much more accurate relevance judgment —
at a cost too high to run over a whole corpus. The standard pattern is therefore
two-stage: a fast bi-encoder retrieves candidates, a cross-encoder re-ranks the
top few. This lesson demos a re-rank over a small candidate set so learners see
the ordering improve and feel the accuracy-vs-cost trade-off that defines when
each encoder is the right tool.

## Ties to

- Contrast with: bi-encoders (Lesson 2.2).
- Uses: evaluation metrics (Lesson 1.5) to show the re-rank gain.
