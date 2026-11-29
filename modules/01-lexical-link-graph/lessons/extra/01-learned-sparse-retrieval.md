# Extra 1.E1 — Learned Sparse Retrieval (doc2query, SPLADE)

**Tag:** [extra] · **Status:** optional, bridges Era 1 → Era 2 · **Day:** 1 appendix

## Summary

Era 1 is pure lexical (an inverted index over the words that literally appear);
Era 2 is pure dense (meaning as geometry). The course frames *hybrid* as the
mature answer — but there is a whole family that sits *between* the two and the
core day skips it: **learned sparse retrieval**, which keeps the inverted index
and its speed but fills it with *neural* term weights and *expansion* terms.

Two ideas, in order of how they appeared:

- **Document expansion (doc2query / docTTTTTquery).** Before indexing, a
  sequence-to-sequence model predicts queries a document could answer and appends
  those predicted terms to the document. This directly attacks the Era 1 wall —
  vocabulary mismatch — by injecting the words searchers actually use ("car" into
  a doc that only said "automobile") into the index itself. The index and BM25
  scoring are unchanged; only the document text grew.

- **SPLADE (learned sparse).** Instead of counting terms, a language model
  predicts a sparse weight over the whole vocabulary for each query and document,
  including terms not literally present (expansion), with regularization that
  keeps the vector sparse. The result is still an inverted-index-friendly sparse
  vector, so it retrieves at classic lexical speed — but the weights are learned,
  not TF-IDF/BM25 counts.

The teaching point: "lexical" and "neural" are not a binary. You can keep Era 1's
data structure (the inverted index) and its latency profile while borrowing Era
2's learned semantics — which is often why production systems reach for learned
sparse before, or alongside, dense retrieval.

## Why it extends the core

- Fills the gap between Lesson 1.2 (inverted index) / Lesson 1.4 (BM25) and the
  whole of Era 2 — the same inverted index, now with learned weights.
- Gives the Era 1 "vocabulary mismatch" wall a second answer besides dense
  embeddings, which makes the Era 2 hybrid story richer.

## Sources

- Nogueira, Yang, Cho & Lin, "Document Expansion by Query Prediction" (doc2query),
  arXiv [1904.08375](https://arxiv.org/abs/1904.08375); docTTTTTquery is the T5
  variant (Nogueira & Lin, 2019).
- Formal, Piwowarski & Clinchant, "SPLADE: Sparse Lexical and Expansion Model for
  First Stage Ranking" (SIGIR 2021), arXiv
  [2107.05720](https://arxiv.org/abs/2107.05720); SPLADE v2, arXiv
  [2109.10086](https://arxiv.org/abs/2109.10086).

*Content was rephrased for compliance with licensing restrictions. Verify
against the sources before teaching; this summary is from search-level reading.*
