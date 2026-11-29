# Lesson 5.3 — Scoring Intermediate Hypotheses

**Tag:** [lab] · **Block:** Concept 1 → Lab 1 · **Day:** 5 — Search in Reasoning Space

## Summary

A branching search is only as good as its decision about which branch to expand
next. This lesson covers how intermediate thoughts are scored — a heuristic
estimate of how promising a partial line of reasoning is — so the search spends
its budget on the paths most likely to pay off. It is the component that turns
Tree-of-Thoughts from exhaustive enumeration into guided search in Lab 1.

## The heuristic that makes search tractable

A tree with branching factor `b` and depth `d` has up to `b^d` paths (Lesson 5.2).
Exploring all of them is exponential and hopeless. What saves classic search is a
**heuristic**: an estimate of how promising a partial state is, so the search
expands the good-looking branches first and ignores the rest. In A\*, that
heuristic is the board evaluation; in reasoning search, it is a **score on an
intermediate thought** — a guess at how likely this partial line is to reach a
correct answer.

Scoring is what turns branching from exhaustive enumeration into *guided* search.
Without it, a tree is brute force. With it, the search spends its budget where it
is most likely to pay off.

## Scoring vs. verifying — a distinction to hold

This is the subtle point of the lesson, and it is easy to blur:

- **Scoring (this lesson)** rates a *partial, incomplete* thought on *promise* —
  "is this line of reasoning worth continuing?" It is a soft, forward-looking
  estimate, and it is allowed to be wrong.
- **Verifying (Lesson 5.5)** judges a *completed* step or answer on *correctness*
  — "is this actually right?" It is a harder, backward-looking check.

A scorer guides which branch to *expand next*; a verifier decides whether a
finished result is *acceptable*. A useful analogy: scoring is the chess
evaluation that picks which move to analyze deeper; verifying is checking whether
a proposed move is even legal, or whether the final position is actually mate.
Confusing the two leads to either wasting a slow exact check on every half-formed
thought, or trusting a cheap promise-estimate as if it were proof.

## How intermediate thoughts get scored

Common approaches, roughly cheap-to-expensive:

- **Self-evaluation prompt** — ask the model itself to rate the partial solution
  ("on a scale of 1–10, how promising is this step?"). Cheap, reuses the same
  model, but only as reliable as the model's self-judgment.
- **Value estimate** — a learned model that predicts the probability a partial
  state leads to success (the reasoning analogue of a value network in MCTS).
- **Proxy signals** — cheap structural checks: does the partial solution violate a
  known constraint, repeat itself, or stall? Fast filters that prune obviously-bad
  branches before spending a real score.

The scorer does not need to be accurate in an absolute sense — it only needs to
*rank* branches well enough that good paths tend to get expanded before bad ones.
A noisy scorer that is right on average still beats no scorer, because it shifts
the search's budget toward the promising region of the tree.

## Why it is the crux of Lab 1

In Lab 1, the scorer is the dial between a tree search that finds the answer and
one that wanders. Too permissive and it expands everything (back to brute force);
too aggressive and it prunes the branch that actually held the solution. Getting
the scoring right — promising enough branches kept, hopeless ones cut — is what
makes Tree-of-Thoughts solve a task that single-pass reasoning fails without the
cost exploding. The next lessons add the *verifier* that judges completed paths
and the *backtracking* that acts when a path is rejected.

## Ties to

- Part of: Tree-of-Thoughts (Lesson 5.2).
- Precedes: verifiers (Lesson 5.5), which judge completed steps.
- Lab: built hands-on in Lab 5.1.
