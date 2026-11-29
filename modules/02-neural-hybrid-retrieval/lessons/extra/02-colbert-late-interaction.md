# Extra 2.E2 — ColBERT & Multi-Vector Late Interaction

**Tag:** [extra] · **Status:** optional, deepens core · **Day:** 2 appendix

## Summary

The core module names Era 2's wall precisely: the **single-vector bottleneck** —
compressing a whole document into one vector loses detail. This lesson covers the
canonical answer to that exact wall. **ColBERT** keeps *one vector per token*
instead of one per document, and scores a (query, document) pair with **late
interaction**: for each query token, find its most similar document token (a
"MaxSim"), then sum those maxima. Because the document token vectors are computed
and indexed offline, only the small query encoding happens at request time — so
you get much of a cross-encoder's fine-grained matching at closer to
bi-encoder serving cost.

The trade-off is storage and index complexity: many vectors per document instead
of one. ColBERTv2 attacks that cost with residual compression and improved
training, which is why multi-vector retrieval became practical enough to deploy.

The teaching point: "one embedding per document" is a *design choice*, not a law.
Single-vector bi-encoders (Lesson 2.9), cross-encoders (Lesson 2.3), and ColBERT
sit on a spectrum trading granularity of interaction against cost — late
interaction is the middle point the core module's wall was pointing at.

## Why it extends the core

- Directly answers the "single-vector bottleneck" named in the Era 2 README's
  *Where it hit a wall* section.
- Sits between Lesson 2.2 (bi-encoders) and Lesson 2.3 (cross-encoders) on the
  interaction-granularity spectrum — the missing middle.

## Sources

- Khattab & Zaharia, "ColBERT: Efficient and Effective Passage Search via
  Contextualized Late Interaction over BERT" (SIGIR 2020), arXiv
  [2004.12832](https://arxiv.org/abs/2004.12832).
- Santhanam et al., "ColBERTv2: Effective and Efficient Retrieval via Lightweight
  Late Interaction," arXiv [2112.01488](https://arxiv.org/abs/2112.01488).

*Content was rephrased for compliance with licensing restrictions. Verify
against the sources before teaching; this summary is from search-level reading.*
