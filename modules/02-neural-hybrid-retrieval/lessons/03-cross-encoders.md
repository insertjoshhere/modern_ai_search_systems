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

## The core move: encode together

A cross-encoder is the mirror image of a bi-encoder. Instead of embedding the
query and document separately and comparing vectors, it concatenates them and
feeds the pair through the model as a single input:

```
[query] [SEP] [document] ──▶ [encoder] ──▶ relevance score (0–1)
```

Because they share one forward pass, every word of the query can *attend to*
every word of the document inside the model. It can notice that the query's "how
to reset" lines up with the document's "press and hold for 10 seconds" — a
connection a bi-encoder can never make, because by the time the two vectors meet,
each has already been compressed in isolation. The output is a single relevance
score, not a reusable embedding.

## Why it can't scale — and the pattern that saves it

That joint encoding is also the problem. The score depends on *both* inputs, so
nothing can be precomputed: for a corpus of `N` documents you would need `N`
model passes *per query*, each far heavier than a vector lookup. On a million
documents that is a non-starter.

So cross-encoders are never used to search a whole corpus. The standard pattern
is **two stages** (retrieve-then-rerank):

```
query
  │
  ▼  bi-encoder over the whole corpus (cheap, Lesson 2.2)
top ~100 candidates
  │
  ▼  cross-encoder over just those 100 (expensive, accurate)
re-ranked top 10
```

The bi-encoder's job is *recall* — make sure the good documents are somewhere in
the candidate set. The cross-encoder's job is *precision* — put the best of that
set on top. Each is spent where it is strong, and the `N` expensive passes
collapse to ~100. This is the same cheap-broad-first, expensive-precise-last
funnel from Module 1's PageRank discussion, now inside neural retrieval.

## Seeing the re-rank gain

The demo re-ranks a small candidate set and watches the ordering change. A
typical pattern: the bi-encoder puts a loosely-related document at rank 1 because
its overall topic vector is close, while the true answer sits at rank 4; the
cross-encoder, able to read query and document together, promotes the true answer
to the top. Measured with the Module 1 metrics (Lesson 1.5), MRR and nDCG rise
even though *recall@k is unchanged* — the same documents, reordered. That is the
signature of a re-ranking win: it improves placement, not coverage, which is
exactly why it sits downstream of a recall-focused first stage.

## When to reach for each

| | Bi-encoder | Cross-encoder |
|---|---|---|
| Encoding | Query and doc separately | Query and doc together |
| Precompute docs? | Yes | No |
| Cost per query | 1 pass + lookup | One pass per candidate |
| Strength | Fast, scales to millions | Accurate on a short list |
| Role | First-stage retrieval | Re-rank the top candidates |

## Ties to

- Contrast with: bi-encoders (Lesson 2.2).
- Uses: evaluation metrics (Lesson 1.5) to show the re-rank gain.
