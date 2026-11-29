# Lesson 2.11 — ANN Under Real Constraints & Cluster Balance

**Tag:** [lab] · **Block:** Concept 2 → Lab 2 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

HNSW scored better on recall, yet Airbnb shipped an inverted-file (IVF) index.
This lesson explains why: constant price/availability updates blew up HNSW's
memory, and heavy geographic filtering combined poorly with graph traversal,
while IVF's clusters double as a filter. It also covers the subtler finding —
choosing Euclidean distance over dot product produced more balanced clusters
because the count-based features make vector magnitude meaningful. Learners then
reproduce both findings in Lab 2.2.

## Recall is not the decision

The natural way to choose an ANN index is to measure recall and pick the winner.
By that test HNSW (Lesson 2.4) wins — it posts the best recall@k. Airbnb shipped
IVF anyway. This lesson is about *why the winning metric lost*, because the real
decision depends on forces a recall test never sees: how often the data changes,
and how often queries carry a filter. Two findings, both reproduced in Lab 2.2.

## Finding 1 — cluster balance depends on the metric

IVF (**inverted file**) works by clustering the corpus once (k-means over the
vectors) and, at query time, searching only the few clusters nearest the query.
That is what makes it fast and what makes it filterable. But it has a failure
mode: if the clusters are wildly uneven — a few holding most of the vectors —
then "search the nearest clusters" either scans almost everything or misses most
candidates. **Balanced clusters are a precondition for IVF working well.**

Balance turned out to hinge on the *similarity metric* used for clustering,
because of what Airbnb's listing features are: **counts**, so a vector's
*magnitude* carries real information ("more of something").

- **Dot product ignores magnitude's effect on direction** and tends to pile
  vectors into a few dominant clusters — badly imbalanced.
- **Euclidean distance** accounts for magnitude as position in space and spreads
  vectors far more evenly.

In the lab's synthetic data the gap is stark: dot-product clustering produces a
max/min imbalance ratio around **1750**, Euclidean around **315** — roughly a 5×
improvement in balance from the metric choice alone. This is the same
cosine-vs-dot distinction from Lesson 2.1, now with a concrete production
consequence: when magnitude means something, the metric that respects it builds a
better index.

## Finding 2 — the ANN choice is a trade-off, not a recall contest

Now compare IVF against an HNSW-like graph index on three axes the lab measures.
Recall alone would end the discussion at the first row; the next two reverse the
verdict.

| Axis | Graph (HNSW-like) | IVF | Who wins |
|------|-------------------|-----|----------|
| Unfiltered recall@10 | ≈ 1.00 | ≈ 1.00 | Graph (by a hair) |
| Update cost (50 changes) | high | low | **IVF** |
| Filtered recall@10 (selective geo filter) | ≈ 0.71 | ≈ 0.99 | **IVF** |

**Updates.** Airbnb changes price and availability constantly, so listing vectors
change constantly. Updating one vector in IVF is cheap — reassign it to a cluster.
A graph index must re-link neighbors, which is far more work per update and grows
the memory footprint. Constant churn erodes the graph's advantage.

**Filters.** Most searches carry a geographic filter, so only a fraction of
listings are even eligible. This is where the indexes diverge:

- **IVF treats the cluster list as just another filter.** It intersects the probed
  clusters with the allowed set directly, so filtered retrieval stays strong —
  recall ≈ 0.99.
- **A graph index can only post-filter.** It walks the graph to a *bounded*
  candidate list (`ef` of them), then drops anything outside the filter. When the
  filter is selective, most of that bounded list is discarded and the result set
  *starves* — recall collapses to ≈ 0.71.

The graph cannot restrict its walk to the allowed region; it finds the globally
nearest vectors and then throws most of them away. IVF, by contrast, can aim its
search at the allowed clusters from the start.

## The lesson Airbnb's choice teaches

Judged on unfiltered recall — the obvious first metric — the graph index wins and
you ship the wrong thing. Judged on the operational reality of *constant updates
and selective filters*, IVF wins clearly. **The best offline metric pointed at
the wrong production choice**, and only modeling the real constraints revealed it.

That is also the module's closing wall. Embeddings solved Day 1's vocabulary
mismatch, but a single semantic lookup — however well indexed — still cannot
decide *which source* to search or break a complex request into parts. That gap
is what Day 3's routing and fan-out take up. Lab 2.2 has learners predict each of
these findings before running the checker, so the trade-off is felt, not just
read.

## Ties to

- Builds on: ANN & HNSW (Lesson 2.4) and the Airbnb case (Lesson 2.8).
- Lab: built hands-on in Lab 2.2.
