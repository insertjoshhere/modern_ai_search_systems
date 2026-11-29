# Lesson 2.5 — Hybrid Retrieval & Reciprocal Rank Fusion

**Tag:** [lab] · **Block:** Concept 1 → Lab 1 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

Dense retrieval understands meaning but can miss exact rare identifiers — a
product code, an error number, a proper name — that lexical search nails. The
mature answer is hybrid: run both and fuse their rankings. This lesson covers
why neither alone is enough and introduces Reciprocal Rank Fusion (RRF), a
simple, robust way to combine ranked lists without tuning score scales. It is
the core build of Lab 1 and the defining idea of the module.

## Why neither retriever is enough alone

Dense retrieval (bi-encoders) and lexical retrieval (BM25) fail in opposite ways,
and the failures are complementary:

- **Dense** understands meaning — it matches "car" to "automobile" — but it can
  *blur* exact tokens. A query for the error code `E_4823` or the part number
  `A1-220X` may embed near lots of vaguely similar strings and miss the one exact
  match, because rare identifiers carry little semantic signal.
- **Lexical** nails those exact tokens — an inverted index finds `E_4823`
  instantly — but it is blind to meaning, so it misses the car/automobile match
  entirely.

One is strong exactly where the other is weak. The mature answer is not to pick a
winner but to **run both and combine their results**. The only real question is
*how* to combine two ranked lists.

## The score-scale problem

The naive idea — add the two scores — breaks immediately, because the scores live
on incompatible scales. A cosine similarity sits in `[−1, 1]`; a BM25 score is an
unbounded positive number that depends on corpus statistics. Adding them lets
whichever scale happens to be larger dominate, and normalizing the scales
requires tuning that drifts as the corpus changes. We want a fusion method that
ignores the raw scores entirely and uses only the **ranks**.

## Reciprocal Rank Fusion

RRF does exactly that. For each document, add up `1 / (k + rank)` across every
list it appears in, where `rank` is its 1-based position in that list and `k` is
a constant (conventionally `60`):

```
RRF(d) = Σ_{lists}  1 / (k + rank_list(d))
```

Two properties make it work:

- **Rank, not score.** Only positions matter, so the incompatible score scales
  never enter. No normalization, no tuning per corpus.
- **Top ranks dominate, gently.** `1/(k+rank)` is largest at rank 1 and falls off
  smoothly, so being near the top of *either* list helps, and appearing in *both*
  lists stacks the contributions. The constant `k` softens the curve — a larger
  `k` makes the top positions less dominant, which keeps one list from
  overwhelming the other.

## Worked example

Two retrievers return these rankings for one query (`k = 60`):

```
Dense:  1. D3   2. D1   3. D7   4. D2
BM25:   1. D1   2. D5   3. D3   4. D9
```

Fuse by summing `1/(60 + rank)`:

| doc | dense | BM25 | RRF total |
|-----|-------|------|-----------|
| D1  | 1/62 = 0.01613 | 1/61 = 0.01639 | **0.03252** |
| D3  | 1/61 = 0.01639 | 1/63 = 0.01587 | **0.03227** |
| D5  | —              | 1/62 = 0.01613 | 0.01613 |
| D7  | 1/63 = 0.01587 | —              | 0.01587 |
| D2  | 1/64 = 0.01563 | —              | 0.01563 |
| D9  | —              | 1/64 = 0.01563 | 0.01563 |

**Fused order: D1, D3, D5, D7, D2, D9.** The two documents both retrievers agreed
on — D1 and D3 — rise to the top, above anything that appeared in only one list.
Note D1 edges out D3 despite D3 being dense's #1: D1 was BM25's #1 *and* dense's
#2, and agreement across lists beats a single strong placement. That is exactly
the behavior we want — consensus is the signal.

## Why RRF is the default

It is almost embarrassingly simple, needs no training and no per-corpus tuning,
and is robust to one retriever occasionally going haywire (a bad list just
contributes small terms). Lab 2.1 builds precisely this: embed a corpus, retrieve
densely, retrieve with BM25, fuse with RRF, and show the fused ranking beats
either retriever alone — measured with recall@k in Lesson 2.7.

## Ties to

- Combines: dense bi-encoder retrieval (Lesson 2.2) with Day 1 BM25 (Lesson 1.4).
- Lab: built hands-on in Lab 2.1.
