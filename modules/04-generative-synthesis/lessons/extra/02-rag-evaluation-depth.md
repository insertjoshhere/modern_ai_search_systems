# Extra 4.E2 — RAG Evaluation Depth

**Tag:** [extra] · **Status:** optional, deepens core · **Day:** 4 appendix

## Summary

Core Lesson 4.9 teaches a faithfulness check that catches an injected
hallucination. That's one metric; a real RAG evaluation is a **suite**, and this
lesson fills in the rest. The widely-used framing (RAGAS) separates the pipeline
into retrieval and generation and scores each **without ground-truth answers**,
using an LLM as the judge:

- **Context precision / recall** — did retrieval surface the right passages, and
  only those? (retrieval quality)
- **Faithfulness** — is every claim in the answer supported by the retrieved
  context? (the Lesson 4.9 metric)
- **Answer relevance** — does the answer actually address the question?

The crucial caveat, and the reason this is a *depth* lesson rather than a
one-liner: **LLM-as-judge is itself fallible.** It has biases (position,
verbosity, self-preference) and must be validated against human judgment before
you trust it as a gate. Reference-free convenience is bought with the risk that
your evaluator is quietly wrong — so teams spot-check judge scores against a
small human-labeled **gold set** and track agreement.

The teaching point for Era 4: "it felt better" is not evidence (the cross-cutting
eval-gating theme). A scored, multi-dimension eval set — retrieval *and*
generation, validated against humans — is what turns faithfulness from a demo
into a regression gate.

## Why it extends the core

- Expands Lesson 4.9 (faithfulness eval) from a single check into the full
  retrieval-plus-generation metric suite.
- Operationalizes the cross-cutting "eval datasets & regression gating" concern
  with concrete, named metrics and their failure mode.

## Sources

- Es et al., "RAGAS: Automated Evaluation of Retrieval Augmented Generation,"
  arXiv [2309.15217](https://arxiv.org/abs/2309.15217) — reference-free context
  precision/recall, faithfulness, answer relevance.

*Content was rephrased for compliance with licensing restrictions. Verify
against the sources before teaching; this summary is from search-level reading.*
