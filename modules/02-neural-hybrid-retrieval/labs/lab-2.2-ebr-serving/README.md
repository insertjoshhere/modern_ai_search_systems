# Lab 2.2 — Why Airbnb shipped IVF over HNSW

**Module:** Era 2 — Neural & Hybrid Retrieval
**Estimated time:** 2–3 hours
**Prerequisites:** Lab 2.1 (hybrid retrieval, which builds an HNSW index); comfort with numpy arrays

## Goal

You'll re-run the central engineering decision from Airbnb's
[Embedding-Based Retrieval write-up](https://airbnb.tech/ai-ml/embedding-based-retrieval-for-airbnb-search/):
a graph index (HNSW) scored better on recall, yet they shipped an inverted-file
index (IVF). By implementing both on a small synthetic dataset, you'll see *why*
recall alone pointed at the wrong choice — and why the similarity function
(dot product vs. Euclidean) quietly decides how good IVF can even be.

This is the module's "theory meets production" lab: the same bi-encoder, ANN,
and similarity ideas from the README, but under the operational forces that
actually drive the decision.

## Background

Read the [Era 2 case study](../../README.md#case-study-embedding-based-retrieval-at-airbnb)
first. The two findings you'll reproduce:

1. **Cluster balance depends on the metric.** IVF clusters the corpus once and
   searches only the nearest clusters. If clusters are wildly uneven, retrieval
   quality suffers. Airbnb found **Euclidean distance** gave far more balanced
   clusters than **dot product**, because their listing features are count-based
   so *magnitude* matters — and dot product ignores magnitude.
2. **Choosing an ANN index is a trade-off, not a recall contest.** A graph index
   can win raw recall but lose once you account for (a) **frequent updates**
   (Airbnb constantly changes price/availability) and (b) **selective filters**
   (most searches have a geographic filter). IVF's clusters double as a filter;
   a graph index can only post-filter a bounded candidate list, which starves
   results when the filter is selective.

Relevant glossary terms: **bi-encoder**, **HNSW**, **ANN**
(see [`../../../../resources/glossary.md`](../../../../resources/glossary.md)).

> The ANN indexes here are tiny, readable stand-ins, not production
> implementations. They emulate the *properties* that matter for the decision
> (recall, update cost, filter behavior), which is what the lab is about.

## Provided

```
lab-2.2-ebr-serving/
├── README.md            # this file
├── run_lab.py           # checker: runs your code and verifies the findings
├── starter/
│   ├── ebr.py           # <- you edit this (four TODOs)
│   └── data.py          # synthetic dataset (no edits needed)
└── reference/
    ├── ebr.py           # full solution (peek only if stuck)
    └── data.py
```

The dataset (`data.py`) fabricates listing/query embeddings whose **magnitude**
carries information (count-based features), grouped into geographic regions so
filters mean something. It's numpy-only and deterministic.

## Tasks

Open `starter/ebr.py` and complete the four TODOs:

1. **TODO 1a/1b — `assign_clusters`.** Implement nearest-centroid assignment for
   both `"euclidean"` (by L2 distance) and `"dot"` (by dot product). This powers
   the k-means that reveals the cluster-balance difference.
2. **TODO 2 — `IVFIndex.search`.** Gather candidates from the probed clusters,
   intersect with the `allowed` filter set, score, and return the top-k. This is
   where "the cluster list *is* the filter."
3. **TODO 3 — `GraphIndex.search`.** Emulate bounded exploration then
   post-filtering: keep the top-`ef` candidates **first**, then drop anything
   outside `allowed`. The ordering is the whole point.

Then run it:

```bash
cd starter
python ebr.py          # should print both findings
cd ..
python run_lab.py      # checks your starter against the expected relationships
```

## Success criterion

`python run_lab.py` prints four `[PASS]` lines and
`All checks passed.` The checker verifies the *relationships*, not exact
numbers:

- Euclidean clusters are more balanced than dot-product clusters.
- The graph index's unfiltered recall ≥ IVF's.
- The graph index's update cost > IVF's.
- IVF beats the graph index on selective-filter recall by a clear margin
  (> 0.10).

On the reference solution these come out roughly: dot-product imbalance ≈ 1756
vs. Euclidean ≈ 315; unfiltered recall ≈ 1.000 vs. 0.999; update cost ≈ 6 ms vs.
0.8 ms; filtered recall ≈ 0.71 (graph) vs. 0.99 (IVF). Your exact numbers will
vary slightly by machine; only the directions are checked.

## Stretch goals (optional)

- **Sweep `nprobe` and `ef`.** Plot filtered recall and latency as each grows.
  Where does the graph index finally catch up on filtered recall, and what does
  it cost?
- **Make the filter less selective** (fewer regions in `data.py`). At what
  selectivity does the graph index's post-filtering stop hurting?
- **Add a hybrid fallback.** When IVF returns fewer than `k` filtered results,
  back off to a wider `nprobe`. Does this remove the last recall gap?

## What to submit

Your completed `starter/ebr.py` and a short write-up answering:

- Which specific constraints made Airbnb pick IVF despite HNSW's better recall,
  and which would *not* apply to a small, static, unfiltered corpus?
- Era 1 hit a wall on vocabulary mismatch, which embeddings (this era) solved.
  Which new wall did this lab expose in the *serving* of embeddings, and how
  does it motivate the routing ideas of Era 3?
