# Lesson 2.1 — Embeddings & Similarity

**Tag:** [lecture] · **Block:** Concept 1 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

Day 1's lexical search had no notion of meaning. This lesson introduces the idea
that unlocks Era 2: map text to a vector in a space where closeness approximates
semantic similarity, so "car" and "automobile" land near each other. We cover
what an embedding is and the two similarity measures used throughout the day —
cosine similarity and dot product — and when each is appropriate. This geometry
is the substrate every other Day 2 concept stands on.

## From words to geometry

Day 1 matched *strings*. "car" and "automobile" share no characters, so a lexical
index treats them as unrelated — the vocabulary-mismatch wall. An **embedding**
breaks that wall by mapping each piece of text to a point in a high-dimensional
space (a vector of a few hundred to a few thousand numbers) arranged so that
*meaning* becomes *position*: texts about similar things land near each other.

A toy three-dimensional embedding might place:

```
car        → [0.91, 0.12, 0.40]
automobile → [0.88, 0.15, 0.39]
banana     → [0.10, 0.93, 0.08]
```

`car` and `automobile` sit close together; `banana` is far from both. No shared
words are needed — the model learned this geometry from how words are used. Real
embeddings have hundreds of dimensions and are produced by a trained neural
network (Lesson 2.2), but the idea is exactly this: **search becomes a
nearest-neighbor problem in vector space.** Retrieve by finding the document
vectors closest to the query vector.

That reframing raises one question the rest of the day depends on: what does
"close" mean?

## Two ways to measure closeness

**Dot product.** Multiply matching components and sum:

```
a · b = Σ aᵢ · bᵢ
```

The dot product grows with both the *alignment* of two vectors and their
*magnitudes* (lengths). That second part matters: a longer vector can score a
high dot product just by being long, even if its direction is only loosely
aligned with the query.

**Cosine similarity.** Divide the dot product by both magnitudes, which cancels
length and leaves only the angle between the vectors:

```
cos(a, b) = (a · b) / (‖a‖ · ‖b‖)
```

Cosine ranges from `1` (same direction) through `0` (perpendicular, unrelated)
to `−1` (opposite). It answers "do these point the same way?" and ignores how
long the vectors are.

## Worked example: when they disagree

Let the query be `q = [1, 1]` and compare two documents:

```
a = [2, 2]   — same direction as q, but twice as long
b = [1, 0]   — a 45° angle from q
```

| pair | dot product | cosine |
|------|-------------|--------|
| q, a | 1·2 + 1·2 = **4** | 4 / (√2 · √8) = **1.00** |
| q, b | 1·1 + 1·0 = **1** | 1 / (√2 · √1) = **0.71** |

By dot product, `a` scores far higher than `b` (4 vs 1) — partly because it is
*longer*, not only better aligned. By cosine, `a` is a perfect match (1.00,
identical direction) and `b` is a partial one (0.71, which is exactly cos 45°).
Cosine says `a` and `q` mean the same thing regardless of magnitude.

## Which to use

- **Cosine** when only direction should matter — the usual default for text
  embeddings, where vector length is an artifact of the model, not a signal.
- **Dot product** when magnitude genuinely carries information. This is not a
  corner case: Airbnb's listing features are *counts*, so a bigger magnitude
  means "more of something," and the choice of metric there changes how balanced
  the search index becomes (Lesson 2.11).

A common shortcut ties them together: **L2-normalize** every vector (scale it to
length 1) and the dot product *equals* cosine similarity. Many systems normalize
once up front and then use the cheaper dot product everywhere.

## Ties to

- Answers: the vocabulary-mismatch wall from Day 1.
- Feeds: bi-encoders (Lesson 2.2) and everything downstream.
