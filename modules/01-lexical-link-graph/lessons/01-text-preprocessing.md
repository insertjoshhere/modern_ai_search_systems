# Lesson 1.1 — Text Preprocessing

**Tag:** [demo] · **Block:** Concept 1 · **Day:** 1 — Lexical & Link-Graph Search

## Summary

Before any ranking can happen, raw text has to be turned into comparable units.
This lesson walks through the preprocessing pipeline every lexical search system
shares: tokenization (splitting text into terms), normalization (lowercasing,
Unicode and punctuation handling), stop-word removal, and stemming or
lemmatization. We run a tokenizer over a sample sentence and watch what each
step adds or discards, so learners see how preprocessing choices quietly decide
what the index can ever match later.

## Ties to

- Feeds: the inverted index (Lesson 1.2) and BM25 (Lesson 1.4).
- Lab: supports Lab 1.1.
