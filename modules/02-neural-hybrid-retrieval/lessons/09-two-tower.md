# Lesson 2.9 — Two-Tower Architecture

**Tag:** [lecture] · **Block:** Concept 2 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

Airbnb's EBR uses a two-tower model: one tower encodes the listing, another
encodes the query, and their embeddings are compared. The key engineering move
is that the listing tower is computed offline in a daily batch job, so only the
small query tower runs at request time. This lesson connects that design back to
the bi-encoder idea from the morning and shows how the architecture *is* the
latency strategy.

## Two towers, one similarity

A two-tower model is a bi-encoder (Lesson 2.2) in production dress. "Tower" is
just a name for each encoder:

```
listing features ──▶ [ listing tower ] ──▶ listing vector
query            ──▶ [ query tower   ] ──▶ query vector
                                            score = similarity(query, listing)
```

The two towers are separate networks (they take different inputs — a query is
text, a listing is a bundle of structured features) trained so that a query
vector lands near the listings that answer it. As in any bi-encoder, the towers
never interact except through the final similarity, which is exactly what lets
their work be split across time.

## The offline/online split

The payoff is *when* each tower runs:

- **Listing tower — offline, in a nightly batch job.** A listing's vector does
  not depend on any query, so Airbnb computes all of them ahead of time and loads
  them into the ANN index. Millions of expensive encodings happen once a day, off
  the request path.
- **Query tower — online, per request.** The query is unknown until the user
  types it, so its vector must be computed live — but that is a *single* small
  encoding, then a nearest-neighbor lookup against the precomputed listing
  vectors.

So the per-request cost is one query encoding plus a vector search, no matter how
many millions of listings exist. All the heavy lifting sits in the batch job.
This is the bi-encoder's `N`-passes-to-1 argument (Lesson 2.2) realized as a
system: **the architecture is the latency strategy**, not a model choice that
happens to also be fast.

## The costs the split imposes

The split buys latency but creates its own constraints, which set up the serving
lesson:

- **Freshness lag.** A listing encoded last night carries last night's features.
  If price or availability changes during the day, its vector is stale until the
  next batch — and Airbnb's prices change constantly. How the index absorbs those
  updates becomes a first-order concern (Lesson 2.11).
- **The listing vector must be self-contained.** Since the listing tower cannot
  see the query, its vector has to encode everything that might ever matter about
  the listing in advance — the same accuracy ceiling every bi-encoder accepts,
  which is why a heavier ranker still scores the candidates afterward.

Those two costs — update freshness and a fixed candidate vector — are exactly
what the ANN-serving decision (Lesson 2.11) has to manage.

## Ties to

- Builds on: bi-encoders (Lesson 2.2) and the Airbnb case framing (Lesson 2.8).
