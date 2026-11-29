# Extra 2.E3 — The Re-ranking Stage (Cross-Encoders & LLM Re-rankers)

**Tag:** [extra] · **Status:** optional, deepens core · **Day:** 2 appendix

## Summary

The core module teaches cross-encoders (Lesson 2.3) and RRF fusion (Lesson 2.5)
but never gives **re-ranking its own place in the pipeline**. In production the
shape is almost always *cheap first-stage retrieval → re-rank the top-k with an
expensive model*. First-stage retrievers (BM25, dense, hybrid) optimize recall:
get the right documents *somewhere* in the top 100–1000, fast. A re-ranker then
reorders that short list with a far more expensive, more accurate model to fix
the *top few* positions that actually reach the user or the generator.

Three rungs of re-ranker, increasingly powerful and expensive:

- **Cross-encoder re-rankers** — jointly encode (query, doc) for a precise
  relevance score; the Lesson 2.3 model, now placed as a stage.
- **LLM re-rankers** — prompt a general LLM to judge relevance. **Pointwise**
  scores one doc at a time; **listwise** (e.g. RankGPT-style) feeds a whole list
  and asks the model to order it, which captures cross-document comparisons a
  pointwise scorer misses.
- The cost grows down the list, so re-ranking depth (how many candidates you
  re-rank) is itself a budget knob — the same quality-vs-cost tension Day 3
  formalizes.

This stage is also the natural bridge to Era 4: the re-ranked top-k *is* the
context a RAG generator synthesizes, so re-ranking quality upper-bounds answer
quality.

## Why it extends the core

- Promotes Lesson 2.3 (cross-encoders) from "a model" to "a pipeline stage,"
  and gives Lesson 2.5 (fusion) its downstream step.
- Bridges Era 2 → Era 4: the re-ranked set is the generator's context window.

## Sources

- Sun et al., "Is ChatGPT Good at Search? Investigating Large Language Models as
  Re-Ranking Agents" (RankGPT), arXiv
  [2304.09542](https://arxiv.org/abs/2304.09542).
- Ma et al., "Zero-Shot Listwise Document Reranking with a Large Language Model"
  (LRL), arXiv [2305.02156](https://arxiv.org/abs/2305.02156).

*Content was rephrased for compliance with licensing restrictions. Verify
against the sources before teaching; this summary is from search-level reading.*
