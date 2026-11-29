# Lesson 2.7 — Retrieval Evaluation

**Tag:** [demo] · **Block:** Concept 1 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

Day 1 introduced IR metrics; here we apply them to neural and hybrid retrieval.
This lesson focuses on recall@k as the first-stage retrieval metric (did the
right documents make the candidate set at all?) and on how to measure
re-ranking quality separately. We compute recall@k for a dense run versus a
hybrid run so the fusion gain is a number, not a claim — the same measurement
discipline used to justify Lab 1's success criterion.

## Different stages, different metrics

The two-stage pattern (retrieve, then re-rank) needs two different measurements,
because the stages have different jobs:

- **First-stage retrieval** (bi-encoder, BM25, hybrid) must *not miss* the
  relevant documents. Its metric is **recall@k**: did the right documents make
  the candidate set at all?
- **Re-ranking** (cross-encoder) must *order* the candidates well. Its metrics
  are the order-sensitive ones from Module 1 — MRR and nDCG (Lesson 1.5).

The crucial asymmetry: a re-ranker can only reorder what the first stage handed
it. **If a relevant document never makes the candidate set, no re-ranker can
recover it** — the loss is permanent. That is why recall@k is the metric that
guards the first stage, and why first-stage retrieval optimizes for recall, not
precision.

## Recall@k for first-stage retrieval

Recall@k is the fraction of all relevant documents that appear in the top `k`
(Lesson 1.5), with `k` set to the candidate-set size the re-ranker will consume
— often 100 or 1000, far larger than the handful a user sees. A high recall@100
says "the good documents are in the pool; now the re-ranker can do its job."

Measuring it turns the module's central claim — hybrid beats either retriever
alone — into a number instead of an assertion.

## Worked comparison: dense vs. hybrid

Take a query with **5 relevant documents** and look at which land in each
retriever's top 10:

| retriever | relevant found in top 10 | recall@10 |
|-----------|--------------------------|-----------|
| Dense only | R1, R2, R3 (3 of 5) | 0.60 |
| Hybrid (dense + BM25 + RRF) | R1, R2, R3, R4, R5 (5 of 5) | **1.00** |

Dense alone misses R4 and R5 — suppose those are documents keyed on an exact
identifier that embeddings blurred (Lesson 2.5). Fusing in BM25, which matches
those tokens exactly, pulls them into the candidate set, and recall@10 climbs
from 0.60 to 1.00. That `+0.40` is the fusion gain, measured — exactly Lab 2.1's
success criterion: the fused ranking must beat either retriever alone.

## Measuring the re-rank separately

Re-ranking is evaluated on a different axis. Hold the candidate set fixed and
compare the order before and after the cross-encoder. Because the set is
unchanged, **recall@k stays flat** — the re-ranker adds no new documents — while
**MRR and nDCG rise** as relevant documents move toward the top. Watching recall
hold steady while nDCG improves is how you confirm a re-ranker is doing its job
(improving placement) and not accidentally being credited for first-stage
coverage. Keeping the two measurements separate keeps the two stages honest.

## Ties to

- Builds on: evaluation metrics (Lesson 1.5).
- Measures: hybrid retrieval (Lesson 2.5) in Lab 2.1.
