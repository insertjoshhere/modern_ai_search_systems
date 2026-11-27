# Extra 5.E2 — Process Reward Models (PRMs)

**Tag:** [extra] · **Status:** optional, frontier (2025–2026) · **Day:** 5 appendix

## Summary

Core Lesson 5.5 lists "learned reward models" as one verifier among several. In
2025–2026 that clause became a research area of its own: a **process reward
model (PRM)** scores each *step* of a reasoning trace, not just the final
answer, and those step-level scores guide pruning and expansion during the
search. The practical obstacle is supervision — step-level labels are expensive
— so recent work trains PRMs without ground truth by scaling *verification*
compute (generating many independent judgments of each step and aggregating
them) and by making the PRM itself "think" before judging. This lesson
distinguishes process rewards from outcome rewards and explains why PRMs are now
central to test-time scaling.

## Why it extends the core

- Deepens Lesson 5.5 (Verifiers) and connects to Lesson 5.3 (scoring
  intermediate hypotheses) — a PRM is the learned form of that scorer.

## Sources

- "ScalePRM: Training Process Reward Models by Scaling Verification Compute
  Without Ground Truth," arXiv [2512.03244](https://arxiv.org/abs/2512.03244).
- "Process Reward Models That Think," arXiv [2504.16828](https://arxiv.org/abs/2504.16828).

*Content was rephrased for compliance with licensing restrictions. Verify
against the sources before teaching; this summary is from search-level reading.*
