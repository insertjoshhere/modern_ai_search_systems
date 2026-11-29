# Lesson 2.4 — ANN Search & HNSW

**Tag:** [lab] · **Block:** Concept 1 → Labs 1 & 2 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

Exact nearest-neighbor search over millions of vectors is too slow, so real
systems use Approximate Nearest Neighbor (ANN) indexes that trade a little
recall for a large speed-up. This lesson introduces ANN and the HNSW
(Hierarchical Navigable Small World) graph index, and frames the central
speed/recall trade-off that every vector database exposes. It underpins both of
the day's labs — the hybrid retriever and the IVF-vs-HNSW serving comparison.

## Why exact search doesn't scale

Bi-encoders give every document a vector; search means finding the vectors
nearest the query (Lesson 2.1). The obvious way — compare the query against every
document and keep the closest — is **exact** nearest-neighbor search. It is also
`O(N)` per query: a million documents means a million similarity computations,
every time. At web scale, with high-dimensional vectors, that is far too slow for
interactive search.

The key realization: we almost never need the *exact* nearest neighbors. If the
true top-10 and our returned top-10 overlap in 9 of 10 cases, the user cannot
tell. **Approximate Nearest Neighbor (ANN)** search trades a small, measurable
loss in recall for an enormous speed-up — often from linear to roughly
logarithmic time per query.

## The speed/recall trade-off

This trade-off is the single most important thing to internalize about vector
search, because every ANN index exposes a knob for it:

- Turn the knob toward **speed**: the index explores fewer candidates, queries
  are faster, and recall drops (it sometimes misses a true neighbor).
- Turn it toward **recall**: the index explores more, recall approaches exact
  search, and queries slow down.

There is no free lunch — only a dial. ANN does not *find* the exact answer
faster; it *stops looking early* in a cleverly chosen region. The whole craft is
choosing a region likely to contain the true neighbors so that stopping early
rarely hurts.

## HNSW: navigating a graph of vectors

**HNSW (Hierarchical Navigable Small World)** is the most common graph-based ANN
index. The intuition is a layered network of shortcuts:

- Every vector is a node, linked to a handful of its near neighbors.
- Layers stack like a skip list: the top layer has a few nodes with long-range
  links, each lower layer adds more nodes and shorter links.
- A search enters at the top, greedily hops toward the query along the sparse
  long-range links to land in the right neighborhood fast, then descends layer by
  layer, refining to local neighbors.

It is the same idea as an express train (cover distance quickly) followed by a
local one (stop at the right station). The search never visits most of the graph,
which is where the speed comes from.

HNSW's knob is **`ef`** (the size of the candidate list it keeps while
exploring): larger `ef` means more thorough exploration — higher recall, slower
queries. That single parameter is the speed/recall dial for this index.

## Why this matters for the day's labs

HNSW usually posts excellent recall, which makes it the obvious first choice.
Both labs build on this lesson, but they pull in opposite directions:

- **Lab 2.1** builds an HNSW index as the dense half of a hybrid retriever, where
  its high recall is exactly what you want.
- **Lab 2.2** shows HNSW is *not* automatically the right production choice:
  once you add constant updates and selective filters, a cluster-based index
  (IVF) can win despite lower raw recall (Lesson 2.11).

Holding both facts at once — HNSW is excellent *and* often the wrong pick — is
the point the module is building toward.

## Ties to

- Builds on: embeddings & similarity (Lesson 2.1).
- Lab: feeds Lab 2.1 (build an index) and Lab 2.2 (trade-off analysis).
