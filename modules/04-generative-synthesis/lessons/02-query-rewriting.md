# Lesson 4.2 — Query Rewriting

**Tag:** [demo] · **Block:** Concept 1 · **Day:** 4 — Generative Synthesis & Grounded Answer Engines

## Summary

The user's phrasing is often not the best phrasing for retrieval. This lesson
covers query rewriting and multi-query expansion: reformulating or generating
several variants of a question before retrieval so more relevant evidence
surfaces. We demo retrieval recall on a hard query before and after a rewrite,
showing a cheap step that noticeably improves what the generator has to work
with.

## The user's words aren't the best search words

People ask questions the way they talk, not the way documents are written. A user
types "why won't my laptop charge," but the support article says "AC adapter not
recognized / battery fails to charge." The intent matches; the *words* barely do,
and a retriever keyed on those words (even a dense one) can miss the right
passage. Query rewriting inserts a cheap step before retrieval: **reformulate the
question into phrasing more likely to match the evidence.** Because it sits in
front of retrieval, it lifts the ceiling on everything downstream — the generator
can only ground in what retrieval returns (Lesson 4.1).

## Two flavors

**Rewriting — replace the query with a better single version.**

- *Normalize:* "why won't my laptop charge" → "laptop battery not charging AC
  adapter troubleshooting."
- *Add context for follow-ups:* a conversational "what about the Pro model?"
  becomes "MacBook Pro M3 battery life" by folding in the prior turn — otherwise
  the query is meaningless alone.

**Multi-query expansion — generate several variants and retrieve for all of
them, then pool the results.** One question, fired from several angles:

```
"how do I fix a laptop that won't charge?"
  ├─ "laptop battery not charging — troubleshooting steps"
  ├─ "AC adapter not recognized by laptop"
  └─ "laptop plugged in but not charging fix"
```

Each variant catches documents the others miss; union their hits and recall
climbs. The cost is a few extra retrievals, which are cheap relative to the
generation that follows.

## Why it works, measured

The payoff is recall@k (Lesson 2.7): did the relevant evidence make the candidate
set at all? A hard query where the user's phrasing matches no chunk well might
retrieve the right passage in only 1 of its top 5; after rewriting into
vocabulary that matches the corpus, the same passage lands at rank 1 and two more
relevant chunks join the top 5. The demo shows exactly this — recall@5 before vs.
after a rewrite — so the gain is a number, not a claim. It is one of the highest
return-on-effort steps in a RAG pipeline: a small, cheap transformation that
visibly improves what the generator has to work with.

## Where it fits, and its limit

Rewriting is a *single* improvement to a *single* retrieval pass — it makes one
shot more likely to hit. It does not notice when retrieval still came back empty
and try again; that iterative recovery is the agentic research loop (Lesson 4.4).
Think of rewriting as sharpening the arrow, and the research loop as deciding to
shoot again.

## Ties to

- Improves: the retrieval step feeding the RAG pipeline (Lesson 4.1).
- Uses: recall@k (Lesson 2.7) to show the gain.
