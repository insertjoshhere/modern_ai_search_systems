# Extra 1.E2 — Query Understanding (Before Retrieval Even Starts)

**Tag:** [extra] · **Status:** optional, deepens core · **Day:** 1 appendix

## Summary

The whole course — starting with Era 1's index lookup and continuing to Era 3's
router — quietly assumes the query arrives *clean*: correctly spelled,
unambiguous, a single well-formed information need. Real queries are not like
that, and classical IR spends real effort on a **query-understanding** stage that
runs *before* any index is touched. Leaving it out is a genuine gap, because it's
the first thing that breaks in production.

The main steps:

- **Spelling correction / normalization.** A large fraction of real queries
  contain typos; correcting them before retrieval measurably lifts ranking
  metrics, because a misspelled term simply misses the inverted index.
- **Query classification / intent detection.** Is this navigational (go to a
  site), informational (learn something), or transactional (buy/do)? Intent
  changes what a good result even is.
- **Entity recognition.** Pulling out the people, places, products, and codes in
  a query so they can be matched exactly (ties back to Era 2's point about rare
  exact identifiers) or looked up in a structured source (ties forward to Era
  3's routing).
- **Autocomplete / query suggestion.** Shaping the query *as the user types*,
  before they ever submit.

The teaching point: retrieval quality is capped by query quality. A perfect BM25
index still fails on a misspelled or ambiguous query, so the first real system
component is often the one that cleans and classifies the query — and modern LLM
pipelines re-introduce exactly this as an "intent recognition / query
transformation" phase.

## Why it extends the core

- Adds the missing *pre-retrieval* stage in front of Lesson 1.2 (inverted index)
  and Lesson 1.4 (BM25).
- Connects forward: entity recognition and intent are what Era 3's router
  consumes to decide where to send a (sub-)query.

## Sources

- "Survey of Query Intent Detection"
  ([CFILT, IIT Bombay](https://www.cfilt.iitb.ac.in/~cfiltnew/resources/surveys/query_intent_survey.pdf))
  — domain, intent, and entity extraction from the query string.
- "A Survey of Query Optimization in Large Language Models," arXiv
  [2412.17558](https://arxiv.org/abs/2412.17558) — the Query Optimization
  Lifecycle, whose first phases are intent recognition and query transformation.

*Content was rephrased for compliance with licensing restrictions. Verify
against the sources before teaching; this summary is from search-level reading.*
