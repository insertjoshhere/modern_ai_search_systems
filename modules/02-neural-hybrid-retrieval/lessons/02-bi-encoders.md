# Lesson 2.2 — Bi-Encoders

**Tag:** [lab] · **Block:** Concept 1 → Lab 1 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

A bi-encoder embeds the query and each document *separately*, so document
vectors can be computed ahead of time and only the query is encoded at search
time. That separation is what makes dense retrieval fast enough for first-stage
search over large collections. This lesson explains the architecture and its
latency payoff, which reappears in the Airbnb case study's offline/online tower
split and feeds the hands-on retriever in Lab 1.

## The core move: encode separately

A bi-encoder is two uses of the same trained model (or two models) that turn
text into the embedding vectors of Lesson 2.1. The defining property is in the
name — *bi*, two separate encodings:

```
query  ──▶ [encoder] ──▶ query vector   q
document ─▶ [encoder] ──▶ document vector  d
score = similarity(q, d)      (cosine or dot product)
```

The query and the document never meet inside the model. Each is embedded on its
own, and the only interaction between them is the final similarity of their two
vectors. That sounds like a limitation — and it is, for accuracy (Lesson 2.3) —
but it is exactly what makes bi-encoders fast enough to search large collections.

## Why separate encoding is fast

Because a document's vector does not depend on the query, you can compute every
document vector **ahead of time**, once, and store them in an index. At search
time the only new work is:

1. Encode the query — one forward pass through the model.
2. Find the nearest document vectors — a similarity search over precomputed
   vectors (Lesson 2.4 makes this sublinear).

Compare the two regimes for a corpus of `N` documents:

| | work per query |
|---|---|
| Encode documents at query time | `N` model passes |
| Bi-encoder (documents precomputed) | **1** model passes + a vector lookup |

For a million-document corpus, that is the difference between a million neural
network evaluations per query and one. The model pass is the expensive part, so
moving it offline for documents is what turns semantic search from a research
demo into something servable.

## The latency/accuracy trade-off

The price of never letting query and document interact is that the model cannot
reason about them *jointly* — it cannot notice that a query word directly answers
a document phrase, because it never sees them together. The embedding has to
capture everything that might ever matter about a document in one fixed vector,
before any query is known. That ceiling on accuracy is what cross-encoders
(Lesson 2.3) lift, and the standard production pattern uses both: a bi-encoder
retrieves a candidate set cheaply, then a cross-encoder re-ranks the top few.

This offline/online split is not just a lab convenience — it is the backbone of
Airbnb's two-tower design (Lesson 2.9), where the listing tower runs in a nightly
batch job and only the small query tower runs per request. The architecture *is*
the latency strategy.

## Ties to

- Builds on: embeddings & similarity (Lesson 2.1).
- Contrast with: cross-encoders (Lesson 2.3).
- Lab: built hands-on in Lab 2.1.
