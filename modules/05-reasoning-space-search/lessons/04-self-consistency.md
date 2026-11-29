# Lesson 5.4 — Self-Consistency

**Tag:** [demo] · **Block:** Concept 1 · **Day:** 5 — Search in Reasoning Space

## Summary

Before full tree search, there's a cheap trick that often helps: sample several
independent reasoning chains and take the majority answer. This lesson presents
self-consistency as a baseline form of search-by-sampling and demos single-sample
accuracy versus a vote across a few problems, so learners see the value of
exploring multiple paths before investing in the heavier Tree-of-Thoughts
machinery.

## The cheapest form of search

Before building a tree with scoring and backtracking, there is a trick that costs
almost nothing to implement and often captures much of the benefit:

1. Sample several *independent* reasoning chains for the same question (raise the
   model's sampling temperature so they differ).
2. Read off each chain's final answer.
3. Return the answer the **majority** of chains agree on.

That is **self-consistency**. It is still search — it explores multiple paths
through reasoning space — but a degenerate, one-level kind: no branching mid-way,
no scoring of partial states, just independent full rollouts and a vote. In the
MCTS mapping from Lesson 5.1, it is pure sampling with no tree.

The intuition for why it works: a *wrong* answer is usually reached by a specific
flawed chain, and different samples tend to go wrong in *different* ways, so wrong
answers scatter. The *correct* answer tends to be reached by many different valid
chains, so correct answers *concentrate*. Voting rewards the concentration.

## The vote only helps above 50%

Here is the caveat worth stating carefully, because it is a real condition, not a
footnote. Voting is the Condorcet jury effect: it amplifies whatever the chains
are individually biased toward. Model each chain as correct with probability `p`
and take a majority vote over `n` chains:

| per-chain accuracy p | n = 1 | n = 3 | n = 5 | n = 11 |
|----------------------|-------|-------|-------|--------|
| **0.60** | 0.60 | 0.65 | 0.68 | **0.75** |
| **0.40** | 0.40 | 0.35 | 0.32 | **0.25** |

When the model is right more than half the time (`p = 0.60`), more votes push
accuracy *up* — 0.60 to 0.75 at eleven samples. But when it is wrong more than
half the time (`p = 0.40`), voting makes it *worse* — 0.40 collapses to 0.25,
because the vote reliably surfaces the common wrong answer. Self-consistency
sharpens the model's existing tendency; it does not create correctness from
nothing. It helps only when the model is already more-right-than-wrong on the
problem.

(The table uses a conservative two-answer model. In practice wrong answers scatter
across *many* different values while the correct one concentrates, so real gains
above the break-even point are often larger than shown — but the break-even
condition itself is exactly `p > 0.5`.)

## Where it fits

Self-consistency is the right *first* move: a few extra samples and a vote, no new
machinery, measurable gain on problems the model mostly gets right. The demo shows
single-sample accuracy versus a vote across a few problems so the lift is a
number. Its limits are what motivate the rest of the day:

- It only votes on *final* answers — it cannot catch a flaw mid-chain or reuse a
  good partial result. Tree-of-Thoughts (Lesson 5.2) with scoring (Lesson 5.3)
  does.
- A vote is a weak, majority-rule *verifier*. A real verifier (Lesson 5.5) can be
  exact — a test that passes, a constraint that holds — instead of relying on the
  crowd being right.

Reach for self-consistency first; reach for full tree search when the vote is not
enough.

## Ties to

- Baseline for: Tree-of-Thoughts (Lesson 5.2).
- A simple form of: a verifier (Lesson 5.5), via voting.
