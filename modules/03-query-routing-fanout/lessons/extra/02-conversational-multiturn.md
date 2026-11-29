# Extra 3.E2 — Conversational & Multi-Turn Retrieval

**Tag:** [extra] · **Status:** optional, deepens core · **Day:** 3 appendix

## Summary

Every query in the core course is **stateless**: a single, self-contained string.
Real answer engines in 2026 are conversational — users ask follow-ups, use
pronouns, and omit context the system is expected to carry. "What about the
cheaper one?" is unanswerable on its own; it only means something given the
previous turn. The course assumes this problem away, and it's arguably the
largest single gap relative to how people actually search now.

The central technique is **conversational query rewriting (CQR)**: before
retrieval, rewrite the context-dependent turn into a standalone query that a
normal retriever can handle — resolving coreference ("the cheaper one" → "the
cheaper leather office chair") and filling in omitted context from the dialogue
history. This is why the research framing (e.g. TREC CAsT) treats coreference
resolution and context tracking as the core difficulty, not retrieval itself:
once the turn is a clean standalone query, the Era 1–3 machinery applies
unchanged.

The teaching point for Era 3: routing and decomposition both assume a
well-formed query. In a conversation, producing that well-formed query is itself
a step — a rewrite conditioned on history that sits *in front of* the router. A
multi-turn system is the single-turn pipeline plus a session-state-aware rewrite
stage.

## Why it extends the core

- Adds the missing *session/state* dimension in front of Lesson 3.1 (routing
  policy) and Lesson 3.3 (decomposition): the query is now a turn in a dialogue.
- Reuses Era 4's query-rewriting idea but for a different reason — resolving
  conversational context rather than expanding a single query.

## Sources

- "A Survey of Conversational Search," arXiv
  [2410.15576](https://arxiv.org/abs/2410.15576) — multi-turn context,
  coreference, conversational information needs.
- Lin et al., "Conversational Query Reformulation" (term-importance + neural
  rewriting, TREC CAsT setting), arXiv
  [2005.02230](https://arxiv.org/abs/2005.02230).

*Content was rephrased for compliance with licensing restrictions. Verify
against the sources before teaching; this summary is from search-level reading.*
