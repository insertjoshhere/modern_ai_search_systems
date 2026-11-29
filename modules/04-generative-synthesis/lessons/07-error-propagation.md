# Lesson 4.7 — Single-Pass Error Propagation

**Tag:** [lecture] · **Block:** Concept 2 · **Day:** 4 — Generative Synthesis & Grounded Answer Engines

## Summary

In a single-pass pipeline, an early mistake — a bad retrieval, a misread
passage — flows straight into the final answer with no chance to correct it.
This lesson covers how errors propagate when there's no verification or
backtracking step, and why that structural limitation, not just model quality,
caps single-pass RAG. It is the wall that motivates Day 5's treatment of
reasoning as a search that can branch and backtrack.

## One straight line, no undo

The RAG pipeline (Lesson 4.1) is a single forward pass: retrieve, augment,
generate, done. That shape has a structural consequence independent of how good
the model is — **there is no step that checks the previous step.** Whatever each
stage produces is simply consumed by the next. An error introduced anywhere flows
straight through to the answer, and nothing in the pipeline can catch or undo it.

## How one bad step poisons the rest

Trace a mistake through the chain:

```
query rewrite  →  retrieval  →  chunk selection  →  generation  →  answer
   (slightly       (returns       (keeps the         (synthesizes    (confident,
    off intent)     wrong docs)    wrong chunks)      from them)      wrong)
```

- A rewrite that drifts from the user's intent sends retrieval after the wrong
  thing.
- Retrieval returns plausible-but-wrong documents.
- Those become the context; the generator has no way to know they are wrong.
- The answer is synthesized faithfully from bad evidence — *grounded in the wrong
  source*, which is arguably worse than ungrounded, because the citation makes it
  look verified.

Each stage did its local job correctly. The failure is that no stage questions its
input. A single early slip compounds instead of being corrected.

## Why this is structural, not a model-quality problem

The tempting conclusion is "use a better model." A better model lowers the
*probability* of a mistake at each step, but it cannot change the *topology*: a
one-way pipeline has no mechanism to recover from the mistakes that remain. Even
a near-perfect model, run single-pass over millions of queries, will hit bad
retrievals and misreads — and every one propagates, because there is no feedback
edge in the graph. The limitation is in the pipeline's *shape*, not its
components. You cannot make a line into a loop by making the line better.

This reframes the earlier failure modes — hallucinated synthesis (4.5) and
context noise (4.6) — not as separate bugs but as symptoms of the same root
cause: a system that never inspects its own work.

## What breaks the wall

The missing ingredient is **feedback**: a step that evaluates intermediate state
and can send the process *back* — re-retrieve, reconsider, try a different path.
The agentic research loop (Lesson 4.4) is a first, retrieval-level version of
this. Day 5 generalizes it fully: treat reasoning itself as a **search** that can
branch into alternative lines of thought, evaluate them, abandon dead ends, and
backtrack — the structural answer to single-pass error propagation. This is the
wall the whole module has been walking toward, and the bridge to the final day:
an answer engine good enough to trust needs the ability to catch and recover from
its own mistakes, which a single pass can never provide.

## Ties to

- Limitation of: the RAG pipeline (Lesson 4.1).
- Motivates: Day 5 (search in reasoning space).
