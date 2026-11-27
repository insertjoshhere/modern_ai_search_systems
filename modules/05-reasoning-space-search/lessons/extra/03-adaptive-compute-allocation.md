# Extra 5.E3 — Adaptive Test-Time Compute Allocation

**Tag:** [extra] · **Status:** optional, frontier (2025–2026) · **Day:** 5 appendix

## Summary

Spending the same reasoning budget on every problem is wasteful: easy prompts
finish early, hard ones need more. The 2026 framing treats *how much to think*
as a control problem — allocate inference FLOPs per prompt difficulty, using a
reward signal (often a PRM) to decide when to keep expanding and when to stop,
sometimes learned via constrained policy optimization. This lesson promotes the
core module's bounded-compute idea (Lesson 5.7) from a fixed cap to an adaptive
policy, and connects back to Day 3's cost-aware routing: both are the same
"quality minus cost" trade-off, now applied to reasoning rather than retrieval.

## Why it extends the core

- Turns Lesson 5.7 (bounded/adaptive compute) into a first-class controller.
- Mirrors Day 3 Lesson 3.8 (cost budgeting) — a useful cross-era callback.

## Source

- "Adaptive Test-Time Compute Allocation for Reasoning LLMs via Constrained
  Policy Optimization," arXiv [2604.14853](https://arxiv.org/abs/2604.14853).

*Content was rephrased for compliance with licensing restrictions. Verify
against the source before teaching; this summary is from search-level reading.*
