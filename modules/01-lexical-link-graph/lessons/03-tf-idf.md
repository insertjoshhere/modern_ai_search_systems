# Lesson 1.3 — TF-IDF Weighting

**Tag:** [lecture] · **Block:** Concept 1 · **Day:** 1 — Lexical & Link-Graph Search

## Summary

Not every matching term is equally informative. TF-IDF weights a term by how
often it appears in a document (term frequency) against how rare it is across
the whole corpus (inverse document frequency), so common words count for little
and distinctive words count for much. This lesson builds the intuition behind
that weighting and sets up why we need something better — BM25 — once raw term
counts start to mislead on long or repetitive documents.

## Ties to

- Builds on: the inverted index (Lesson 1.2).
- Feeds: BM25 (Lesson 1.4), which refines these ideas.
