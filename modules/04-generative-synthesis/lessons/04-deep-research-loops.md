# Lesson 4.4 — Agentic "Deep Research" Loops

**Tag:** [demo] · **Block:** Concept 1 · **Day:** 4 — Generative Synthesis & Grounded Answer Engines

## Summary

A single retrieve-then-generate pass often isn't enough for a hard question. An
agentic research loop plans, retrieves, critiques its own draft, and iterates —
re-querying when the evidence it has is weak. This lesson demos one such loop
tracing a re-query after a poor first retrieval, previewing the recovery idea
that Day 5 takes further by searching over reasoning itself.

## From one pass to a loop

Plain RAG (Lesson 4.1) is a straight line: retrieve once, generate once. That is
enough when the first retrieval happens to surface good evidence. It fails the
moment it does not — a hard, open-ended, or multi-hop question where the first
search comes back thin, and a single-pass pipeline has no choice but to generate
an answer from weak evidence anyway.

An **agentic research loop** replaces the straight line with a cycle that can
notice its own evidence is inadequate and *go back for more*:

```
        ┌──────────────────────────────────────────┐
        ▼                                            │
   PLAN ──▶ RETRIEVE ──▶ CRITIQUE ──▶ enough? ──no──┘
   (what to    (fetch      (is this      │
    look for)   evidence)   sufficient?)  yes
                                          ▼
                                       SYNTHESIZE
```

- **Plan** — decide what to look for next (reusing decomposition from Day 3).
- **Retrieve** — fetch evidence for the current step.
- **Critique** — the model inspects what came back: is it relevant, sufficient,
  consistent? This self-assessment is the step plain RAG lacks entirely.
- **Iterate or stop** — if the evidence is weak, reformulate and retrieve again
  (query rewriting, Lesson 4.2, now *inside a loop*); if it is enough, synthesize.

## The demo: recovering from a bad first retrieval

The traced example shows the one thing single-pass cannot do. A first retrieval
returns loosely-related chunks; the critique step flags them as insufficient
(they don't actually answer the question); the loop rewrites the query and
retrieves again; the second pass surfaces the real evidence; the answer is
synthesized from *that*. A single-pass pipeline would have generated from the
first weak batch — confidently, and probably wrongly. The loop's extra passes are
what let it recover.

## The cost, and the honest caveat

Loops are not free, and this is where Day 3's lessons return. Each iteration costs
retrievals and model calls, so an uncapped loop can spin — re-querying forever,
or convincing itself weak evidence is fine. Real systems bound it: a maximum
number of iterations, a cost budget (Lesson 3.8), and a stopping rule tied to the
critique. The research loop is powerful *and* expensive, and knowing when to stop
is as important as knowing when to iterate.

## What it previews — and what it still can't do

This loop is the first taste of **recovery**: a system that checks its own work
and tries again. But notice its shape — it iterates over *retrieval*, searching
the world for better evidence. It does not branch and backtrack over its own
*reasoning*: explore several lines of thought, abandon dead ends, and search the
space of possible solution paths. That deeper move — treating reasoning itself as
a search problem — is what Day 5 takes up. The research loop bridges to it by
making the core idea concrete: a single forward pass is not the end; a system can
look again.

## Ties to

- Extends: the single-pass RAG pipeline (Lesson 4.1).
- Bridges to: Day 5's search over reasoning.
