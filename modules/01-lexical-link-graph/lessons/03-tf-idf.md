# Lesson 1.3 — TF-IDF Weighting

**Tag:** [lecture] · **Block:** Concept 1 · **Day:** 1 — Lexical & Link-Graph Search

## Summary

Not every matching term is equally informative. TF-IDF weights a term by how
often it appears in a document (term frequency) against how rare it is across
the whole corpus (inverse document frequency), so common words count for little
and distinctive words count for much. This lesson builds the intuition behind
that weighting and sets up why we need something better — BM25 — once raw term
counts start to mislead on long or repetitive documents.

## Two intuitions, one score

Boolean retrieval treats every matching term as equal. But a match on *the* tells
you nothing, while a match on *photosynthesis* tells you a lot. TF-IDF captures
this with two multiplied intuitions:

- **Term frequency (TF)** — a word that appears often in a document is probably
  important *to that document*. More mentions, higher weight.
- **Inverse document frequency (IDF)** — a word that appears in *every* document
  is a poor discriminator. Rarer words across the corpus carry more weight.

A term's weight in a document is the product `TF × IDF`. High TF and high IDF
together — frequent in this document, rare everywhere else — is the signature of
a word that genuinely characterizes the document.

## The formulas

**Term frequency**, in its simplest form, is just the raw count of term `t` in
document `d`:

```
tf(t, d) = number of times t appears in d
```

**Inverse document frequency** measures rarity across the corpus. With `N`
documents and `df(t)` = the number of documents containing `t`:

```
idf(t) = log( N / df(t) )
```

The log matters: it keeps a word that is ten times rarer from being ten times
more important — rarity has diminishing returns. A term in every document has
`df = N`, so `idf = log(1) = 0`, erasing it from the score. The TF-IDF weight is
the product:

```
tfidf(t, d) = tf(t, d) × idf(t)
```

## Worked example

Three documents, already preprocessed:

```
D1: the cat sat on the mat
D2: the dog sat on the log
D3: the cat chased the cat up the tree
```

With `N = 3`, compute IDF (using log base 10) for a few terms:

| term | df | idf = log₁₀(N/df) |
|------|----|-------------------|
| the  | 3  | log₁₀(3/3) = 0.000 |
| cat  | 2  | log₁₀(3/2) = 0.176 |
| dog  | 1  | log₁₀(3/1) = 0.477 |

*the* appears in all three documents, so its IDF is exactly zero — TF-IDF
silently cancels the most common word without a stop list. *dog* is rarer than
*cat*, so it carries more weight per occurrence.

Now score the query `cat` against each document (`idf(cat) = 0.176`):

| doc | tf(cat) | tfidf = tf × 0.176 |
|-----|---------|--------------------|
| D1  | 1       | 0.176 |
| D2  | 0       | 0.000 |
| D3  | 2       | 0.352 |

D3 ranks above D1 because it mentions *cat* twice, and D2 scores zero. That is a
sensible ranking — and it came entirely from counts and rarity, with no
understanding of meaning.

## Where it breaks — and what comes next

Raw TF-IDF has two weaknesses that show up the moment documents vary in length or
repetition:

- **TF grows without limit.** By the formula above, a document that says *cat* 20
  times scores 20× one that says it once. But the twentieth mention barely adds
  information over the second — relevance should *saturate*, not grow linearly.
- **Long documents win unfairly.** A long document accumulates more occurrences of
  every term simply by being long, inflating its TF regardless of actual focus.

Notice D3 is also the longest document, which partly explains its high score —
exactly the confound we want to control for. BM25 (Lesson 1.4) keeps the TF-and-
IDF skeleton but adds *saturation* and *length normalization* to fix both
problems, which is why it, not raw TF-IDF, anchors production lexical search.

## Ties to

- Builds on: the inverted index (Lesson 1.2).
- Feeds: BM25 (Lesson 1.4), which refines these ideas.
