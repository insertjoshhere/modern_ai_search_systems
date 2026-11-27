# Lesson 2.6 — Chunking Strategies

**Tag:** [demo] · **Block:** Concept 1 · **Day:** 2 — Neural & Hybrid Retrieval

## Summary

A single embedding per long document blurs everything it contains, so documents
are split into chunks before embedding. Chunk size and overlap quietly decide
what can be retrieved: too large and the signal is diluted, too small and
context is lost. This lesson demos the same query over two different chunkings so
learners can see retrieval results shift, making the case that chunking is a
real design decision rather than a preprocessing afterthought.

## Ties to

- Feeds: dense retrieval quality (Lesson 2.2) and Day 4 RAG context.
